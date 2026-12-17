#!/usr/bin/env python3
"""フロントエンドセキュリティ日報の情報源から、前回より後の更新を集める。

使い方:
  python3 scripts/frontend_security/collect.py [--since 2026-12-16T00:00:00+09:00] > collected.json
      # 差分を JSON で標準出力へ。--since は seen.json の記録より優先する（初回・やり直し用）
  python3 scripts/frontend_security/collect.py --update-seen collected.json [--web firefox=2026-12-16 ...]
      # 記事にした分を data/frontend-security/seen.json へ記録する

機械で取れる源（ghsa / rss / atom / kev / nvd）は項目まで取る。web 源（Firefox・Safari）はページの構造が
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
import time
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


def collect_kev(src, since, seen):
    """CISA KEV（悪用が確認された脆弱性の一覧）のうち、全体にかかわる製品（言語・基盤・Linux kernel）の追加分。
    dateAdded は日付しか無い（米国の日付）ので、基準日と同じ日も見直し、記録済みの CVE 番号（seen の ids）で重複を除く。"""
    data = json.loads(http_get(src["url"]))
    since_date = since.astimezone(JST).date()
    seen_ids = set(seen.get("ids") or [])
    rules = [(r["label"], re.compile(r["vendor"]), re.compile(r["product"])) for r in src["products"]]
    items, latest = [], None
    for v in data["vulnerabilities"]:
        added = dt.date.fromisoformat(v["dateAdded"])
        if added < since_date:
            continue
        label = next((l for l, vr, pr in rules if vr.search(v["vendorProject"]) and pr.search(v["product"])), None)
        latest = max(latest or added, added)
        if not label or v["cveID"] in seen_ids:
            continue
        items.append({
            "date_added": v["dateAdded"], "label": label, "cve_id": v["cveID"],
            "vendor_product": f'{v["vendorProject"]} {v["product"]}',
            "name": v["vulnerabilityName"], "description": v["shortDescription"],
            "required_action": v["requiredAction"], "due_date": v["dueDate"],
            "ransomware": v.get("knownRansomwareCampaignUse"), "notes": v.get("notes"),
            "url": f'https://nvd.nist.gov/vuln/detail/{v["cveID"]}',
        })
    # 記録用: いちばん新しい追加日と、その日に追加された対象外も含む全 CVE 番号（翌日の重複除け）
    latest_ids = sorted(v["cveID"] for v in data["vulnerabilities"]
                        if latest and v["dateAdded"] == latest.isoformat())
    latest_dt = dt.datetime.combine(latest, dt.time(), JST) if latest else None
    return items, latest_dt, {"catalog_version": data.get("catalogVersion"), "seen_ids": latest_ids}


def max_cvss(cve):
    """CNA・NVD・CISA ADP のどれかが付けた CVSS（v3.x / v4.0）のうち最大のもの。公開直後は CNA の値しか無いことが多い。"""
    best = None
    for key, metrics in (cve.get("metrics") or {}).items():
        if not key.startswith(("cvssMetricV3", "cvssMetricV4")):
            continue
        for m in metrics:
            d = m.get("cvssData") or {}
            if d.get("baseScore") is not None and (best is None or d["baseScore"] > best["score"]):
                best = {"score": d["baseScore"], "severity": d.get("baseSeverity"),
                        "version": d.get("version"), "source": m.get("source")}
    return best


def nvd_get(params):
    url = "https://services.nvd.nist.gov/rest/json/cves/2.0?" + urllib.parse.urlencode(params)
    for attempt in range(3):
        try:
            return json.loads(http_get(url))
        except urllib.error.HTTPError as e:
            # API キーなしは 30 秒に 5 回まで。混雑時は 403 / 503 が返るので間を空けてやり直す
            if e.code not in (403, 429, 503) or attempt == 2:
                raise
            time.sleep(15)


def collect_nvd(src, since, seen):
    """NVD に前回以降に公開された CVE のうち、主要言語・基盤の本体で CVSS が min_cvss 以上のもの。
    製品は「CVE を発行した組織（CNA。NVD の sourceIdentifier）× 説明文の製品名」で判定する。
    CNA が製品の開発元（php.net・openssl.org・apache.org など）なので、説明文の正規表現だけで拾うより誤検出が少なく、
    NVD の CPE 付与（数日〜数週間遅れる）を待たずに公開当日に拾える。"""
    rules = [{**r, "cna": set(r["cna"]) if r.get("cna") else None,
              "include": re.compile(r["include"]) if r.get("include") else None,
              "exclude": re.compile(r["exclude"]) if r.get("exclude") else None} for r in src["products"]]
    now = dt.datetime.now(dt.timezone.utc)
    start = max(since.astimezone(dt.timezone.utc), now - dt.timedelta(days=119))  # NVD の期間指定は 120 日まで
    fmt = "%Y-%m-%dT%H:%M:%S.000Z"
    items, latest, idx, total = [], None, 0, None
    while total is None or idx < total:
        if idx:
            time.sleep(7)
        page = nvd_get({"pubStartDate": start.strftime(fmt), "pubEndDate": now.strftime(fmt),
                        "resultsPerPage": 2000, "startIndex": idx})
        total = page["totalResults"]
        idx += page["resultsPerPage"] or 2000
        for v in page["vulnerabilities"]:
            c = v["cve"]
            pub = dt.datetime.fromisoformat(c["published"]).replace(tzinfo=dt.timezone.utc)
            latest = max(latest or pub, pub)
            if pub <= since or c.get("vulnStatus") == "Rejected":
                continue
            desc = next((d["value"] for d in c["descriptions"] if d["lang"] == "en"), "")
            label = next((r["label"] for r in rules
                          if (r["cna"] is None or c["sourceIdentifier"] in r["cna"])
                          and (r["include"] is None or r["include"].search(desc))
                          and not (r["exclude"] and r["exclude"].search(desc))), None)
            if not label:
                continue
            score = max_cvss(c)
            if not score or score["score"] < src["min_cvss"]:
                continue
            items.append({
                "published": iso(pub), "label": label, "cve_id": c["id"], "cna": c["sourceIdentifier"],
                "cvss": score, "description": strip_html(desc, 1200),
                "references": [r["url"] for r in c.get("references") or []][:8],
                "url": f'https://nvd.nist.gov/vuln/detail/{c["id"]}',
            })
    return items, latest, {}


COLLECTORS = {"ghsa": collect_ghsa, "rss": collect_rss, "atom": collect_atom,
              "kev": collect_kev, "nvd": collect_nvd}
# 前回の記録（seen）も使う源。戻り値の 3 つ目は entry に足す付加情報
WITH_SEEN = {"kev", "nvd"}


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
                if src["kind"] in WITH_SEEN:
                    items, latest, extra = COLLECTORS[src["kind"]](src, since, seen)
                    entry.update(extra)
                else:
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
            rec = seen_all.setdefault(entry["id"], {})
            if not cur or parse_iso(entry["latest_seen"]) > parse_iso(cur):
                rec["last_seen"] = entry["latest_seen"]
                if "seen_ids" in entry:
                    rec["ids"] = entry["seen_ids"]
            elif "seen_ids" in entry and parse_iso(entry["latest_seen"]) == parse_iso(cur):
                # KEV: 同じ追加日にあとから足された分を記録に加える
                rec["ids"] = sorted(set(rec.get("ids") or []) | set(entry["seen_ids"]))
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
