---
title: "AI アップデート日報 2026-12-12 - ChatGPT に新モデル GPT-6.3 Astra、動画や音声の中身についても質問できるように"
date: 2026-12-12T06:00:00+09:00
draft: false
tags: ["ai-digest", "chatgpt", "claude", "claude-code", "codex"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "リビングのソファで、ノートパソコンに映した発表会の動画を見ながらメモを取っている人のイラスト"
---

## 今日の 3 行

- ChatGPT に新しいモデル GPT-6.3 Astra が順次提供され、アップロードした動画や音声の中身について質問できるようになりました（Plus・Pro・Business・Enterprise など有料プラン）。
- ChatGPT の旧来の音声モード（Advanced Voice と Standard Voice）が廃止され、音声会話は GPT-Live というモデルが標準になりました。
- Claude Cowork の Dispatch が提供終了になりました。Dispatch のメモリや会話は自動では移らないため、残したい人は Claude Desktop アプリから保存が必要です。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | ChatGPT | 新モデル GPT-6.3 Astra、動画・音声の理解 | Plus・Pro・Business・Enterprise・Edu | ★★★ |
| 2 | ChatGPT | 旧音声モードを廃止し GPT-Live が標準に | ChatGPT の音声会話を使う人（対象プランは記載なし） | ★★ |
| 3 | Claude | Cowork の Dispatch が提供終了 | Dispatch を使っていた人（Individual・Team・Enterprise） | ★★ |
| 4 | ChatGPT | ChatGPT Images で作ったデザインのグッズを注文 | 米国の利用者 | ★★ |
| 5 | OpenAI API | GPT-6.3 Astra を API で提供、料金は据え置き | 開発者 | ★★★ |
| 6 | Claude Code | 止めたワークフローの再開、`/changelog` など | 開発者 | ★★ |
| 7 | Codex | 会話の切り替えで表示を保持、Cloud でプラグイン検索 | 開発者 | ★★ |

## ChatGPT: 新モデル GPT-6.3 Astra と、動画・音声の中身への質問

### 何が変わったか

> We’re rolling out GPT-6.3 Astra with improvements to coding, visual design, and analysis.

（コーディング、ビジュアルデザイン、分析が改善された GPT-6.3 Astra の提供を開始しています。）

> With GPT-6.3 Astra, you can ask about what you see and hear in an uploaded video.

（GPT-6.3 Astra では、アップロードした動画に映っているものや聞こえるものについて質問できます。）

GPT-6.3 Astra は、OpenAI が「いちばん難しい仕事のための新しい主力モデル」と紹介している新しいモデルです。
あわせて、アップロードした動画や音声ファイルを ChatGPT に渡し、その中身について質問できる機能（動画の理解・音声の理解）も始まりました。
OpenAI の発表記事は、Astra が動きと音を直接とらえられるのは今回が初めてだと書いています。

**身近な例**: 子どもの発表会の動画をアップロードし、「何分ごろにどの曲を演奏しているか」を聞いて、見返したい場面をすぐに探す。

**使える人・始め方**:

> Access rolls out in stages to eligible Plus, Pro, Business, Enterprise, and Edu accounts.

（対象となる Plus・Pro・Business・Enterprise・Edu のアカウントに、段階的に提供されます。）

> Video Understanding is available in ChatGPT Work and Codex to eligible users on Plus, Pro, Business, and Enterprise plans.

（動画の理解は、Plus・Pro・Business・Enterprise プランの対象ユーザーが ChatGPT Work と Codex で使えます。）

音声の理解は、同じく ChatGPT Work と Codex の Plus・Pro・Business・Enterprise プランに順次提供中です。
無料プランでの提供と、提供地域は公式ページに記載がありません。

出典: https://help.openai.com/en/articles/6825453-chatgpt-release-notes 、https://openai.com/index/introducing-gpt-6-3-astra

## ChatGPT: 旧来の音声モードが廃止され、GPT-Live が標準に

### 何が変わったか

> As previously announced, we’ve retired Advanced and Standard Voice. ChatGPT Voice now uses GPT-Live by default.

（以前お知らせしたとおり、Advanced Voice と Standard Voice を廃止しました。ChatGPT Voice は GPT-Live を標準で使うようになりました。）

ChatGPT と声で会話する機能（ChatGPT Voice）には、これまで Advanced Voice と Standard Voice という 2 つの方式がありました。
今回この 2 つが廃止され、音声会話には GPT-Live というモデルが標準で使われます。

**身近な例**: 料理中に手が離せないとき、スマートフォンの ChatGPT に声でレシピの次の手順を聞く。この会話が GPT-Live で動くようになります。

**使える人・始め方**:

> Eligible subscribers can still share live video or their screen in the ChatGPT app for iOS and Android.

（対象の有料会員は、iOS・Android の ChatGPT アプリで、これまでどおりライブ映像や画面を共有できます。）

GPT-Live の対象プランや地域は、このリリースノートには記載がありません。

出典: https://help.openai.com/en/articles/20001638-retiring-advanced-and-standard-voice-in-chatgpt

## Claude: Cowork の Dispatch が提供終了、データの保存は期限つき

### 何が変わったか

> You can no longer send Dispatch messages, and scheduled tasks created in Dispatch no longer run on your computer.

（Dispatch のメッセージは送れなくなり、Dispatch で作った予約タスクもコンピューター上で実行されなくなりました。）

> Claude Cowork can now run in the cloud, so you can start and check on tasks from web, desktop, or mobile without Dispatch.

（Claude Cowork はクラウドで動かせるようになったので、Dispatch を使わずに、ウェブ・デスクトップ・モバイルからタスクを始めたり様子を確かめたりできます。）

Dispatch は Claude Cowork の機能で、今回すべての利用者向けに提供が終わりました。
公式ページは、スマートフォンから作業を続けたい場合は、クラウド版の Cowork か、対象プランの Projects（ベータ）を使うよう案内しています。
注意したいのは、Dispatch のメモリや会話が自動では引き継がれない点です。

**身近な例**: 外出先からスマートフォンで Dispatch に頼んでいた定期的な作業を、クラウド版の Cowork に頼み直す。

**使える人・始め方**:

> Your Dispatch memory and chats don't move on their own.

（Dispatch のメモリと会話は、自動では移りません。）

公式ページによると、組織が許可していればどのプランでも Dispatch のメモリ・会話・タスク一覧をダウンロードでき、Pro・Max・Ultra プランでは非公開のプロジェクトにコピーすることもできます。
保存は、Dispatch で使っていたコンピューターの Claude Desktop アプリで、Settings > Desktop app から行います。
保存の手段は、提供終了の通知が出てから少なくとも 30 日間は残るとされています。正確な期限の日付は公式ページに記載がありません。

出典: https://claude.com/changelog/dispatch-is-now-retired

## 4 件目以降のまとめ

- **ChatGPT**: ChatGPT Images（ChatGPT の画像生成）で作ったデザインを使って、オリジナルのグッズを注文できるようになりました。注文は米国でのみ順次提供です（[リリースノート](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)）

## 開発者向けのまとめ

- **OpenAI API**: GPT-6.3 Astra が API で `gpt-6.3-astra` として提供され、100 万トークンあたりの料金は GPT-6.2 Astra と同じ（入力 8 ドル、キャッシュされた入力 0.40 ドル、出力 40 ドル）です。音声・動画の理解は Responses API と Agents API でも使え、Codex と Responses API には persistent mode が導入されました（[記事](https://openai.com/index/introducing-gpt-6-3-astra)）
- **Claude Code 2.1.345**: 失敗した、または止めたワークフローを `/workflows` で `p` を押して再開できるようになりました。終わっていたエージェントは再実行されません（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.345**: `/release-notes` が `/changelog` に変わり、前回の更新以降の変更を表示して検索もできます。旧名も使えます（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.346**: `claude mcp get` が `Authorization` トークンなどの秘密のヘッダー・環境変数の値を隠すようになりました。値を読んでいたスクリプトには `[REDACTED]` が返ります（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Codex 0.177.0**: 会話・サイドチャット・Command Center のタスクを切り替えても、実行中の出力とエディターの状態が保たれるようになりました。Cloud ではインストール済みの ChatGPT プラグインを `/plugins` で検索し、入力補完で呼び出せます（[リリース](https://github.com/openai/codex/releases/tag/rust-v0.177.0)）

## 今日は更新がなかったもの

- Gemini アプリ（最新のリリースノートは 2026-11-17）
- Antigravity CLI（最新は 1.5.16）

## 取得できなかった情報源

- Codex の changelog（アプリ版・iOS 版。2026-12-04〜12-10 の 4 件）: ページが長く、該当する項目を原文のまま読み取れなかったため、今日は載せていません。

## 用語メモ

- **モデル**: AI の中身にあたる部分。新しいモデルになると、できることや答えの質が変わる。
- **動画の理解・音声の理解**: アップロードした動画や音声の内容を AI が読み取り、質問に答えられる機能。
- **ChatGPT Voice**: ChatGPT と声で会話する機能。
- **Dispatch**: Claude Cowork にあった機能。今回提供が終わった。
- **API**: プログラムから AI の機能を呼び出すための窓口。
- **トークン**: AI が文章を処理するときの単位。API の料金はこの量で決まる。
- **ワークフロー（Claude Code）**: Claude Code で、複数のエージェントが関わる一連の作業のまとまり。
