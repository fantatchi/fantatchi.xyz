---
title: "AI アップデート日報 2026-12-11 - Google 検索の音声会話「Search Live」で、話しながら画面でも答えを確かめられるように"
date: 2026-12-11T06:00:00+09:00
draft: false
tags: ["ai-digest", "claude", "chatgpt", "gemini"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
---

## 今日の 3 行

- Google アプリの Search Live（声で話しながら検索する機能）で、音声の答えに合わせて、ひと目で分かる回答が画面にも表示されるようになりました。
- Claude で、メールやカレンダーを見て自分から仕事を引き受けるエージェント「Claude Duet」が研究プレビューを終え、順番待ちなしで使えるようになりました（Pro・Max・Ultra・Team プラン）。
- Chrome の Gemini で、会話しながら「スキル」（よく使う指示を保存したもの）を作れるようになり、合うスキルを Gemini が自動で使うようにもできます。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | Google 検索 | Search Live の答えが画面にも出る | AI Mode が使える地域・言語の利用者 | ★★★ |
| 2 | Claude | 自分から動くエージェント Claude Duet の研究プレビュー終了 | Pro・Max・Ultra・Team プラン（EEA・英国・スイスを除く） | ★★ |
| 3 | Gemini in Chrome | 会話でスキルを作れる・自動で使える | Chrome デスクトップ版の利用者 | ★★ |
| 4 | ChatGPT | 検査結果をつなぐ・医療の予約を探す | 米国の Free・Go・Plus・Pro 利用者 | ★★ |
| 5 | Claude | Microsoft Purview の秘密度ラベルに対応 | Enterprise プラン | ★★ |
| 6 | Gemini アプリ | 連携アプリを追加 | 対象は公式ページに記載がありません | ★ |
| 7 | Google Playground | 30 か国以上・40 言語以上に拡大 | 追加された国の利用者 | ★ |
| 8 | Claude API | ツールの結果を待つ間もエージェントが作業を続けられる | 開発者 | ★★ |
| 9 | Gemini API | 文字起こしモデル Gemini Transcribe 1 | 開発者 | ★★ |

## Google 検索: Search Live で、話しながら画面でも答えを確かめられる

### 何が変わったか

> Search Live now delivers glanceable, visual responses on your screen to complement the voice conversation.

（Search Live は、音声での会話を補うために、ひと目で分かる視覚的な回答を画面に表示するようになりました。）

Search Live は、Google アプリで声を使って会話しながら調べものをする機能です。
これまでは声のやり取りが中心でしたが、今回から答えの要点が画面にも表示され、聞きながら目でも確かめられます。
公式ブログは、この機能が新しいモデル Gemini 4 Live で動いていると紹介しています。

**身近な例**: 鉢植えの葉が黄色くなった理由をカメラを向けながら声で聞き、答えを聞きつつ、画面に出た要点で手入れの手順を見直す。

**使える人・始め方**:

> Visual responses in Search Live are available in all supported AI Mode locations and languages.

（Search Live の視覚的な回答は、AI Mode が使えるすべての地域と言語で利用できます。）

> This update is now available globally, so you can try it out today.

（この更新は世界中で提供済みで、今日から試せます。）

始め方は、Google アプリの Live アイコンをタップし、必要ならカメラの映像をオンにして質問する、と書かれています。対象プランは公式ページに記載がありません。

出典: https://blog.google/products-and-platforms/products/search/search-live-visual-responses-gemini-4-live/

## Claude: 自分から仕事を引き受けるエージェント「Claude Duet」が研究プレビューを終了

### 何が変わったか

> Claude Duet, our proactive agent that checks connected tools like your email and calendar and picks up tasks without waiting to be asked, is out of research preview.

（Claude Duet は、メールやカレンダーなどつないだツールを確認し、頼まれるのを待たずに作業を引き受ける、自分から動くエージェントです。研究プレビューを終えました。）

> Claude Duet is out of research preview, with no waitlist.

（Claude Duet は研究プレビューを終え、順番待ちなしで使えます。）

エージェントは、指示を 1 回ずつ待つのではなく、目的に向けて自分で手順を進める AI のことです。
Claude Duet は、つないだメールやカレンダーを見て、やるべきことを自分から拾い上げます。
公式ページは、研究プレビューでの学びをもとに、作業を最後までやり切ることが増え、利用者の手を止める回数が減り、ほかの Claude 製品との連携が深まり、何をしているかがより見えるようになったと書いています。

**身近な例**: 届いた日程調整のメールを Claude Duet が見つけ、カレンダーの空きを確かめて返信の準備までしておく。

**使える人・始め方**:

> Available on Pro, Max, Ultra, and Team plans.

（Pro・Max・Ultra・Team プランで利用できます。）

公式ページによると、iOS・Android・Mac・ウェブで使えます。ただし EEA（欧州経済領域）・英国・スイスでは使えず、対応を進めているとされています。

注意点として、公式ページは次のように書いています。

> It’s built to check with you before taking important actions like sending an email or making a purchase, but it won’t always ask first, for example when it runs a task you’ve scheduled.

（メールの送信や買い物のような重要な操作の前には確認するように作られていますが、たとえば予約したタスクを実行するときなど、必ず先に確認するとは限りません。）

始め方の手順は、この更新のページには記載がありません（ヘルプセンターの案内記事へのリンクがあります）。

出典: https://claude.com/changelog/claude-duet-out-of-research-preview

## Gemini in Chrome: 会話でスキルを作り、合うものを自動で使える

### 何が変わったか

公式ブログは、スキルについて 3 つの更新を挙げています。

> Now you can easily add helpful context to your skills

（スキルに、役に立つ手がかりとなる資料を簡単に追加できるようになりました。）

> chat directly with Gemini in Chrome to build skills

（Chrome の Gemini と直接会話して、スキルを作れます。）

> let Gemini automatically apply the right skill for you

（合うスキルを Gemini が自動で使うようにできます。）

Chrome のスキルは、よく使う指示を保存しておき、あとで呼び出せるようにしたものです。
今回から、指示と一緒に参考になるファイルを付けられ、会話しながらスキルを作れ、場面に合ったスキルを Gemini が自分で選んで使えるようになります。
公式ブログによると、自動で使うかどうかはスキルごとにオン・オフでき、スキルは保存前に VirusTotal（ファイルの安全性を調べるサービス）で検査されます。

**身近な例**: 「商品ページを見たら、送料と返品条件を表にまとめる」というスキルを会話で作っておき、通販サイトを開いたときに Gemini が自動でそのスキルを使う。

**使える人・始め方**:

> These updates are rolling out on Chrome desktop in all regions and languages supported by Gemini in Chrome.

（これらの更新は、Chrome の Gemini が対応しているすべての地域と言語で、デスクトップ版 Chrome に順次提供されます。）

始め方は、Chrome の Gemini を開いてスキル作りを頼むか、Chrome の 3 点メニューの「Extensions and skills」>「Manage skills」から、と書かれています。対象プランは公式ページに記載がありません。

出典: https://blog.google/products-and-platforms/products/chrome/gemini-chrome-skills-update/

## 4 件目以降のまとめ

- **ChatGPT**: Labcorp と Quest Diagnostics（米国の臨床検査会社）の検査結果を ChatGPT の Health につなげられるようになり、医師や検査の予約も ChatGPT で探せるようになりました。米国の Free・Go・Plus・Pro 利用者に順次提供です（[リリースノート](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)）
- **Claude**: Claude Enterprise が Microsoft Purview の秘密度ラベルに対応し、Microsoft 365 コネクタと Office アドインでラベルによるブロックが正式提供になりました。ファイルの検査などほかの一部の機能はベータです（[記事](https://claude.com/resources/articles/microsoft-purview-sensitivity-labels)）
- **Gemini アプリ**: 連携アプリ（Gemini から操作できる外部サービス）が新たに順次追加され、これまでの合計は 70 を超えました。Gemini の設定からつなぎ、会話で @ を付けて呼び出せます（[記事](https://blog.google/innovation-and-ai/products/gemini-app/connected-apps/)）
- **Google Playground**: コードを書かずにブラウザーゲームを作って共有できる Playground が、30 か国以上・40 以上の言語に広がりました。追加された国の一覧はヘルプセンターにあります（[記事](https://blog.google/innovation-and-ai/technology/ai/playground-expansion/)）

## 開発者向けのまとめ

- **Claude API**: async tools（ツールの結果を待つ間もエージェントが作業を続けられる仕組み）が Messages API で正式提供になりました。Claude Opus 4.8 以降のモデルで使え、Claude Managed Agents では公開ベータです（[記事](https://claude.com/resources/articles/async-tools)）
- **Gemini API**: 文字起こしモデル Gemini Transcribe 1（長い音声の一括処理）と Gemini Transcribe Live 1（リアルタイム処理）が、Gemini API と Google AI Studio で使えるようになりました。Gemini アプリと YouTube の自動字幕でも使われ、Chrome と Google Antigravity には順次提供されます（[記事](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)）

## 今日は更新がなかったもの

- Gemini アプリ（最新のリリースノートは 2026-11-17）
- Claude Code（最新は 2.1.341）
- Codex（最新は 0.175.0）
- Antigravity CLI（最新は 1.5.16）

## 用語メモ

- **Search Live**: Google アプリで、声で会話しながら調べものをする機能。
- **AI Mode**: Google 検索で、AI が質問に答える形の検索。
- **エージェント**: 指示を 1 回ずつ待たず、目的に向けて自分で手順を進める AI。
- **研究プレビュー**: 正式提供の前に、限られた形で試してもらう段階。
- **スキル（Chrome の Gemini）**: よく使う指示を保存して、あとで呼び出せるようにしたもの。
- **秘密度ラベル**: 文書に「社外秘」などの扱いを示す印を付け、取り扱いを制限する Microsoft の仕組み。
- **連携アプリ**: Gemini から操作したり情報を読んだりできるようにつないだ外部のサービス。
- **API**: プログラムから AI の機能を呼び出すための窓口。
- **正式提供**: ベータなどの試験段階を終え、対象の利用者が普通に使える状態になること。
