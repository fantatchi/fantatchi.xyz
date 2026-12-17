#!/usr/bin/env python3
"""フロントエンドセキュリティ日報の情報源から、前回より後の更新を集める。

使い方:
  python3 scripts/frontend_security/collect.py [--since 2026-12-16T00:00:00+09:00] > collected.json
      # 差分を JSON で標準出力へ。--since は seen.json の記録より優先する（初回・やり直し用）
  python3 scripts/frontend_security/collect.py --update-seen collected.json [--web firefox=2026-12-16 ...]
      # 記事にした分を data/frontend-security/seen.json へ記録する

機械で取れる源（ghsa / rss / atom）は項目まで取る。web 源（Firefox・Safari）はページの構造が
変わりやすいので取得はエージェント（WebFetch）に任せ、URL と基準日（この日付より後が新規）だけを渡す。
基準は日付でなく日時（ISO 8601）で持つ。同じ日の 6:00 より後に出た告知を翌日に取りこぼさないため。
seen.json は --update-seen を呼ぶまで変えない（途中で失敗しても取りこぼさないため）。
ai-digest の collect.py とは独立に保つ（片方の変更でもう片方を壊さないため）。
"""
import argparse
import datetime as dt
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent
SOURCES = HERE / "sources.json"
SEEN = REPO_ROOT / "data" / "frontend-security" / "seen.json"
UA = "fantatchi-xyz-frontend-security/1.0"
TIMEOUT = 30
JST = dt.timezone(dt.timedelta(hours=9))
# seen.json に記録が無い源は、この日数だけさかのぼって新規とみなす
FIRST_RUN_LOOKBACK_DAYS = 2
ATOM = {"a": "http://www.w3.org/2005/Atom"}


def http_get(url, accept=None):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    if accept:
        req.add_header("Accept", accept)
    with urllib.request.urlopen(req, timeout=TIMEOUT) as res:
        return res.read().decode("utf-8")


def parse_iso(s):
    t = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    return t if t.tzinfo else t.replace(tzinfo=JST)


def iso(t):
    return t.astimezone(JST).isoformat(timespec="seconds")


def strip_html(s, limit=600):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()[:limit]


def title_ok(src, title):
    pats = src.get("title_patterns")
    return not pats or any(re.search(p, title) for p in pats)


def collect_ghsa(src, since):
    """GitHub Advisory Database の reviewed（人が確認済み）の npm 告知のうち、対象パッケージに当たるもの。
    type=reviewed に絞ることで malware（npm サプライチェーン全般。対象外）を除く。"""
    q = urllib.parse.urlencode({
        "ecosystem": "npm", "type": "reviewed", "per_page": 100,
        "affects": ",".join(src["packages"]),
        "published": f">={since.astimezone(dt.timezone.utc).date().isoformat()}",
    })
    advs = json.loads(http_get(f"https://api.github.com/advisories?{q}", accept="application/vnd.github+json"))
    items, latest = [], None
    for a in advs:
        pub = parse_iso(a["published_at"])
        latest = max(latest or pub, pub)
        if pub <= since:
            continue
        cvss = (a.get("cvss_severities") or {}).get("cvss_v4") or (a.get("cvss_severities") or {}).get("cvss_v3") or a.get("cvss") or {}
        items.append({
            "published": iso(pub),
            "ghsa_id": a["ghsa_id"],
            "cve_id": a.get("cve_id"),
            "severity": a.get("severity"),
            "cvss_score": cvss.get("score"),
            "summary": a.get("summary"),
            "affected": [
                {"package": v["package"]["name"], "vulnerable": v.get("vulnerable_version_range"),
                 "patched": v.get("first_patched_version")}
                for v in a.get("vulnerabilities") or []
            ],
            "url": a["html_url"],
        })
    return items, latest


def collect_rss(src, since):
    root = ET.fromstring(http_get(src["url"]))
    items, latest = [], None
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        pub = parsedate_to_datetime(it.findtext("pubDate"))
        latest = max(latest or pub, pub)
        if pub <= since or not title_ok(src, title):
            continue
        items.append({"published": iso(pub), "title": title,
                      "description": strip_html(it.findtext("description")),
                      "url": (it.findtext("link") or "").strip()})
    return items, latest


def collect_atom(src, since):
    root = ET.fromstring(http_get(src["url"]))
    items, latest = [], None
    for e in root.findall("a:entry", ATOM):
        title = (e.findtext("a:title", namespaces=ATOM) or "").strip()
        pub = parse_iso(e.findtext("a:published", namespaces=ATOM))
        latest = max(latest or pub, pub)
        if pub <= since or not title_ok(src, title):
            continue
        link = next((l.get("href") for l in e.findall("a:link", ATOM) if l.get("rel") == "alternate"), None)
        items.append({"published": iso(pub), "title": title,
                      "content": strip_html(e.findtext("a:content", namespaces=ATOM), 3000), "url": link})
    return items, latest


COLLECTORS = {"ghsa": collect_ghsa, "rss": collect_rss, "atom": collect_atom}


def load_json(path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def collect(since_override=None):
    sources = load_json(SOURCES, {})["sources"]
    seen_all = load_json(SEEN, {})
    now = dt.datetime.now(JST)
    default_since = now - dt.timedelta(days=FIRST_RUN_LOOKBACK_DAYS)
    result = {"generated_at": iso(now), "sources": []}
    for src in sources:
        seen = seen_all.get(src["id"], {})
        entry = {"id": src["id"], "name": src["name"], "area": src["area"], "kind": src["kind"]}
        if src["kind"] == "web":
            since = since_override.date().isoformat() if since_override else (
                seen.get("last_date") or default_since.date().isoformat())
            entry.update(status="fetch_with_agent", url=src["url"], newer_than=since)
        else:
            since = since_override or (parse_iso(seen["last_seen"]) if seen.get("last_seen") else default_since)
            entry["newer_than"] = iso(since)
            try:
                items, latest = COLLECTORS[src["kind"]](src, since)
                entry.update(status="new" if items else "none", items=items,
                             latest_seen=iso(latest) if latest else None)
            except (urllib.error.URLError, OSError, ValueError, KeyError, TypeError, ET.ParseError) as e:
                entry.update(status="error", error=f"{type(e).__name__}: {e}")
        result["sources"].append(entry)
    return result


def update_seen(collected_path, web_dates):
    collected = load_json(Path(collected_path), None)
    if collected is None:
        sys.exit(f"{collected_path} が見つかりません")
    seen_all = load_json(SEEN, {})
    for entry in collected["sources"]:
        if entry.get("status") in ("new", "none") and entry.get("latest_seen"):
            cur = seen_all.get(entry["id"], {}).get("last_seen")
            # 記録は進める方向にだけ動かす（--since でさかのぼって集めた回に戻さないため）
            if not cur or parse_iso(entry["latest_seen"]) > parse_iso(cur):
                seen_all.setdefault(entry["id"], {})["last_seen"] = entry["latest_seen"]
    for kv in web_dates:
        sid, _, date = kv.partition("=")
        dt.date.fromisoformat(date)  # 形式チェック
        seen_all.setdefault(sid, {})["last_date"] = date
    SEEN.parent.mkdir(parents=True, exist_ok=True)
    SEEN.write_text(json.dumps(seen_all, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(seen_all, ensure_ascii=False, indent=2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", metavar="ISO_DATETIME", help="この日時より後を新規とみなす（seen.json より優先）")
    ap.add_argument("--update-seen", metavar="COLLECTED_JSON")
    ap.add_argument("--web", action="append", default=[], metavar="ID=YYYY-MM-DD",
                    help="web 源で拾えた最新の日付（--update-seen と併用）")
    args = ap.parse_args()
    if args.update_seen:
        update_seen(args.update_seen, args.web)
    else:
        json.dump(collect(parse_iso(args.since) if args.since else None), sys.stdout, ensure_ascii=False, indent=2)
        print()


if __name__ == "__main__":
    main()
