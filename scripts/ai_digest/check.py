#!/usr/bin/env python3
"""AI ダイジェスト記事の機械チェック。問題があれば一覧を出して終了コード 1。

使い方:
  python3 scripts/ai_digest/check.py content/posts/YYYY-MM-DD-ai-digest/index.md

検査すること（存在しない機能を公開しないための最低限の歯止め）:
- frontmatter: title / date / draft: false / hiddenInHomeList: true / tags に ai-digest
- 「### 」で始まる各項目に、原文の引用（"> " で始まる行）と出典 URL（https://）がある
- 「## 開発者向け」節の各箇条書きに出典 URL がある
- cover.image に書いたファイルが記事フォルダにある
- テンプレートの埋め残し（{{ / <!-- / TODO / TBD）が無い
"""
import re
import sys
from pathlib import Path


def split_frontmatter(text):
    m = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.S)
    return (m.group(1), m.group(2)) if m else (None, text)


def sections(body, level):
    """見出しレベル level の節を (見出し, 本文) で返す。"""
    mark = "#" * level + " "
    parts = re.split(rf"^(?={re.escape(mark)})", body, flags=re.M)
    return [(p.splitlines()[0], p) for p in parts if p.startswith(mark)]


def check(path):
    errors = []
    md = Path(path)
    text = md.read_text(encoding="utf-8")
    fm, body = split_frontmatter(text)
    if fm is None:
        return ["frontmatter（--- で囲まれた YAML）がない"]

    for key, pattern in [
        ("title", r"^title:\s*\S"),
        ("date", r"^date:\s*\d{4}-\d{2}-\d{2}"),
        ("draft: false", r"^draft:\s*false\s*$"),
        ("hiddenInHomeList: true", r"^hiddenInHomeList:\s*true\s*$"),
        ("tags に ai-digest", r'^tags:\s*\[.*"ai-digest".*\]'),
    ]:
        if not re.search(pattern, fm, re.M):
            errors.append(f"frontmatter: {key} がない")

    cover = re.search(r"^\s+image:\s*\"?([^\"\n]+)\"?\s*$", fm, re.M)
    if cover and not cover.group(1).startswith("http") and not (md.parent / cover.group(1).strip()).exists():
        errors.append(f"frontmatter: cover.image のファイル {cover.group(1)} が記事フォルダにない")

    n_items = 0
    for h2, sec2 in sections(body, 2):
        for head, sec in sections(sec2, 3):
            n_items += 1
            where = f"{h2} > {head}"
            if not re.search(r"^> \S", sec, re.M):
                errors.append(f"{where}: 原文の引用（> で始まる行）がない")
            if "https://" not in sec:
                errors.append(f"{where}: 出典 URL がない")
    if not n_items:
        errors.append("「### 」の詳しい解説の項目が 1 つもない")

    for head, sec in sections(body, 2):
        if head.startswith("## 開発者向け"):
            for line in sec.splitlines():
                if re.match(r"^- ", line) and "https://" not in line:
                    errors.append(f"開発者向けの項目に出典 URL がない: {line[:60]}")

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
