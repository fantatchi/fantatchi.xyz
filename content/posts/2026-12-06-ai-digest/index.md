---
title: "AI アップデート日報 2026-12-06 - ChatGPT Pro で、次に送る文の候補が出るように"
date: 2026-12-06T06:00:00+09:00
draft: false
tags: ["ai-digest", "chatgpt", "codex"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "自宅の机でノートパソコンに向かう人のそばに、空白の吹き出しが浮かんでいるイラスト"
---

## 今日の 3 行

- ChatGPT Pro の「Composer predictions」がベータを終え、AI の返事のあとに、次に送るメッセージの候補が表示されるようになりました。
- 候補は Tab キー（デスクトップ・ウェブ）または Space キー（モバイル）で入力欄に入れられ、送る前に書き換えられます。
- 今日は Claude・Gemini のリリースノートと、Claude Code・Codex・Antigravity CLI の changelog に新しい更新はありませんでした。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | ChatGPT | 次に送るメッセージの候補を表示（ベータ終了） | 18 歳以上の個人の ChatGPT Pro 利用者（対応地域） | ★★ |

## ChatGPT: 次に送るメッセージの候補が表示される「Composer predictions」

### 何が変わったか

> Composer predictions are now out of beta. After a reply in a chat, you may see a suggested next message based on your current conversation.

（Composer predictions はベータを終えました。チャットで返事が来たあと、今の会話をもとにした「次に送るメッセージ」の候補が表示されることがあります。）

AI の返事を読んだあと、次に何を頼むかを考えて打ち込む手間を減らす機能です。
会話の流れから、次に送りそうな一文を ChatGPT が先回りして提案します。
公式ページによると、候補はデスクトップ・ウェブでは Tab キー、モバイルでは Space キーで入力欄に入れられ、送る前に書き換えることも、候補を使わず自分で書くこともできます。

**身近な例**: 資料の要約を頼んだあと、「では、この内容を 3 行のメールにして」といった次の一言が候補として出て、キー 1 つで入力欄に入る。

**使える人・始め方**: リリースノートでは、対象は対応地域の 18 歳以上の個人の ChatGPT Pro 利用者で、Codex デスクトップアプリのローカル・SSH のスレッドで使えると書かれています。Codex のクラウドのスレッドと、デスクトップ・ウェブ・モバイルの ChatGPT Work へは、順次広げるとしています。

> We're gradually expanding access to Codex cloud threads and to ChatGPT Work on desktop, web, and mobile.

（Codex のクラウドのスレッドと、デスクトップ・ウェブ・モバイルの ChatGPT Work への提供を順次広げています。）

候補を作ること自体には費用がかかりません。

> Generating suggestions doesn't cost extra, use credits, or count toward usage limits. Normal limits and billing apply when you send a message.

（候補の生成に追加の費用はかからず、クレジットも使わず、利用上限にも数えられません。メッセージを送ったときは通常の上限と課金が適用されます。）

機能の案内ページには、対象の利用者では既定でオンになっていると書かれています。

> Composer predictions are on by default for eligible users.

（Composer predictions は、対象の利用者では既定でオンです。）

オフにするには、Codex デスクトップアプリの **Settings** → **General > Composer** で **Show predictions** をオフにします。モバイルでは ChatGPT アプリの **Settings > General > Show predictions** です（案内ページの記載）。
なお案内ページは、対象プランに self-serve の ChatGPT Business と ChatGPT Enterprise も挙げています。日本が対応地域に入るかどうかは、公式ページに記載がありません。

出典: https://help.openai.com/en/articles/6825453-chatgpt-release-notes （機能の案内「Composer predictions」: https://help.openai.com/articles/20001601 ）

## 今日は更新がなかったもの

- Claude アプリ（最新のリリースノートは 2026-12-04）
- Gemini アプリ（最新のリリースノートは 2026-11-17）
- Claude Code（最新は 2.1.337）
- Codex（最新は 0.174.0）
- Antigravity CLI（最新は 1.5.16）

## 用語メモ

- **ベータ**: 正式提供の前に試せる段階。仕様が変わることがある。
- **スレッド**: 1 つの話題についての、AI とのやりとりのまとまり。
- **SSH**: 手元のパソコンから、ネットワーク越しに別のコンピューターを安全に操作する仕組み。
- **クレジット**: 利用量に応じて消費される、前払いの利用枠。
- **利用上限**: 一定期間に使える回数や量の上限。
