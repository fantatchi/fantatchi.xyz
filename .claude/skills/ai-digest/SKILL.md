---
name: ai-digest
description: Claude Code・Codex・Antigravity CLI の changelog、Claude・ChatGPT・Gemini のリリースノート、Anthropic・OpenAI・Google のニュースから前回以降の更新を集め、AI の使い方への影響が大きい順に並べた日次ダイジェスト記事を fantatchi.xyz に書いて公開（または公開用 PR を作成）する。Muse の定期実行（毎日 6:00 JST）から無人で呼ばれる。「AI ダイジェストを作って」「今日の AI ニュースをまとめて」で使う。
---

# AI アップデート日報

毎朝、AI 製品の公式な更新情報を集め、AI をあまり使っていない人にも伝わる日報記事にする。
無人で動く前提で書いている。**ユーザーに質問しない。迷ったら載せない側に倒す。**

## 守ること（最優先）

- **公式ページに書かれていないことは書かない**。機能・対象プラン・地域・日付はすべて取得した原文にある範囲だけ。推測で補わない。原文に無ければ「公式ページに記載がありません」と書く
- 一般向けの詳しい解説には、原文を**そのまま**引用する（`> ` の行）。言い換えた文を引用の形で書かない
- 取得できなかった情報源は、記事の「取得できなかった情報源」に理由つきで書く。黙って省かない
- 文体は説明調の通常の文体（エッセイ調にしない）。Claude Code の用語は公式ドキュメント日本語版の表記（CLAUDE.md・スキル・フック・プラグイン など）
- 専門用語は初出で 1 行の言い換えを添え、末尾の「用語メモ」にも入れる
- 製品はサービス名で書く（Claude Code・Codex・Antigravity CLI など）。`agy` のようなコマンド名を製品名として使わない（`sources.json` の `name` が記事での表記）

## 手順

作業場所はリポジトリのルート（WSL の `~/work/fantatchi.xyz`）。以下 `$D` は `TZ=Asia/Tokyo date +%F` の日付。

### 1. 準備

```bash
git switch main && git pull --rebase --ff-only
```

- 作業ツリーに未コミットの変更があれば何もせず `blocked`（summary に `git status --short` の要約）で終える
- `content/posts/$D-ai-digest/` がある、または `git ls-remote --heads origin digest/$D` が返る → 今日は作成済み。`done`（summary: 作成済み）で終える
- 設定を読む: `cat data/ai-digest/config.json`（`publish_mode`: `approval` か `auto`）

### 2. 収集

```bash
W=$(mktemp -d)
python3 scripts/ai_digest/collect.py > $W/collected.json
```

- `status: new` の源は `items` に新しい版がある。`features` が新機能・変更の行、`fixed_count` は修正の件数（Codex は `body` に本文）
- `status: error` の源は「取得できなかった情報源」に入れる
- `kind: rss` の源（OpenAI・Google のニュース）は `items` に日付・題名・カテゴリ・要約・URL がある。本文が要る項目だけ WebFetch で記事を読む
- `status: fetch_with_agent` の源（Claude / ChatGPT / Gemini のリリースノートと Anthropic のニュース）は WebFetch で `url` を読み、**`newer_than` より後の日付**の項目だけを拾う。各項目について日付・見出し・原文 1〜2 文（そのまま）・リンク先 URL を控える。取得に失敗したら「取得できなかった情報源」へ
- web 源ごとに、拾った項目のうち最新の日付を控える（手順 7 で記録する。項目が無ければ記録しない）

### 3. 選別と並べ替え

**一般向け**（Claude / ChatGPT / Gemini のアプリ）と**開発者向け**（Claude Code / Codex / Antigravity CLI）を分ける。同じ基準で並べると開発者向けの細かい変更が上位を占めるため。

一般向けの各項目に点を付け、合計の高い順に並べる:

| 観点 | 点 |
|---|---|
| 使い方が変わる度合い: 新しいことができる 3 / 今あることが大きく楽になる 2 / 小さな改善 1 / 修正のみ 0 | 0–3 |
| 届く範囲: 無料を含む一般の利用者 2 / 有料プラン・特定の端末 1 / 法人・一部の地域のみ 0 | 0–2 |
| 今すぐ使えるか: 正式提供 1 / ベータ・順次提供・予告 0 | 0–1 |

開発者向けは、新機能と使い方が変わる変更だけを選ぶ（目安は 1 製品あたり 3 行まで）。修正（Fixed）は、使い方に影響するもの以外は書かない。Claude Code は 1 版で 100 行を超えることがあるので、読者が「試してみたい」と思えるものを優先する。

**ニュース**（`audience: news`。Anthropic・OpenAI・Google）は、次のどれかに当たる記事だけを候補にする。迷ったら載せない。

- 新しいモデルの発表・提供開始
- 利用者が使える新製品・新機能の提供開始（提供時期が決まった予告を含む）
- 料金・プラン・提供地域の変更

研究・論文、方針や考え方の文章、提携・投資、顧客事例、イベント告知、採用は載せない。ニュースの源は「今日は更新がなかったもの」に挙げない（製品ではないため）。候補にした記事は、一般の利用者が使うものなら一般向け、開発者向けの API やツールなら開発者向けとして、同じ基準で点を付ける。リリースノートと同じ内容のニュースは 1 項目にまとめ、出典を両方書く。

**一般向け・開発者向けとも 0 件**なら記事は作らない。手順 7 の記録だけ行い、`done`（summary: 更新なし）で終える。

### 4. 執筆

`.claude/skills/ai-digest/template.md` の型で `content/posts/$D-ai-digest/index.md` を書く。

- タイトル: `AI アップデート日報 $D - <いちばん大きい変化を読者の言葉で>`
- 一般向けの上位 3 件は詳しく書く（`##` 見出し + `### 何が変わったか`）。4 件目以降と開発者向けは表とまとめで 1 行ずつ
- 一般向けが 0 件の日は、詳しい解説を開発者向けの上位 1〜2 件で書く（同じ型。引用は changelog の原文）
- 英語の原文は引用の直後に和訳を付ける
- テンプレートの `{{ }}` と `<!-- -->` は残さない

### 5. アイキャッチ画像（agy）

その日の 1 位の題材から、**文字を含まない**イラストを agy に作らせる:

```bash
timeout 600 agy --mode auto -p "Nano Banana（Gemini の画像生成）で、ブログ記事のアイキャッチ画像を 1 枚生成し、$W/cover.png として保存してください。題材: <1 位の内容を日常の場面に置き換えた描写>。フラットで温かいイラスト調、横長 16:9。画像の中に文字・ロゴ・数字・実在の製品ロゴやブランドは一切入れない。保存後、ファイルパスと実寸だけを 1 行で答えてください。"
python3 scripts/ai_digest/cover.py $W/cover.png content/posts/$D-ai-digest/
```

- 生成した画像は Read で目視し、文字やロゴが入っていたら 1 回だけ作り直す
- 失敗した、または 2 回とも文字が入った場合は画像なしで進める（frontmatter の `cover` 3 行を消す）。画像が無いことは記事の公開を止める理由にしない

### 6. 検証

```bash
python3 scripts/ai_digest/check.py content/posts/$D-ai-digest/index.md
rm -rf public && hugo --gc --minify
```

（hugo は snap 版で、`/tmp` に書き出すとホスト側から見えない。出力先は git の管理外の `public/` にする）

- 両方とも終了コード 0 であること（パイプでつながず単独で実行し、終了コードを見る）
- `grep -c "$D-ai-digest" public/index.html` が 0（トップの一覧に出ていない）、`public/posts/$D-ai-digest/index.html` があること
- 失敗したら直して再実行する。同じ失敗が 2 回続いたら `failed` で終える
- 最後に、記事の各項目を控えた原文と見比べ、原文に無い主張が混ざっていないか読み直す

### 7. 公開と記録

commit メッセージは日本語。Claude の表記（Co-Authored-By など）は付けない。

**approval モード**（最初の 2 週間）:

```bash
git switch -c digest/$D
git add content/posts/$D-ai-digest && git commit -m "AI アップデート日報 $D を追加"
git push -u origin digest/$D
GH_TOKEN="$(gh auth token --user fantatchi)" gh pr create --base main --head digest/$D \
  --title "AI アップデート日報 $D" --body "<記事のプレビュー URL、今日の 3 行、取得できなかった情報源>"
git switch main
```

記事のプレビュー URL は `https://digest-$D.fantatchi-xyz.pages.dev/posts/$D-ai-digest/`（Cloudflare Pages のブランチ別 URL。記事はトップ一覧に出ないので、PR 本文と最終 JSON の summary には必ずこの直リンクを書く）。

**auto モード**: main で記事を commit して push する。この操作はユーザーが 2026-12-02 にこのタスクに限って承認済み（外部公開の確認は不要）。

**どちらのモードでも**、記録は main に commit して push する（approval で PR がマージされていなくても、翌朝に同じ項目を拾い直さないため）:

```bash
python3 scripts/ai_digest/collect.py --update-seen $W/collected.json --web claude=<最新日付> --web chatgpt=<最新日付> ...
git add data/ai-digest/seen.json && git commit -m "AI ダイジェストの取得記録を $D 分に更新" && git push
```

`--web` は web 源（claude / chatgpt / gemini / anthropic-news）のうち、手順 2 で項目を拾えた源だけ付ける。載せなかった項目も「拾えた」に含める（翌日に同じ記事を読み直さないため）。RSS 源の記録は `--update-seen` が自動で更新する。

## 終わり方

最後の出力は次の JSON 1 行にする（Muse が読む）:

```
{"status": "done|blocked|failed", "summary": "<PR の URL と記事のプレビュー URL、または公開した記事の URL。更新なし・作成済みならその旨。取得できなかった源>", "verification": "実行で確認済み", "next": "<approval なら「PR を確認してマージ」>"}
```

このタスクでは context-load / context-save / session-save は呼ばない（毎日の日報で作業ログと context.md を埋めないため）。状態は `data/ai-digest/` にだけ置く。
