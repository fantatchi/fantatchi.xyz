---
title: "AI アップデート日報 2026-12-31 - Antigravity CLI で、並行する作業をひと目で見渡せるように"
date: 2026-12-31T05:47:06+09:00
draft: false
tags: ["ai-digest", "antigravity"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "工房の机に座った職人が、壁に並ぶ小窓越しに、別々の部屋で働く助手たちを見渡しているイラスト"
---

## 今日の 3 行

- 開発者向けの Antigravity CLI に、複数の会話を一覧で見渡せる画面「Agent View」が加わりました。返事を待っている会話もまとめて確認できます。
- 同じ Antigravity CLI で、AI がファイルを読む機能が Office 文書や表計算ファイルにも対応しました。
- Claude・ChatGPT・Gemini のアプリには、前回の日報より後の新しい更新はありませんでした。

今日の内容は、すべて開発者向けの Antigravity CLI の更新です。前回までに扱った 1.5.30 より後の、1.5.31（12 月 15 日付）から 1.6.6（12 月 30 日付）までの 9 版をまとめています。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | Antigravity CLI 1.6.0 | 複数の会話を一覧できる画面を追加 | 会話を並行して進める開発者 | ★★★ |
| 2 | Antigravity CLI 1.6.1 | Office 文書や表計算ファイルの読み取りに対応 | 資料を AI に読ませる開発者 | ★★ |
| 3 | Antigravity CLI 1.6.0 | 画面を離れても作業を続けられる | 長い作業を任せる開発者 | ★★ |
| 4 | Antigravity CLI 1.6.2 | 「確認する」設定が「許可」より必ず優先 | 許可ルールを設定している開発者 | ★★ |
| 5 | Antigravity CLI 1.6.6 | 未ログインの自動実行はすぐエラーで停止 | スクリプトから呼び出す開発者 | ★★ |

## Antigravity CLI: 複数の会話をひと目で見渡せる「Agent View」

### 何が変わったか

> Antigravity CLI 1.6.0 introduces Agent View, a shared local CLI server for detachable background sessions, local Web UI hosting via --hub, and user-defined custom themes, alongside broad security, performance, voice dictation, cloud conversation, and swarm reliability improvements and fixes.

（Antigravity CLI 1.6.0 では、Agent View、切り離して裏で動かせるセッションのための共有ローカルサーバー、`--hub` による手元での Web 画面の提供、自分で作れる配色テーマを導入しました。あわせて、セキュリティ、性能、音声入力、クラウドの会話、スウォームの信頼性を幅広く改善・修正しています）

Agent View は、AI との会話の一覧と、いま開いている会話を並べて見られる全画面の表示です。会話は「Needs you（あなたの対応待ち）」「Working（作業中）」「Unread（未読）」などに分かれます。AI からの確認への承認や、会話の検索・名前の変更・停止も、この画面からできます。

**身近な例**: 1 つの会話で不具合の調査を、別の会話でテストの追加を頼んでいるときに、どちらが返事を待っているかを一覧で確かめる場面です。

**使える人・始め方**: `agy agentview` で起動するか、対話中に `Alt+[` を押します。`--needs-you` というオプションも用意されています。起動時に自動で開く設定（`Agent View on Start`）は、自分で有効にする方式です。対象プランや地域は、この項目には記載がありません。

出典: https://antigravity.google/releases?tab=cli&version=1.6.0

## Antigravity CLI: Office 文書や表計算ファイルも読めるように

### 何が変わったか

> Improved `read_file` with multimodal file reading options enabled by default on Linux, macOS, and Windows, supporting Office and OpenDocument documents and spreadsheets alongside images, PDFs, audio, and video (subject to the active model's supported formats) with per-type options for page ranges, sheets and cell ranges, time ranges, frame rates, content layers, and image resolution (`DocumentOptions`, `SpreadsheetOptions`, `VideoOptions`, `AudioOptions`, and `ImageOptions`).

（`read_file` を改善し、さまざまな形式のファイルを読むためのオプションを、Linux・macOS・Windows で標準で有効にしました。画像・PDF・音声・動画に加えて、Office と OpenDocument の文書・表計算ファイルに対応します（使用中のモデルが対応する形式に限ります）。ページの範囲、シートとセルの範囲、時間の範囲、フレームレート、内容の層、画像の解像度を、種類ごとに指定できます）

`read_file` は、AI がファイルの中身を読むときに使う機能です。ファイル全体ではなく、「この範囲だけ」と絞って読むこともできます。

ただし、範囲を絞って読めるかどうかは、モデルの使い方によって変わります。Claude のモデルや Gemini Enterprise、Vertex AI の従量課金などでは、対応していない範囲の指定は外され、ファイル全体が渡されます。

**身近な例**: 表計算ファイルの仕様一覧から、必要なシートだけを AI に読ませて、プログラムに反映してもらう場面です。

**使える人・始め方**: Linux・macOS・Windows で標準で有効です。読める形式は、使っているモデルによって異なります。

出典: https://antigravity.google/releases?tab=cli&version=1.6.1

## 開発者向けのまとめ

- **Antigravity CLI 1.6.0**: `/detach` で対話の画面から離れても、進行中の作業を裏で続けられるようになりました。共有サーバーを使う機能で、`Shared Server` の設定は標準ではオフです（[changelog](https://antigravity.google/releases?tab=cli&version=1.6.0)）
- **Antigravity CLI 1.6.2**: 同じ対象に `allow`（許可）と `ask`（確認）のルールがある場合、その会話で承認したときを除き、常に `ask` が優先されるようになりました。`/plugin` では、プラグインを入れる前に、フックと実行されるコマンドを確認する手順も加わりました（[changelog](https://antigravity.google/releases?tab=cli&version=1.6.2)）
- **Antigravity CLI 1.6.6**: ログインしていない状態で `-p` などの自動実行をすると、認証コードの入力を求めず、すぐにエラーで止まるようになりました。先に `agy login` か `agy` を実行します（[changelog](https://antigravity.google/releases?tab=cli&version=1.6.6)）

## 今日は更新がなかったもの

- Claude（最新のリリースノートは 2026-12-22）
- ChatGPT（最新のリリースノートは 2026-12-23）
- Gemini（最新のリリースノートは 2026-12-15）
- Claude Code（最新版は 2.1.358）
- Codex（最新版は 0.180.0）

## 用語メモ

- **Antigravity CLI**: ターミナル（文字で操作する画面）で使う、Google の開発者向け AI エージェント（指示を受けて自分で作業を進める AI）
- **セッション**: AI とのひと続きのやり取り
- **スウォーム**: 複数の AI が分担して 1 つの仕事を進める機能
- **OpenDocument**: LibreOffice などで使われる、文書や表計算の共通のファイル形式
- **プラグイン**: 後から機能を足すための追加部品
- **フック**: 決まったタイミングで自動的に実行されるコマンド
- **`-p`**: 対話の画面を開かずに、1 回だけ指示を渡して実行するオプション
