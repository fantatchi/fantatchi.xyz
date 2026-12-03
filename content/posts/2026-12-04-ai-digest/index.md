---
title: "AI アップデート日報 2026-12-04 - Gemini アプリの音声会話が新しいモデルに"
date: 2026-12-04T06:00:00+09:00
draft: false
tags: ["ai-digest", "gemini", "chatgpt", "claude", "claude-code"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "台所で料理をしながら、立てかけたスマートフォンに話しかけている人のイラスト"
---

## 今日の 3 行

- Gemini アプリの音声会話（Gemini Live）が、より速く自然にやりとりできる新しいモデル「Gemini 4 Live」になりました。
- ChatGPT の「dot」（会話の合間も作業を続ける手助け役）が、対象地域の Plus でも使えるようになりました（18 歳以上）。
- ChatGPT で、Web サイトへのサインインに 1Password を使えるようになりました（Plus・Pro・Business）。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | Gemini | 音声会話が新モデル Gemini 4 Live に | Gemini アプリの利用者（プランの記載なし） | ★★★ |
| 2 | ChatGPT | dot が Plus でも使える | 対象地域の Plus（18 歳以上）、欧州・英国・スイスの Pro | ★★★ |
| 3 | ChatGPT | サインインに 1Password を使える | Plus・Pro・Business | ★★ |
| 4 | ChatGPT | スマートフォン版の画面を刷新 | Plus・Pro・Business（順次提供） | ★ |
| 5 | ChatGPT | Salesforce の作業を ChatGPT で（ベータ） | プランと組織の設定による | ★ |
| 6 | Claude | 組織のモバイルアプリ利用を制限できる | Team・Enterprise のオーナー | ★ |
| 7 | Claude | 機密ラベル付きのファイルやメールを読まない設定が正式提供に | Microsoft 365 とつなぐ組織 | ★ |
| 8 | Claude | Claude Science を Claude の中で使える（ベータ） | 対象プランの記載なし | ★ |
| 9 | Gemini API | 会話の途中でシステム指示を変えられる（プレビュー） | 開発者 | - |
| 10 | Claude Code | `claude mcp add --web` で MCP サーバーをコネクタとして追加 | 開発者 | - |

## Gemini: 音声会話が新しいモデル「Gemini 4 Live」に

### 何が変わったか

> Gemini 4 Live is already available in Antigravity and the Gemini app, and is rolling out in Search.

（Gemini 4 Live は Antigravity と Gemini アプリですでに利用でき、Google 検索にも順次展開中です。）

Google は、声でやりとりするための新しいモデル「Gemini 4 Live」を発表しました。
Gemini アプリで話しかけて会話する機能（Gemini Live）がこのモデルで動きます。
発表では、これまでより速く自然なリアルタイムのやりとりができ、2,000 種類以上の声を使えるとしています。

> these new models deliver even faster and more natural real-time interactions.

（これらの新しいモデルは、さらに速く自然なリアルタイムのやりとりを実現します。）

あわせて発表された「Gemini 4 Live Translate」は、その場で翻訳するためのモデルで、Google 翻訳と Google Meet に順次提供されています（Google 翻訳アプリは Android・iOS で全世界）。こちらは Gemini アプリの機能としては書かれていません。

**身近な例**: 料理中で手が離せないときに、スマートフォンに話しかけて次の手順や代わりの材料を相談する。

**使える人・始め方**: 公式ページでは、一般の利用者向けの提供先として次のように書かれています。

> For everyone: In Gemini Live in the Gemini app, Search Live, and intelligent eyewear

（すべての人向け: Gemini アプリの Gemini Live、検索の Search Live、スマートグラスで。）

対象プランや地域は公式ページに記載がありません。Gemini アプリのリリースノートには、この件はまだ載っていません（最新は 2026-11-17）。

出典: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/

## ChatGPT: 会話の合間も作業を続ける「dot」が Plus でも使える

### 何が変わったか

> Dots are available to ChatGPT Plus users aged 18 and older in supported regions.

（dot は、対象地域の 18 歳以上の ChatGPT Plus 利用者が使えます。）

dot は、ChatGPT の中で先回りして手伝う役のことで、公式ページでは次のように説明されています。

> Your dot is a proactive assistant in ChatGPT that can keep working between conversations.

（dot は、会話と会話の合間も作業を続けられる、ChatGPT の中の先回り型のアシスタントです。）

Plus でも使えるようになり、Pro では欧州経済領域（EEA）・英国・スイスでも使えるようになりました。

**身近な例**: 旅行の下調べを頼んでおき、こちらが別のことをしている間に続きを進めてもらう。

**使える人・始め方**: 公式ページには次のように書かれています。

> ChatGPT Pro users aged 18 and older can now also use dots in the European Economic Area (EEA), the UK, and Switzerland.

（18 歳以上の ChatGPT Pro 利用者は、欧州経済領域（EEA）・英国・スイスでも dot を使えるようになりました。）

Plus の「対象地域」がどこかは、このリリースノートには書かれていません。日本が含まれるかは公式ページに記載がありません。

出典: https://help.openai.com/en/articles/6825453-chatgpt-release-notes （dot の案内: https://chatgpt.com/dots ）

## ChatGPT: Web サイトへのサインインに 1Password を使える

### 何が変わったか

> You can now use 1Password with ChatGPT Work on ChatGPT Plus, Pro, and Business.

（ChatGPT Plus・Pro・Business の ChatGPT Work で、1Password を使えるようになりました。）

1Password は、パスワードをまとめて保管するアプリです。
ChatGPT Work で Web サイトへのサインインを求められたとき、1Password を選んでサインインできます。
公式ページには、パスワードは AI モデルに見せない仕組みだと書かれています。

> Your password isn’t shown to the AI model.

（パスワードは AI モデルには表示されません。）

**身近な例**: ChatGPT に予約サイトでの手続きを頼んだとき、途中のログインを 1Password に任せる。

**使える人・始め方**: Plus・Pro・Business が対象です。dot を使っている場合は、dot がサインインを求めたときにも 1Password を使えると書かれています。サインインを求められたら 1Password を選びます。地域については公式ページに記載がありません。

出典: https://help.openai.com/en/articles/6825453-chatgpt-release-notes （詳細: https://help.openai.com/articles/20001280 ）

## その他の一般向けの更新

- **ChatGPT**: スマートフォン版の新しい画面が Plus・Pro・Business に順次提供されています。よく使う機能をタブバーに固定でき、「More」タブからほかの機能を探せます（[公式](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)）。
- **ChatGPT**: Salesforce のプラグインが更新され、営業やマーケティングの作業を ChatGPT の中で進められる範囲が広がりました（ベータ）。使える機能はプランと組織の設定によります（[公式](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)）。
- **Claude**（12 月 2 日公開）: Team・Enterprise プランのオーナーが、Claude のモバイルアプリから組織へのアクセスを制限・禁止できるようになりました（[公式](https://claude.com/changelog/control-claude-mobile-access)）。
- **Claude**（12 月 2 日公開）: Microsoft Purview の機密ラベル（社外秘などの印）が付いたファイルやメールを Claude が読まないようにする機能が正式提供になりました。Microsoft 365 コネクタと、Word・Excel・PowerPoint・Outlook 用の Claude が対象です（[公式](https://claude.com/changelog/sensitivity-label-blocking-generally-available)）。
- **Claude**（12 月 2 日公開）: Claude Science（ベータ）を、Web 版とデスクトップアプリの Claude の中から使えるように順次切り替えています。単独の Claude Science アプリからの利用は終了すると書かれています（[公式](https://claude.com/changelog/claude-science-moving-into-claude)）。

## 開発者向けのまとめ

- **Gemini API**: Interactions API で、会話の途中に `system_input` を送ってシステム指示やツール（関数ツールのみ）を変えられるようになりました。以前のやりとりのプロンプトキャッシュは保たれます。全 Gemini 4 モデルでパブリックプレビュー、追加料金はありません（[Google](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/)）
- **Gemini API**: Gemini 4 Live と Gemini 4 Live Translate が Google AI Studio と Gemini Live API で順次提供されています。開発者向けの Gemini 4 Live はプレビューです（[Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/)）
- **Claude Code 2.1.335**: `claude mcp add --web` で、リモートの MCP サーバーを端末から claude.ai のコネクタとして追加できるようになりました（有料プラン）（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.335**: ターンが中断されたときに発火する `Interrupt` フックが追加されました。人・別のセッション・システムのどれが止めたかが渡されます（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.335**: Linux のデスクトップ環境でも `/desktop` と `claude --desktop` が使えるようになりました（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.336**: 大きなリポジトリで、`src/**/*.ts` のようにフォルダを指定した Glob がそのフォルダだけを探すようになり、速くなりました（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）

## 今日は更新がなかったもの

- Gemini アプリ（最新のリリースノートは 2026-11-17）
- Codex（最新は 0.173.0）
- Antigravity CLI（最新は 1.5.16）

## 用語メモ

- **Gemini Live**: Gemini アプリで、声で話しかけてそのまま会話する機能。
- **dot**（ChatGPT）: 会話と会話の合間も作業を続けられる、ChatGPT の中の先回り型のアシスタント。
- **1Password**: パスワードなどのログイン情報をまとめて保管するアプリ。
- **機密ラベル**（Microsoft Purview）: 会社のファイルやメールに付ける「社外秘」などの区分の印。
- **MCP**: AI が外部のツールやデータにつながるための共通の決まり（Model Context Protocol）。
- **フック**: AI がツールを使う前後などに、決めておいた処理を自動で実行させる仕組み。
- **プロンプトキャッシュ**: 同じ前置きの文章を毎回読み直さずに済むよう、処理結果を一時的に取っておく仕組み。
- **プレビュー**: 正式提供の前に試せる段階。仕様が変わることがある。
