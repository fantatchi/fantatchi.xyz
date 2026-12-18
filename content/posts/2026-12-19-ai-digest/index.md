---
title: "AI アップデート日報 2026-12-19 - ChatGPT と話しながら、カメラで見せたものについて聞けるように"
date: 2026-12-19T05:47:04+09:00
draft: false
tags: ["ai-digest", "chatgpt", "gemini", "claude", "claude-code", "codex", "antigravity"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "レストランの席で、スマートフォンのカメラをメニューに向けながら話しかけている人のイラスト"
---

## 今日の 3 行

- ChatGPT の音声会話が新しい「Live 1.2」に切り替わり始めました。Plus・Pro では、iPhone・Android のアプリで、話しながらカメラや画面を見せられます。
- Google の新しいモデル「Gemini Helium」が、Gemini アプリのすべての利用者向けに順次提供されています（無料プランは自動のモデル選択で使われます）。
- Claude の音声入力が 23 から 60 の言語に、音声モードが 15 から 50 の言語に増えました（英語以外はベータ）。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | ChatGPT | 音声会話が Live 1.2 に。話しながらカメラ・画面を見せられる | 音声は Free・Go を含む利用者、カメラ・画面共有は Plus・Pro | ★★★ |
| 2 | Gemini | 新しいモデル Gemini Helium | Gemini アプリのすべての利用者 | ★★ |
| 3 | Claude | 音声入力 60 言語・音声モード 50 言語、ライブ翻訳（ベータ） | すべてのプラン（ライブ翻訳は Pro・Max・Ultra） | ★★ |
| 4 | ChatGPT | Apple Watch で dot のメッセージを見て返信 | Plus・Pro・Business（18 歳以上） | ★★ |
| 5 | ChatGPT | iPhone のリマインダー・連絡先・ホーム・アラームを操作 | iPhone の Plus・Pro | ★★ |
| 6 | Claude | ブラウザ操作中に 2 段階認証のコードを探して入力 | Team プラン | ★★ |
| 7 | Claude | ブラウザ操作中の PIN・API キーを専用の入力欄で渡す | 対象プランは公式ページに記載がありません | ★ |
| 8 | Claude | プロジェクトのタグが正式提供 | 対象の Enterprise 組織 | ★ |
| 9 | Claude Code | 2027 年 2 月 16 日から自動モードにサーバー側の安全チェックが必須 | 自動モードを使う開発者 | ★★ |
| 10 | Claude Code | MCP サーバーから配布されるスキルが正式提供 | 開発者 | ★★ |
| 11 | Antigravity | Gemini Helium が Antigravity のアプリ・CLI で使える | 開発者 | ★★ |
| 12 | Codex | `Ctrl+X` → `o` で会話だけを表示するなど TUI の改善 | 開発者 | ★ |

## ChatGPT: 話しながら、カメラや画面を見せて質問できるように

### 何が変わったか

> We're rolling out Live 1.2 in ChatGPT Voice.

（ChatGPT Voice で Live 1.2 の提供を順次始めています。）

> On Plus and Pro, you can share your camera or screen while you talk in Chat or Work.

（Plus と Pro では、Chat または Work で話しながら、カメラや画面を共有できます。）

> Sharing is available only in the ChatGPT apps for iOS and Android.

（共有は iOS と Android の ChatGPT アプリでのみ使えます。）

ChatGPT と声で会話する機能（ChatGPT Voice）の中身が、新しい Live 1.2 に順次切り替わります。
有料の Plus・Pro では、話している途中でスマートフォンのカメラ映像や画面を ChatGPT に見せ、それについて質問できます。
あわせて、Free・Go を含む対象のプランで声の種類が 15 種類増えます。

**身近な例**: 公式ページの例では、メニューをめくりながらカメラで見せ、ベジタリアン向けの料理を探してもらっています。

**使える人・始め方**: Free と Go では、Live 1.2 は音声だけの会話で、Web・デスクトップ・iOS / Android アプリで使えます。カメラと画面の共有は Plus と Pro が対象で、iOS / Android の ChatGPT アプリだけです。公式ページには「Update to the latest ChatGPT app to get started.」（最新の ChatGPT アプリに更新すると始められます）とあります。順次提供のため、すぐに使えない場合があります。

出典: https://help.openai.com/en/articles/6825453-chatgpt-release-notes

## Gemini: 新しいモデル Gemini Helium が Gemini アプリに

### 何が変わったか

> Gemini Helium brings best-in-class intelligence speed and efficiency to high-volume workloads, parallel subagents, and everyday tasks.

（Gemini Helium は、大量の処理、並行して動くサブエージェント、日常の作業に、クラス最高水準の賢さ・速さ・効率をもたらします。）

> In the Gemini app, free users will get access to Gemini Helium via auto model selection

（Gemini アプリでは、無料の利用者も、自動のモデル選択を通じて Gemini Helium を使えるようになります。）

Google が新しい AI モデル「Gemini Helium」を発表し、Gemini アプリでの提供を始めました。
公式の発表では、速さと効率を重視したモデルで、Gemini アプリでは返答が速くなると説明されています。
無料プランでは、自分でモデルを選ぶのではなく、質問に合うときに自動で Helium が使われます。

**身近な例**: 公式の発表では、電話の前に散らかったメモを話す要点にまとめる、年末の贈り物を直前に探す、といった場面が挙げられています。

**使える人・始め方**: 公式の発表には「Try Helium in the Gemini app for all users」（Gemini アプリですべての利用者が試せる）とあり、提供は「rolling out globally」（世界で順次提供）です。無料の利用者は自動のモデル選択を通じて使えます。Google AI Pro・Ultra の契約者は、Google 検索の AI モードでも使えます。開発者向けには Gemini API・Google AI Studio・Google Antigravity で提供されています。対応する言語は公式ページに記載がありません。

出典: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/ 、https://antigravity.google/blog/gemini-helium-in-google-antigravity

## Claude: 声で使える言語が増え、ライブ翻訳も（ベータ）

### 何が変わったか

> On all plans, you can now dictate in 60 languages, up from 23

（すべてのプランで、音声入力が 23 言語から 60 言語に増えました。）

> It’s in beta on iPhone and Android, for Pro, Max, and Ultra plans, in all 50 voice mode languages.

（ライブ翻訳は iPhone と Android で、Pro・Max・Ultra プランを対象に、音声モードの 50 言語すべてでベータとして使えます。）

Claude に声で文字を入力する機能（音声入力）は 23 言語から 60 言語に、声で会話する音声モードは 15 言語から 50 言語に増えました。
英語以外の言語はベータです。
あわせて、Claude が 2 人の間に入って声で通訳する「ライブ翻訳」がベータで始まりました。1 台のスマートフォンを 2 人で使います。

**身近な例**: 旅行先で、言葉の通じない店員さんとスマートフォン 1 台をはさんで、Claude に声で通訳してもらう、という場面です。

**使える人・始め方**: 音声入力と音声モードの言語追加はすべてのプランが対象です。ライブ翻訳は Pro・Max・Ultra プランで、iPhone と Android のアプリで使えます（ベータ）。追加された言語の一覧と、日本語が含まれるかどうかは、この発表には記載がありません。

出典: https://claude.com/resources/articles/talk-instead-of-type

## 一般向けのそのほかの更新

- **ChatGPT（Apple Watch）**: dot からのメッセージを Apple Watch で見て、文字入力や音声で返信できるようになりました。対象は 18 歳以上の Plus・Pro・Business の利用者で、Enterprise・Edu・Healthcare のワークスペースでは使えません。watchOS 26 以降と、ペアリングした iPhone の最新の ChatGPT アプリが必要です（[リリースノート](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)）
- **ChatGPT（iPhone）**: iPhone の Plus・Pro の利用者は、連絡先を調べてリマインダーを作るなど、リマインダー・連絡先・ホーム・アラームを ChatGPT に頼めるようになりました（[リリースノート](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)）
- **Claude（Team プラン）**: ブラウザでの作業中に、Claude が 2 段階認証のコードを探し、利用者が OK すると入力するようになりました（[changelog](https://claude.com/changelog/claude-finds-verification-codes)）
- **Claude（ブラウザ操作）**: ブラウザでの作業中に、PIN や API キーをチャットではなく専用の安全な入力欄で渡せるようになりました（[changelog](https://claude.com/changelog/secure-form-pins-and-api-keys)）
- **Claude（Enterprise）**: プロジェクトのタグが、対象の Claude Enterprise 組織で正式提供になりました（[changelog](https://claude.com/changelog/project-tags-is-now-generally-available)）

## 開発者向けのまとめ

- **Claude Code（自動モードの変更予告）**: 2027 年 2 月 16 日から、自動モードはサーバー側の安全チェックが必須になり、クライアント側のチェックは動かなくなります。Claude Code 2.1.345 以降・Claude Desktop 19.9903.1 以降への更新と、使っているゲートウェイの確認が求められています。公式ページは、更新しないと「you may lose access to auto mode, and scripts, CI jobs, and runners may fail」（自動モードが使えなくなり、スクリプト・CI・ランナーが失敗するおそれがある）としています（[changelog](https://claude.com/changelog/auto-mode-changes-february-16)）
- **Claude Code 2.1.353**: MCP サーバーから配布されるスキルが正式提供になりました。自動モードが、設定にある拒否のルール（`permissions.deny` など）を Claude に見せるようになり、ルールに当たって止まる回数が減ります。`ctrl+x d` でブロックされたサイトやコマンドを拒否して次の確認へ進めます。Claude Opus 4.1 の提供終了の警告も追加されました（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Antigravity（Gemini Helium）**: Gemini Helium が、Gemini for business のアカウントを含むすべての利用者に順次提供されています。思考の深さを Low・Medium・High・Extra High の 4 段階から選べ、Orchestrator の実行役のモデルにも使えます（[ブログ](https://antigravity.google/blog/gemini-helium-in-google-antigravity)）
- **Codex 0.179.0**: `Ctrl+X` → `o` で両側のサイドバーを隠して会話に集中できます（書きかけの入力は残ります）。選択モードで Vim 風の操作で会話の文字をコピーでき、Cloud タスクを一覧にピン留めできます。修正では、サンドボックスの制限を外して再実行するときに別の承認を求めるようになりました（[リリース](https://github.com/openai/codex/releases/tag/rust-v0.179.0)）

## 今日は更新がなかったもの

- Gemini のリリースノート（最新は 2026-12-15。Gemini Helium は Google のブログで発表）
- Antigravity CLI（最新版は 1.5.30）

## 用語メモ

- **ChatGPT Voice**: ChatGPT と声で会話する機能
- **dot**: ChatGPT の機能の名前。リリースノートの項目からは機能の中身が読み取れないため、詳しくは公式のリリースノートを参照
- **モデル**: AI の頭脳にあたる部分。同じアプリでも、使うモデルによって賢さや速さが変わる
- **自動のモデル選択**: 質問の内容に合わせて、アプリが使うモデルを自動で選ぶしくみ
- **音声入力**: 話した言葉を文字にして入力する機能
- **ベータ**: 正式提供の前の試験的な提供。動作や内容が変わることがある
- **2 段階認証**: パスワードに加えて、スマートフォンなどに届くコードで本人確認するしくみ
- **自動モード**: Claude Code が、確認なしで進めてよい操作かを自動で判断しながら作業するモード
- **MCP**: AI のアプリに外部のツールやデータをつなぐための共通の規格
- **スキル**: Claude に特定の作業の手順を教えるためのファイルのまとまり
- **サブエージェント**: 親の AI から作業を任されて、別に動く AI
- **TUI**: ターミナルの中で動く、画面つきの操作画面
