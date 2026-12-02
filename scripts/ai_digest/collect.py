#!/usr/bin/env python3
"""AI ダイジェストの情報源から、前回より後の更新を集める。

使い方:
  python3 scripts/ai_digest/collect.py                 # 差分を JSON で標準出力へ
  python3 scripts/ai_digest/collect.py --update-seen collected.json [--web claude=2026-12-01 ...]
      # 記事にした分を data/ai-digest/seen.json へ記録する

機械で取れる源（changelog_md / github_releases / command_changelog）は本文まで取る。
web 源はページの構造が変わりやすいので取得はエージェント（WebFetch）に任せ、
ここでは URL と前回記録した日付（この日付より後が新規）だけを渡す。
seen.json は --update-seen を呼ぶまで変えない（途中で失敗しても取りこぼさないため）。
"""
import argparse
import datetime as dt
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent
SOURCES = HERE / "sources.json"
SEEN = REPO_ROOT / "data" / "ai-digest" / "seen.json"
UA = "fantatchi-xyz-ai-digest/1.0"
TIMEOUT = 30
# seen.json に記録が無い web 源は、この日数だけさかのぼって新規とみなす
FIRST_RUN_LOOKBACK_DAYS = 1


def vtuple(v):
    return tuple(int(x) for x in re.findall(r"\d+", v))


def http_get(url, accept=None):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    if accept:
        req.add_header("Accept", accept)
    with urllib.request.urlopen(req, timeout=TIMEOUT) as res:
        return res.read().decode("utf-8")


def newer_versions(sections, last):
    """sections: [(version, body)] 新しい順。last より新しいものを返す。
    last が無い初回は最新の 1 件だけ返す（過去分をまとめて出さないため）。"""
    if not sections:
        return []
    if not last:
        return sections[:1]
    return [s for s in sections if vtuple(s[0]) > vtuple(last)]


def parse_changelog_md(text):
    sections = []
    for m in re.finditer(r"^## +v?(\d+(?:\.\d+)+)\s*\n(.*?)(?=^## |\Z)", text, re.M | re.S):
        sections.append((m.group(1), m.group(2).strip()))
    return sections


def parse_command_changelog(text):
    # agy changelog の形式: "1.5.21:" の行のあとに "· 項目" が続く
    sections = []
    for m in re.finditer(r"^(\d+(?:\.\d+)+):\s*\n(.*?)(?=^\d+(?:\.\d+)+:\s*$|\Z)", text, re.M | re.S):
        sections.append((m.group(1), m.group(2).strip()))
    return sections


def split_fixes(body):
    """箇条書きを新機能・変更と修正（Fixed で始まる行）に分ける。修正は件数だけ渡す。"""
    features, fixed = [], 0
    for line in body.splitlines():
        m = re.match(r"^\s*[-*·]\s+(.*)", line)
        if not m:
            continue
        if re.match(r"(?:\w+:\s*)?Fixed\b", m.group(1)):
            fixed += 1
        else:
            features.append(m.group(1))
    return {"features": features, "fixed_count": fixed}


def collect_changelog_md(src, seen):
    sections = parse_changelog_md(http_get(src["url"]))
    items = [{"version": v, **split_fixes(b), "url": src["link"]} for v, b in newer_versions(sections, seen.get("last_version"))]
    return items, (sections[0][0] if sections else None)


def collect_github_releases(src, seen):
    url = f"https://api.github.com/repos/{src['repo']}/releases?per_page=30"
    rels = json.loads(http_get(url, accept="application/vnd.github+json"))
    rels = [r for r in rels if not r.get("prerelease") and not r.get("draft")]
    prefix = src.get("tag_prefix", "")
    sections = []
    for r in rels:
        tag = r["tag_name"]
        ver = tag[len(prefix):] if tag.startswith(prefix) else tag
        sections.append((ver, r))
    sections.sort(key=lambda s: vtuple(s[0]), reverse=True)
    items = [
        {"version": v, "date": r["published_at"][:10], "body": (r.get("body") or "").strip(), "url": r["html_url"]}
        for v, r in newer_versions(sections, seen.get("last_version"))
    ]
    return items, (sections[0][0] if sections else None)


def collect_command_changelog(src, seen):
    out = subprocess.run(src["command"], capture_output=True, text=True, timeout=120, check=True).stdout
    sections = parse_command_changelog(out)
    items = [{"version": v, **split_fixes(b), "url": None} for v, b in newer_versions(sections, seen.get("last_version"))]
    return items, (sections[0][0] if sections else None)


def collect_antigravity_md(src, seen):
    """Antigravity 公式 changelog.md の指定節（例: ## Antigravity CLI）を版ごとに分ける。
    版の見出しは ### [v1.5.16](/releases?tab=cli&version=1.5.16 ...)、続いて日付・題名・要約・箇条書き。"""
    text = http_get(src["url"])
    m = re.search(rf"^## {re.escape(src['section'])}\s*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        raise ValueError(f"節 {src['section']} が見つからない")
    sections = []
    for v in re.finditer(r"^### \[v(\d+(?:\.\d+)+)\]\(([^ )]+)[^)]*\)\s*\n(.*?)(?=^### \[v|\Z)", m.group(1), re.M | re.S):
        sections.append((v.group(1), (v.group(2), v.group(3))))
    items = []
    for ver, (path, body) in newer_versions(sections, seen.get("last_version")):
        date = re.search(r"^([A-Z][a-z]+ \d{1,2}, \d{4})\s*$", body, re.M)
        title = re.search(r"^### (.+)$", body, re.M)
        summary = re.search(r"^(?![#*\-\s]|Latest|[A-Z][a-z]+ \d{1,2}, \d{4})(.+)$", body, re.M)
        items.append({
            "version": ver,
            "date": dt.datetime.strptime(date.group(1), "%B %d, %Y").date().isoformat() if date else None,
            "title": title.group(1).strip() if title else None,
            "summary": summary.group(1).strip() if summary else None,
            **split_fixes(body),
            "url": src["base"] + path,
        })
    return items, (sections[0][0] if sections else None)


def collect_rss(src, seen):
    """RSS の item のうち、seen の last_date より後（初回は既定のさかのぼり日数）のものを返す。
    exclude_url_patterns に一致するリンク（顧客事例など）は除く。製品の発表かどうかの選別はエージェントが行う。"""
    root = ET.fromstring(http_get(src["url"]))
    since = seen.get("last_date") or (dt.date.today() - dt.timedelta(days=FIRST_RUN_LOOKBACK_DAYS + 1)).isoformat()
    jst = dt.timezone(dt.timedelta(hours=9))
    items, latest = [], None
    for it in root.iter("item"):
        link = (it.findtext("link") or "").strip()
        if any(p in link for p in src.get("exclude_url_patterns", [])):
            continue
        date = parsedate_to_datetime(it.findtext("pubDate")).astimezone(jst).date().isoformat()
        latest = max(latest or date, date)
        if date <= since:
            continue
        desc = re.sub(r"<[^>]+>", " ", it.findtext("description") or "")
        items.append({
            "date": date,
            "title": (it.findtext("title") or "").strip(),
            "categories": [c.text for c in it.findall("category") if c.text],
            "description": re.sub(r"\s+", " ", desc).strip()[:600],
            "url": link,
        })
    return items, latest


COLLECTORS = {
    "changelog_md": collect_changelog_md,
    "github_releases": collect_github_releases,
    "command_changelog": collect_command_changelog,
    "antigravity_md": collect_antigravity_md,
    "rss": collect_rss,
}


def load_json(path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def collect():
    sources = load_json(SOURCES, {})["sources"]
    seen_all = load_json(SEEN, {})
    today = dt.date.today()
    result = {"generated_at": dt.datetime.now().astimezone().isoformat(timespec="seconds"), "sources": []}
    for src in sources:
        seen = seen_all.get(src["id"], {})
        entry = {"id": src["id"], "name": src["name"], "audience": src["audience"], "kind": src["kind"]}
        if src["kind"] == "web":
            since = seen.get("last_date") or (today - dt.timedelta(days=FIRST_RUN_LOOKBACK_DAYS + 1)).isoformat()
            entry.update(status="fetch_with_agent", url=src["url"], newer_than=since)
        else:
            try:
                items, latest = COLLECTORS[src["kind"]](src, seen)
                key = "latest_date" if src["kind"] == "rss" else "latest_version"
                entry.update(status="new" if items else "none", items=items, **{key: latest})
            except (urllib.error.URLError, subprocess.SubprocessError, OSError, ValueError, KeyError) as e:
                entry.update(status="error", error=f"{type(e).__name__}: {e}")
        result["sources"].append(entry)
    return result


def update_seen(collected_path, web_dates):
    collected = load_json(Path(collected_path), None)
    if collected is None:
        sys.exit(f"{collected_path} が見つかりません")
    seen_all = load_json(SEEN, {})
    for entry in collected["sources"]:
        if entry.get("status") in ("new", "none") and entry.get("latest_version"):
            seen_all.setdefault(entry["id"], {})["last_version"] = entry["latest_version"]
        if entry.get("status") in ("new", "none") and entry.get("latest_date"):
            seen_all.setdefault(entry["id"], {})["last_date"] = entry["latest_date"]
    for kv in web_dates:
        sid, _, date = kv.partition("=")
        dt.date.fromisoformat(date)  # 形式チェック
        seen_all.setdefault(sid, {})["last_date"] = date
    SEEN.parent.mkdir(parents=True, exist_ok=True)
    SEEN.write_text(json.dumps(seen_all, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(seen_all, ensure_ascii=False, indent=2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--update-seen", metavar="COLLECTED_JSON")
    ap.add_argument("--web", action="append", default=[], metavar="ID=YYYY-MM-DD",
                    help="web 源で記事にした最新の日付（--update-seen と併用）")
    args = ap.parse_args()
    if args.update_seen:
        update_seen(args.update_seen, args.web)
    else:
        json.dump(collect(), sys.stdout, ensure_ascii=False, indent=2)
        print()


if __name__ == "__main__":
    main()
