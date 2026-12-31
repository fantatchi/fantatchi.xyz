---
title: "AI アップデート日報 2027-01-01 - Antigravity CLI の承認画面で、見えない文字に気づけるように"
date: 2027-01-01T05:48:05+09:00
draft: false
tags: ["ai-digest", "antigravity"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "明るい作業部屋の机で、大きな虫眼鏡を使って木箱を調べ、隠れていた小さな色つきの石を見つけている人のイラスト"
---

## 今日の 3 行

- 開発者向けの Antigravity CLI で、AI の操作を承認する画面に、目に見えない文字や制御文字が記号として表示されるようになりました。
- 同じ Antigravity CLI で、古い会話をまとめて削除するときに、直近 10 分以内に更新された会話が標準で対象から外れるようになりました。
- Claude・ChatGPT・Gemini のアプリには、前回の日報より後の新しい更新はありませんでした。

今日の内容は、すべて開発者向けの Antigravity CLI 1.6.7（12 月 31 日付）の更新です。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | Antigravity CLI 1.6.7 | 承認画面で見えない文字を記号として表示 | AI の操作を確認して承認する開発者 | ★★ |
| 2 | Antigravity CLI 1.6.7 | 会話の一括削除で、直近の会話を標準で除外 | 会話の履歴を整理する開発者 | ★★ |
| 3 | Antigravity CLI 1.6.7 | 上限に達しても、モデルを自動で切り替えない指示に | スウォームを使う開発者 | ★★ |
| 4 | Antigravity CLI 1.6.7 | Vim の入力モードで Enter が改行になる場面を追加 | Vim 風の操作を使う開発者 | ★ |

## Antigravity CLI: 承認画面で、見えない文字に気づけるように

### 何が変わったか

> Changed tool-approval prompts (including subagent approvals and Agent View dock commands) to render tabs, bare carriage returns, control and escape bytes, invisible Unicode format characters, replacement characters, and invalid UTF-8 as visible escapes (such as `\t` and `\x1b`).

（ツールの承認画面（サブエージェントの承認と、Agent View のドックのコマンドを含む）で、タブ、単独の復帰文字、制御文字とエスケープ文字、目に見えない Unicode の書式文字、置換文字、不正な UTF-8 を、`\t` や `\x1b` のような目に見える表記で表示するように変更しました）

Antigravity CLI は、コマンドの実行などの前に「実行してよいか」を利用者に確認することがあります。その確認の画面で、これまで見た目では分からなかった文字が、記号として表示されるようになりました。

こうした文字が含まれるときに `Ctrl+G` を押すと、全体を確認するための閲覧専用の画面が開きます。以前は編集できる画面でした。

**身近な例**: AI が実行しようとしているコマンドに、画面では見えない文字が混ざっていないかを、承認する前に確かめる場面です。

**使える人・始め方**: Antigravity CLI 1.6.7 での変更です。対象プランや地域は、この項目には記載がありません。

出典: https://antigravity.google/releases?tab=cli&version=1.6.7

## Antigravity CLI: 会話の一括削除で、直近の会話を残すように

### 何が変わったか

> Changed filter-based `agy conversations clean` runs to skip conversations modified in the last 10 minutes by default, including linked parents or hidden workers (previously there was no minimum idle window; pass a shorter positive `--older-than` such as `1m` or explicit IDs to override).

（条件を指定して `agy conversations clean` を実行したとき、直近 10 分以内に更新された会話を、つながりのある親の会話や非表示のワーカーも含めて、標準で対象から外すように変更しました。以前は、更新からの最短の経過時間は決められていませんでした。変えたいときは、`--older-than` に `1m` のような短い正の値を渡すか、ID を直接指定します）

`agy conversations clean` は、保存された会話を削除するコマンドです。条件に合う会話をまとめて消すとき、更新されたばかりの会話は残るようになりました。条件の指定か ID の指定かにかかわらず、作業中と記録されている会話も対象から外れます。

あわせて、削除する会話を絞り込む条件が 2 つ増えました。`--hidden` は会話の一覧に出ない会話を、`--agent` は指定した名前のエージェントの会話を対象にします。どちらも、その会話のサブエージェントごと削除します。ピン留めやスターを付けた会話などは対象から外れます。

**身近な例**: たまった会話をまとめて整理するときに、さっきまで使っていた会話を残しておきたい場面です。

**使える人・始め方**: Antigravity CLI 1.6.7 で `agy conversations clean` に条件を付けて実行します。対象プランや地域は、この項目には記載がありません。

出典: https://antigravity.google/releases?tab=cli&version=1.6.7

## 開発者向けのまとめ

- **Antigravity CLI 1.6.7（スウォーム）**: モデルの利用枠や処理能力が足りなくなっても、メンバーの AI が自分の判断でモデルを切り替えないよう、指示の内容が変わりました。利用者が頼んだときか、使用中のスキルに明記されているときだけ切り替え、それ以外は報告して待ちます。指示文による変更で、強制的に止める仕組みではありません（[changelog](https://antigravity.google/releases?tab=cli&version=1.6.7)）
- **Antigravity CLI 1.6.7（Vim の操作）**: Vim の入力モード（`Insert First` がオフの場合）で、`/plan` や `/goal` など文章を続けて書くスラッシュコマンドと、複数行のスラッシュコマンドの入力中は、`Enter` が送信ではなく改行になりました。1 行で済むコマンドは、これまでどおり送信されます（[changelog](https://antigravity.google/releases?tab=cli&version=1.6.7)）

## 今日は更新がなかったもの

- Claude（最新のリリースノートは 2026-12-22）
- ChatGPT（最新のリリースノートは 2026-12-23）
- Gemini（最新のリリースノートは 2026-12-15）
- Claude Code（最新版は 2.1.358）
- Codex（最新版は 0.180.0）

## 用語メモ

- **Antigravity CLI**: ターミナル（文字で操作する画面）で使う、Google の開発者向け AI エージェント（指示を受けて自分で作業を進める AI）
- **制御文字**: 改行やタブのように、文字として表示されず、画面の動きなどを指示するための文字
- **サブエージェント**: 親の AI から仕事の一部を任されて動く、別の AI
- **Agent View**: 複数の会話を一覧で見渡せる、Antigravity CLI の画面
- **スウォーム**: 複数の AI が分担して 1 つの仕事を進める機能
- **スキル**: 特定の作業の手順をまとめて、AI に読ませるファイル
- **スラッシュコマンド**: `/` で始まる、機能を呼び出すための入力
- **Vim**: キーボードだけで操作する文字編集ソフト。入力モードと操作モードを切り替えて使う
