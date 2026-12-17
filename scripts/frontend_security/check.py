#!/usr/bin/env python3
"""フロントエンドセキュリティ日報の機械チェック。問題があれば一覧を出して終了コード 1。

使い方:
  python3 scripts/frontend_security/check.py content/posts/YYYY-MM-DD-frontend-security/index.md

検査すること（存在しない告知・版番号を公開しないための最低限の歯止め）:
- frontmatter: title（12〜35 字。目安は 25 字前後）/ date / draft: false / hiddenInHomeList: true /
  tags に frontend-security / alertLevel が high・medium・low・none のどれか
- 本文先頭の警戒度の行が alertLevel と一致する
- 「## 今日の要点」「## 分野別」「## 対応チェックリスト」「## 出典」がこの順にある
- すべての見出しの直後が空行
- 「## 分野別」に 5 分野（Node.js / npm、React / Next.js、ブラウザ、Vite / TypeScript、全体にかかわるもの）がこの順にあり、
  各「### 」節に出典 URL（https://）か「更新なし」がある
- 「## 出典」に https:// の行が 1 つ以上ある（alertLevel が none の日も、確認した情報源を並べる）
- テンプレートの埋め残し（{{ / <!-- / TODO / TBD）が無い
"""
import re
import sys
from pathlib import Path

LEVELS = {"high": "高", "medium": "中", "low": "低", "none": "特記なし"}
REQUIRED_H2 = ["## 今日の要点", "## 分野別", "## 対応チェックリスト", "## 出典"]
# 2026-12-19 号から「全体にかかわるもの」を足した（それより前の号はこの検査に通らない。過去号は書き換えない）
AREAS = ["### Node.js / npm", "### React / Next.js", "### ブラウザ", "### Vite / TypeScript", "### 全体にかかわるもの"]


def split_frontmatter(text):
    m = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.S)
    return (m.group(1), m.group(2)) if m else (None, text)


def sections(body, level):
    mark = "#" * level + " "
    parts = re.split(rf"^(?={re.escape(mark)})", body, flags=re.M)
    return [(p.splitlines()[0], p) for p in parts if p.startswith(mark)]


def check(path):
    errors = []
    text = Path(path).read_text(encoding="utf-8")
    fm, body = split_frontmatter(text)
    if fm is None:
        return ["frontmatter（--- で囲まれた YAML）がない"]

    for key, pattern in [
        ("date", r"^date:\s*\d{4}-\d{2}-\d{2}"),
        ("draft: false", r"^draft:\s*false\s*$"),
        ("hiddenInHomeList: true", r"^hiddenInHomeList:\s*true\s*$"),
        ("tags に frontend-security", r'^tags:\s*\[.*"frontend-security".*\]'),
    ]:
        if not re.search(pattern, fm, re.M):
            errors.append(f"frontmatter: {key} がない")

    title = re.search(r'^title:\s*"(.*)"\s*$', fm, re.M)
    if not title:
        errors.append('frontmatter: title がない（"..." で囲む）')
    elif not 12 <= len(title.group(1)) <= 35:
        errors.append(f"frontmatter: title が {len(title.group(1))} 字（25 字前後にする）")

    level = re.search(r'^alertLevel:\s*"?(\w+)"?\s*$', fm, re.M)
    if not level or level.group(1) not in LEVELS:
        errors.append(f"frontmatter: alertLevel が {'/'.join(LEVELS)} のどれかでない")
    else:
        first = next((l for l in body.splitlines() if l.strip()), "")
        if not first.startswith(f"> **警戒度: {LEVELS[level.group(1)]}**"):
            errors.append(f"本文先頭が「> **警戒度: {LEVELS[level.group(1)]}**」で始まっていない")

    lines = body.splitlines()
    for i, line in enumerate(lines):
        if re.match(r"^#{1,6} ", line) and i + 1 < len(lines) and lines[i + 1].strip():
            errors.append(f"見出しの直後が空行でない: {line}")

    h2s = [h for h, _ in sections(body, 2)]
    pos = [h2s.index(h) if h in h2s else -1 for h in REQUIRED_H2]
    for h, p in zip(REQUIRED_H2, pos):
        if p < 0:
            errors.append(f"「{h}」がない")
    if all(p >= 0 for p in pos) and pos != sorted(pos):
        errors.append("今日の要点 → 分野別 → 対応チェックリスト → 出典 の順になっていない")

    for h2, sec2 in sections(body, 2):
        if h2 == "## 分野別":
            subs = sections(sec2, 3)
            if [h for h, _ in subs] != AREAS:
                errors.append(f"「## 分野別」の分野が {' / '.join(h[4:] for h in AREAS)} の順の 5 つになっていない")
            for head, sec in subs:
                if "https://" not in sec and "更新なし" not in sec:
                    errors.append(f"{head}: 出典 URL も「更新なし」も無い")
        if h2 == "## 出典" and "https://" not in sec2:
            errors.append("「## 出典」に URL が無い")

    for token in ("{{", "<!--", "TODO", "TBD"):
        if token in body:
            errors.append(f"埋め残し {token} がある")
    return errors


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    errors = check(sys.argv[1])
    for e in errors:
        print(f"NG: {e}")
    if errors:
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
