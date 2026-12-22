---
title: "AI アップデート日報 2026-12-23 - Claude のプロジェクト同士がメッセージをやり取りできるように"
date: 2026-12-23T05:46:12+09:00
draft: false
tags: ["ai-digest", "claude", "chatgpt"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "旅行かばんと地図のある机から、貯金箱と植物のある机へ、紙飛行機の手紙が飛んでいくイラスト"
---

## 今日の 3 行

- Claude で、あるプロジェクトから自分のほかのプロジェクトへメッセージを送れるようになりました（Pro・Max・Ultra プランのベータ版）。
- ChatGPT のアシスタント「dot」が、参加者全員の許可を得たうえで会議を文字起こしし、メモとやることの一覧を作れるようになります（対象の Business・Enterprise の利用者へ順次提供）。
- 金融機関向けの「ChatGPT for Financial Services」が更新され、条件に合う会社を探す機能などが加わりました。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | Claude | プロジェクトからほかのプロジェクトへメッセージを送れる（ベータ） | Pro・Max・Ultra プラン | ★★ |
| 2 | ChatGPT | dot が会議を文字起こしし、メモとやることを作る | 対象の Business・Enterprise の利用者（macOS） | ★★ |
| 3 | ChatGPT | 金融機関向け版に会社の絞り込みなどを追加 | 銀行・資産運用会社・投資会社などの金融機関 | ★★ |

## Claude: プロジェクトからほかのプロジェクトへメッセージを送れるように（ベータ）

### 何が変わったか

> If you run more than one project, you can now let one project message your other projects.

（複数のプロジェクトを動かしている場合、あるプロジェクトから自分のほかのプロジェクトへメッセージを送らせることができるようになりました）

> The first time a project messages another project, you're asked for permission, with Allow once and Always allow options.

（プロジェクトが別のプロジェクトへ初めてメッセージを送るときは許可を求められ、「1 回だけ許可」か「常に許可」を選べます）

プロジェクトは、テーマごとに会話や資料をまとめておく Claude の作業場所です。今回の更新で、片方のプロジェクトからもう片方へ、Claude に連絡させられるようになりました。初めて送るときには確認があり、プロジェクトの設定でメッセージをオフにすることもできます。

**身近な例**: 「旅行の計画」と「家計の管理」を別々のプロジェクトにしているとき、決まった旅費を旅行側から家計側へ伝えてもらう場面が考えられます。

**使える人・始め方**: Pro・Max・Ultra プランで、Claude のアプリでベータ版として使えます。ベータの期間中に内容が変わる可能性があると書かれています。

出典: https://claude.com/changelog/projects-can-message-each-other

## ChatGPT: dot が会議を文字起こしし、やることを整理

### 何が変わったか

> With everyone’s permission, your dot can now follow along and transcribe meetings, so it can help with action items. Your dot uses your computer’s audio, so it doesn’t join the meeting as a participant.

（全員の許可があれば、dot が会議の流れを追って文字起こしし、やることの整理を手伝えるようになりました。dot はパソコンの音声を使うため、参加者として会議に入ることはありません）

> When you stop recording, your dot gives you meeting notes and a list of action items, and those are stored in ChatGPT Space.

（録音を止めると、dot が会議のメモとやることの一覧を渡し、それらは ChatGPT Space に保存されます）

dot は、会話と会話の合間も作業を進められる、ChatGPT の中のアシスタントです。会議中に自分だけに見える形で dot へ質問したり、会議で約束した作業の下書きを用意してもらったりできます。

公式のヘルプによると、dot が聞いていることはほかの参加者へ自動では通知されません。使う前に、録音と文字起こしをすることを全員に伝え、許可を得るよう案内されています。

**身近な例**: 打ち合わせ中に「資料は全部送ると決めたのか、料金のページだけだったか」を、話を止めずに dot へ確かめる場面です。

**使える人・始め方**: 対象の ChatGPT Business・Enterprise の利用者に、macOS のデスクトップアプリで全世界に順次提供されます。Enterprise では、先にワークスペースの管理者が機能を有効にする必要があります。

出典: https://help.openai.com/en/articles/6825453-chatgpt-release-notes / https://help.openai.com/en/articles/20001530

## ChatGPT: 金融機関向け版に、条件に合う会社を探す機能

### 何が変わったか

> With Company Screeners, investors can quickly build a shortlist of companies that match their investment criteria.

（Company Screeners を使うと、投資家は自分の投資条件に合う会社の候補リストをすばやく作れます）

「ChatGPT for Financial Services」は、金融の仕事に合わせた法人向けの ChatGPT です。今回は会社の絞り込みのほか、金融資料の検索の改善、使えるデータの追加、Excel・Word・PowerPoint のアドイン（追加機能）の更新が発表されました。

ChatGPT で調べた内容の続きを、Excel や PowerPoint の中で進めることもできます。

**身近な例**: 投資会社の担当者が「売上が年 10% より多く伸びていて、営業利益が黒字のソフトウェア会社」を探し、伸びた理由を出典つきで尋ねる場面です。

**使える人・始め方**: 銀行・資産運用会社・投資会社などの金融機関が対象です。すでに ChatGPT Enterprise を使っている組織は担当チームを通じて利用を申請し、新しい組織は営業窓口へ問い合わせます。個人向けプランでの提供は、公式ページに記載がありません。

出典: https://openai.com/index/chatgpt-financial-services-updates

## 開発者向けのまとめ

- **Claude Code 2.1.355・2.1.356**: どちらも不具合の修正と安定性の改善のみで、新機能の記載はありません（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）

## 今日は更新がなかったもの

- Gemini（最新のリリースノートは 2026-12-15）
- Codex（最新版は 0.179.0）
- Antigravity CLI（最新版は 1.5.30）

## 用語メモ

- **プロジェクト**（Claude）: テーマごとに会話や資料をまとめておく作業場所
- **dot**（ChatGPT）: 会話と会話の合間も作業を続けられる、ChatGPT の中のアシスタント
- **ChatGPT Space**: dot が作った会議のメモなどが保存される、ChatGPT の中の場所
- **ベータ版**: 正式提供の前に、試験的に使えるようにした版
- **ワークスペース**: 会社などの組織が ChatGPT を共同で使うための区画
- **アドイン**: Excel などのソフトに後から足す追加機能
