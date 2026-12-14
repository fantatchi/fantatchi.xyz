---
title: "AI アップデート日報 2026-12-15 - Gemini Live が、話しながら作業を代わりに進めてくれるように"
date: 2026-12-15T06:00:00+09:00
draft: false
tags: ["ai-digest", "gemini", "chatgpt", "claude", "claude-code", "antigravity"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "片付け中のガレージで、スマートフォンのカメラを荷物に向けながらアシスタントに話しかけている人のイラスト"
---

## 今日の 3 行

- Gemini Live（Gemini と声で話す機能）が、話している間に作業を進めたり、カメラに映したものを見て手伝ったりできるようになり、Android と iOS で無料で順次提供が始まりました。
- ChatGPT のデスクトップアプリ（Mac）に、画面を見ながらパソコンの操作を代わりに行う「Skydive」が加わり、Pro などの有料プランから順次提供されています。
- Claude のスマートフォン・タブレットのアプリで、自分専用のホーム画面ウィジェットを Claude に作ってもらえるようになりました（有料プランのベータ版）。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | Gemini | Gemini Live が作業を代わりに進めるように | 無料を含む Android・iOS の利用者（EEA・英国・スイス・ナイジェリアを除く） | ★★★ |
| 2 | ChatGPT | Mac を代わりに操作する Skydive | Pro、Business の Premium シート | ★★ |
| 3 | Claude | ホーム画面ウィジェットを作ってもらえる | Pro・Max・Ultra（iPhone・iPad・Android） | ★★ |
| 4 | Gemini | 新しい「Gemini エージェント」 | 米国・カナダ・オーストラリア・韓国の 18 歳以上の個人アカウント | ★★ |
| 5 | ChatGPT | Chat と Work の画面が 1 つに | Plus・Pro・Business | ★★ |
| 6 | Claude | チャットをプロジェクトへ移動できる | Pro・Max・Ultra（ベータ） | ★ |
| 7 | Claude | 使うモデルを自動で選ぶ「Auto」 | 対象の Claude Enterprise の組織 | ★ |
| 8 | Claude Code | 自動モードで止められた操作をその場で許可 | 開発者 | ★★ |
| 9 | Claude Code | VS Code のターミナルの内容を Claude が読める | 開発者 | ★★ |
| 10 | Antigravity CLI | コマンドからログイン・使用量の確認 | 開発者 | ★ |

## Gemini: Gemini Live が、話しながら作業を進めてくれるように

### 何が変わったか

> Starting today, we're launching new agentic capabilities in Gemini Live on Android and iOS, powered by our new Gemini 4 Live model.

（本日から、新しい Gemini 4 Live モデルを使った、エージェントとしての新しい機能を Android と iOS の Gemini Live で提供し始めます。）

> These new capabilities are rolling out starting today on Android and iOS, for free in 70+ languages and dialects.

（これらの新機能は本日から Android と iOS で、70 以上の言語と方言で無料で順次提供されます。）

Gemini Live は、Gemini のアプリで声を使って会話する機能です。
今回の更新で、質問に答えるだけでなく、話している間に複数の作業を進めたり、カメラで見せたものに合わせて動いたりできるようになったと説明されています。
Google のブログでは、作業の前にまず利用者の許可を求めるように作られている、とも書かれています。
エージェント（指示を受けて、自分で手順を考えて作業を進める AI）としての機能が、声の会話に加わった形です。

**身近な例**: クローゼットやガレージを片付けながら、カメラを荷物の山に向けて話しかけると、Gemini が品物の仕分けを手伝う、という使い方がブログで紹介されています。

**使える人・始め方**: Android と iOS の Gemini アプリで、無料で順次提供されています。Gemini のリリースノートには、Gemini Live が使えるすべての地域で提供し、EEA（欧州経済領域）・英国・スイス・ナイジェリアは除くと書かれています。また「一部の機能は設定やサブスクリプションが必要」「18 歳以上」とも書かれています。70 以上の言語に日本語が含まれるかは、公式ページに記載がありません。始め方は、Android か iOS の Gemini アプリを開いて Live のボタンを押す、と案内されています。

出典: https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-live-agent/ 、https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/ 、https://gemini.google/release-notes/

## ChatGPT: Mac の操作を代わりに行う「Skydive」

### 何が変わったか

> With Skydive, you can ask ChatGPT to show you how to do something on your Mac or do it for you.

（Skydive を使うと、Mac での操作のしかたを ChatGPT に教えてもらったり、代わりにやってもらったりできます。）

> Skydive is a new interface for your computer that turns words into actions.

（Skydive は、言葉を操作に変える、パソコン向けの新しいインターフェースです。）

Skydive は、ChatGPT の Mac 用デスクトップアプリで使える新機能です。
文字か声で頼むと、ChatGPT が画面に映っているものを見て、クリックや文字入力、アプリの切り替えを行います。
作業の途中で利用者が指示を足して、進め方を変えることもできると説明されています。

**身近な例**: 「この表の数字をメールの下書きに貼っておいて」と声で頼み、マウスに触らずに ChatGPT に作業してもらう、という使い方です。

**使える人・始め方**: ChatGPT のリリースノートには「Pro の利用者（EEA・英国・スイスを除く）と、ChatGPT Business で Premium シートを持つ利用者へ順次提供」と書かれています。OpenAI の発表では、これらの地域の Pro 利用者と Windows にも近く広げる予定とされています。使うには、Mac 用の ChatGPT デスクトップアプリを最新版に更新します。Skydive の利用は、ChatGPT と Codex の既存の利用枠から差し引かれます。

出典: https://help.openai.com/en/articles/6825453-chatgpt-release-notes 、https://openai.com/index/meet-skydive

## Claude: 自分専用のホーム画面ウィジェットを作ってもらえる

### 何が変わったか

> You can now ask Claude in a chat to make a widget for your Home Screen. To get started, update the app.

（チャットで Claude に頼んで、ホーム画面のウィジェットを作ってもらえるようになりました。始めるには、アプリを更新してください。）

ウィジェットは、スマートフォンのホーム画面に置いて、アプリを開かずに情報を見られる小さな窓のようなものです。
今回の更新で、「こういうウィジェットがほしい」と Claude に頼むと、自分専用のものを作ってもらえるようになりました。
公式ページによると、利用者が許可すれば、ウィジェットはコネクタ（Claude を外部のサービスにつなぐ仕組み）やウェブサイトを使い、アプリを閉じていても Claude に問い合わせられます。

**身近な例**: 毎朝見たい情報をまとめて表示するウィジェットを、チャットで説明して作ってもらい、ホーム画面に置いておく、という使い方です。

**使える人・始め方**: Pro・Max・Ultra プランのベータ版です。対象は iOS 26.4 以降の iPhone・iPad と、Android 12 以降の Claude アプリです。始めるにはアプリを更新します。ウィジェットが Claude に問い合わせると利用上限に数えられ、クレジットを有効にしている場合はその後クレジットが使われます。

出典: https://claude.com/changelog/home-screen-widgets-from-claude

## そのほかの一般向けの更新

- **Gemini**: 新しい「Gemini エージェント」が、アプリやウェブをまたいだ日々の作業を手伝う機能として発表されました。会話が 1 本のスレッドで続き、毎朝その日のまとめを届ける機能もあります。米国・カナダ・オーストラリアの英語と、カナダのフランス語・韓国の韓国語で、18 歳以上の個人の Google アカウントにウェブ・Android・iOS・デスクトップで無料で順次提供されます。来年早々に対象国を広げる予定です（[Google のブログ](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/)、[リリースノート](https://gemini.google/release-notes/)）
- **ChatGPT**: Chat と Work のタブを切り替えずに、1 つの会話で質問・ファイル作成・ウェブでの作業ができるようになりました。Plus・Pro・Business でモバイル・ウェブ・デスクトップに順次提供され、Enterprise はベータから始まります（[リリースノート](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)、[Codex の changelog](https://developers.openai.com/codex/changelog/#codex-2026-12-14-chat-and-work)）
- **Claude**: 自分のチャットを、自分の非公開のプロジェクトへ移動できるようになりました。Pro・Max・Ultra のベータで、新しい版のプロジェクトを使っている利用者に順次提供されます。移動は取り消せません（[changelog](https://claude.com/changelog/move-chats-into-projects)）
- **Claude**: 対象の Claude Enterprise の組織で、管理者が使うモデルを自動で選ぶ「Auto」をオンにできるようになりました（ベータ）（[changelog](https://claude.com/changelog/auto-model-router-beta)）

## 開発者向けのまとめ

- **Claude Code 2.1.347**: 自動モードが止めた操作を、Claude が止まったときに表示される確認から許可できるようになりました（ターミナルでは `ctrl+x y` で常に許可、`ctrl+x o` で 1 回だけ許可）。macOS・Linux・WSL では、スクリプトの中からでもホームフォルダやディスク全体を `rm` で消そうとすると拒否されます。`CLAUDE_CONFIG_DIR` を設定していると `~/.claude` の指示が読み込まれなくなる、互換性のない変更があります（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.347**: 過去のプルリクエストで `/code-review` を試し、`REVIEW.md` の変更が効くかを確かめる `/eval-builder` が加わりました（有料プランのベータ）（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code（VS Code）**: ビルドが失敗した理由を、ターミナルの出力を貼り付けずに Claude へ聞けるようになりました（[changelog](https://claude.com/changelog/vs-code-reads-terminal-and-tabs)）
- **Antigravity CLI 1.5.17〜1.5.30**: 2 週間ぶんの 14 版がまとめて出ています。`agy login`・`agy logout` で対話画面を開かずにサインイン・サインアウトでき（1.5.28）、`agy usage` で会話を始めずに利用枠を確認できます（1.5.22）。全画面の会話履歴を見返し、過去のプロンプトに戻って編集・再送する機能も加わりました（1.5.19）（[1.5.28](https://antigravity.google/releases?tab=cli&version=1.5.28)、[1.5.22](https://antigravity.google/releases?tab=cli&version=1.5.22)、[1.5.19](https://antigravity.google/releases?tab=cli&version=1.5.19)）

## 今日は更新がなかったもの

- Codex（最新は 0.177.4）

## 用語メモ

- **エージェント**: 指示を受けて、自分で手順を考えて作業を進める AI。
- **EEA（欧州経済領域）**: EU 加盟国にアイスランド・リヒテンシュタイン・ノルウェーを加えた地域。
- **ウィジェット**: ホーム画面に置いて、アプリを開かずに情報を見られる小さな表示。
- **コネクタ**: Claude を外部のサービスにつなぐ仕組み。
- **自動モード**: Claude Code で、安全と判断した操作を確認なしで進め、危ない操作だけ止める動き方。
- **ベータ**: 正式提供の前に、試験的に使えるようにした段階。
