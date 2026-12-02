#!/usr/bin/env python3
"""agy が生成した PNG を幅 1200px の WebP（約 50KB）にして記事フォルダへ置き、元の PNG を消す。

使い方:
  python3 scripts/ai_digest/cover.py <生成された.png> content/posts/YYYY-MM-DD-ai-digest/

PNG のまま commit すると 1 枚 1MB 超になり、毎日分がリポジトリに積み上がるため。
"""
import sys
from pathlib import Path

from PIL import Image


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, outdir = Path(sys.argv[1]), Path(sys.argv[2])
    out = outdir / "cover.webp"
    with Image.open(src) as im:
        im = im.convert("RGB")
        im.thumbnail((1200, 1200))
        im.save(out, "WEBP", quality=80, method=6)
        size = im.size
    src.unlink()
    print(f"{out} {size[0]}x{size[1]} {out.stat().st_size // 1024}KB")


if __name__ == "__main__":
    main()
