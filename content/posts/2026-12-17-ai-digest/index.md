---
title: "AI アップデート日報 2026-12-17 - スマホの Gemini Live が、作業をこなしながらより自然に話せるように"
date: 2026-12-17T06:00:00+09:00
draft: false
tags: ["ai-digest", "gemini", "claude", "claude-code", "codex"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "台所で料理をしながら、スマートフォンに話しかけている人のイラスト"
---

## 今日の 3 行

- スマートフォンの Gemini アプリの Gemini Live（声で会話する機能）が新しいモデル「Gemini Live 1」で動くようになり、作業を進めながらより滑らかに会話できるようになりました。
- 研究向けの Claude Science が単独のアプリから Claude のウェブ版・デスクトップ版へ移り、Pro・Max・Ultra では claude.ai/science からオンにできます。
- Claude for PowerPoint が複数のスライドを同時に作るようになり、資料一式がより早く仕上がります。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | Gemini | スマホの Gemini Live が新モデルで、より滑らかな会話に | スマホの Gemini アプリの利用者（対象プランは公式ページに記載なし） | ★★ |
| 2 | Claude | Claude Science がウェブ版・デスクトップ版の Claude に | Pro・Max・Ultra（Team・Enterprise は組織の設定から） | ★★ |
| 3 | Claude | PowerPoint でスライドを並行して作る | Claude for PowerPoint の利用者 | ★★ |
| 4 | Claude | Word で、相手の修正への編集を 1 か所に一覧 | Claude for Word の利用者 | ★★ |
| 5 | Claude | 社内ネットワークの MCP サーバーにつなぐ MCP トンネルが正式提供 | Enterprise | ★★ |
| 6 | Claude | 対応するプラグインに Claude のアカウントでサインイン（ベータ） | 対応プラグインの利用者 | ★ |
| 7 | Claude | セキュリティセンターが Microsoft 365 向けの Claude に対応 | Enterprise の管理者 | ★ |
| 8 | Codex | 新しいチャットの既定のモデルが GPT-6.3 Astra に | 開発者 | ★★ |
| 9 | Claude Code | Claude API のドキュメントを調べる組み込みプラグイン | 開発者（Pro・Max・Ultra） | ★★ |
| 10 | Gemini API | 声の会話向けモデル Gemini Live 1・Gemini Live Duplex 1 | 開発者 | ★★ |

## Gemini: スマホの Gemini Live が、作業をこなしながらより自然に話せるように

### 何が変わったか

> Gemini Live 1 is available today across Gemini Live on mobile in the Gemini app.

（Gemini Live 1 は、本日からスマートフォンの Gemini アプリの Gemini Live 全体で使えます。）

> helping to enable Gemini Live to have more fluid conversations while handling tasks asynchronously

（Gemini Live が、作業を並行して処理しながら、より滑らかに会話できるようにします。）

Gemini Live は、Gemini アプリで AI と声で会話する機能です。
Google は、声の会話向けの新しいモデル「Gemini Live 1」を発表し、このモデルでスマートフォン版の Gemini Live が大きく更新されたと説明しています。
頼んだ作業を裏で進めながら、会話は止めずに続けられるようになる、というのが今回の変化です。
応答の速さや対応言語がアプリでどう変わるかは、公式ページに記載がありません。

**身近な例**: 料理中に手を止めずに Gemini Live に話しかけ、調べものを頼みながら、そのまま次の質問を続ける、という場面です。

**使える人・始め方**: スマートフォンの Gemini アプリで順次提供中です（"rolling out now"）。対象のプランや地域は公式ページに記載がありません。ページの注記には「互換性と提供状況は異なり、一部の機能には設定やサブスクリプションが必要」と書かれています。

出典: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/

## Claude: 研究向けの Claude Science が、ふだんの Claude から使えるように

### 何が変わったか

> Claude Science is moving from a standalone app into Claude on web and desktop, and its core features come with it.

（Claude Science は単独のアプリから、ウェブ版とデスクトップ版の Claude に移り、主な機能もそのまま移ります。）

> Claude Science is in beta and included in paid plans, with no change to pricing.

（Claude Science はベータで、有料プランに含まれます。料金は変わりません。）

Claude Science は、科学研究向けの Claude の機能です。記事では、科学データベースの検索や、自分の計算クラスタ（計算用のコンピュータ群）での長時間の分析や GPU の処理、生のデータから再現できる図を作ることが例に挙がっています。
これまで別のアプリでしたが、ふだん使うウェブ版・デスクトップ版の Claude の中で使えるようになりました。
Team と Enterprise では、作業を共有して同僚が続きから引き継げるようになったと書かれています。

**身近な例**: 実験データを Claude に渡し、論文に載せる図を、あとで同じ手順で作り直せる形で作ってもらう、という使い方です。

**使える人・始め方**: 有料プランに含まれるベータです。Pro・Max・Ultra は claude.ai/science でオンにします。Team・Enterprise は組織のオーナーが組織の設定でオンにし、研究室のコンピュータにつなぐには管理者の許可が要る場合があります。単独のアプリは Pro・Max・Ultra・Team で 2026 年 12 月 16 日まで、Enterprise で 2027 年 1 月 8 日まで使えます。アプリでの作業は Claude のアカウントではなくアプリを入れたコンピュータに保存されているため、そのコンピュータで claude.ai/move-claude-science から移すよう案内されています。地域は公式ページに記載がありません。

出典: https://claude.com/resources/articles/claude-science-easier-to-use-and-share

## Claude: PowerPoint で、複数のスライドを同時に作るように

### 何が変わったか

> Claude for PowerPoint now builds several slides at once, so you can get a full deck back sooner.

（Claude for PowerPoint は複数のスライドを同時に作るようになり、資料一式がより早く返ってきます。）

Claude for PowerPoint は、PowerPoint の中で Claude にスライドを作ってもらう機能です。
複数のスライドを同時に作るため、何枚もある資料を頼んだときの待ち時間が短くなります。

**身近な例**: 会議の 10 枚ほどの資料を頼んだとき、1 枚ずつ待たずにまとめて仕上がる、という場面です。

**使える人・始め方**: 対象プランや地域は公式ページに記載がありません。

出典: https://claude.com/changelog/claude-for-powerpoint-parallel-slides

## そのほかの一般向けの更新

- **Claude for Word**: 相手方が入れた修正に対する Claude の編集を、変更履歴として 1 か所に一覧するようになりました（[changelog](https://claude.com/changelog/claude-for-word-redlining)）
- **Claude**: 社内ネットワークの中にある MCP サーバーに Claude をつなぐ「MCP トンネル」が、Claude Enterprise で正式提供になりました（[changelog](https://claude.com/changelog/mcp-tunnels-is-generally-available)）
- **Claude**: 対応するプラグインに、Claude のアカウントで登録・サインインできるようになりました。ベータです（[changelog](https://claude.com/changelog/sign-in-with-claude-is-now-available)）
- **Claude**: Claude Enterprise の管理者が、Excel・Word・PowerPoint・Outlook の Claude のセキュリティ設定をセキュリティセンターで確認できるようになりました（[changelog](https://claude.com/changelog/security-center-covers-microsoft-365)）
- **Claude Desktop**: サードパーティ（3P）の環境で使う Claude Desktop で、管理された MCP サーバーのうち HTTP のサーバーへファイルを送れるようになりました（[changelog](https://claude.com/changelog/desktop-3p-mcp-file-transfers)）

## 開発者向けのまとめ

- **Codex 0.178.0**: モデルを設定していない対象の個人・法人アカウントでは、新しいチャットの既定のモデルが GPT-6.3 Astra になりました。`/goal` だけを実行してから作業を送る使い方と、`/persistent` で Persistent モードを切り替える操作も加わりました（[リリース](https://github.com/openai/codex/releases/tag/rust-v0.178.0)）
- **Codex 0.178.0**: `/status` で、対応するプロバイダーやゲートウェイの月の利用額が表示され、上限の 70% と 85% で警告されるようになりました（[リリース](https://github.com/openai/codex/releases/tag/rust-v0.178.0)）
- **Claude Code 2.1.349**: Claude API のドキュメントを開発中に検索する組み込みプラグイン「Claude Platform」が、Pro・Max・Ultra の対話型のターミナルセッションで加わりました。`/plugin` でオフにできます（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.349**: Claude が実行する `git status`・`diff`・`log` を、事前に確認するようになりました（自動モードでは、信頼したフォルダがリポジトリの中のフォルダの場合だけ確認）。また、1 つのセッションで同時に動かせるサブエージェントの既定の上限が 20 から 64 に増えました（メモリ 4 GB 以下では 32）（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.349**: サンドボックスで、許可していないサイトへの通信はすぐに失敗し、ターンの後に許可するかを尋ねるカードが出るようになりました。`Ctrl+X O` でこのセッションだけ、`Ctrl+X Y` で常に許可でき、Claude が再試行します（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude API**: Rust 用の SDK がパブリックベータで公開されました。また、Claude Platform の OpenTelemetry（処理の流れを記録・追跡する仕組み）が正式提供になりました（[Rust SDK](https://claude.com/changelog/rust-sdk-for-claude-api)、[OpenTelemetry](https://claude.com/changelog/opentelemetry-for-claude-platform-is-generally-available)）
- **Gemini API**: 声の会話向けモデル Gemini Live 1 と、見る・聞く・話すを同時に行う Gemini Live Duplex 1 を、Google AI Studio で試し、Live Interactions API で組み込めるようになりました。暗黙のコンテキストキャッシュに両モデルが対応し、キャッシュされた入力トークンは 95% 割引です（[Google のブログ](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)）

## 今日は更新がなかったもの

- ChatGPT（最新のリリースノートは 2026-12-15）
- Gemini アプリ（最新のリリースノートは 2026-12-15）
- Antigravity CLI（最新は 1.5.30）

## 用語メモ

- **Gemini Live**: Gemini アプリで、AI と声で会話する機能。
- **ベータ**: 正式提供の前に、試験的に使えるようにした段階。
- **計算クラスタ**: 大きな計算のために束ねて使う、複数のコンピュータ。
- **MCP**: AI のアプリを外部のツールやデータにつなぐための共通の仕組み。
- **サブエージェント**: Claude Code の中で、作業の一部を任されて別に動く Claude。
- **サンドボックス**: プログラムが触れるファイルや通信先を制限した、隔離された実行環境。
- **SDK**: あるサービスをプログラムから使うための部品をまとめたもの。
- **OpenTelemetry**: プログラムの処理の流れを記録・追跡するための標準的な仕組み。
- **コンテキストキャッシュ**: 前に送った入力を覚えておき、くり返し送るときの処理と料金を減らす仕組み。
