---
title: "AI アップデート日報 2026-12-09 - Gemini の画像生成が Nano Banana 3 に。写真の一部だけを選んで直せるように"
date: 2026-12-09T06:00:00+09:00
draft: false
tags: ["ai-digest", "gemini", "chatgpt", "claude", "claude-code", "antigravity"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "リビングのソファでスマートフォンの写真を指先で整えている人のイラスト"
---

## 今日の 3 行

- Google が新しい画像モデル「Nano Banana 3」を発表し、Gemini アプリと Google 検索で順次使えるようになりました。画像の中の物を 1 つ選んで、ほかを変えずにその部分だけ直せます。
- ChatGPT に、不動産仲介の担当者向けのプラグイン「Real Estate Agent」が加わりました（Plus・Pro などの有料プラン）。
- Claude に、会計ソフト QuickBooks を操作できるプラグインが加わりました（米国の全プラン）。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | Gemini・Google 検索 | 新しい画像モデル Nano Banana 3。物を選んで部分的に編集 | 18 歳以上の Gemini 利用者（上限はプランで異なる）、ログインした 18 歳以上の検索利用者 | ★★★ |
| 2 | ChatGPT | 不動産仲介向けプラグイン「Real Estate Agent」 | Plus・Pro・Business（Standard / Premium）の利用者（ウェブ・デスクトップ） | ★★★ |
| 3 | Claude | 会計ソフト QuickBooks のプラグイン | 米国の全プランの利用者（ウェブ・デスクトップ） | ★★ |
| 4 | ChatGPT | 「dot」に専用のメールアドレスを持たせ、メールで仕事を頼める | Pro・Business（順次提供）。Enterprise はプレビュー中で既定はオフ | ★★ |
| 5 | Claude | Slack で Claude に仕事を頼む「Claude Tag」が正式提供に | Team・Enterprise プラン | ★★ |
| 6 | Claude | Claude Tag が GitHub のリポジトリを読み取り専用で参照できるように | Team・Enterprise プラン（管理者が設定） | ★★ |
| 7 | Claude | 追加したものを 1 か所で見られる「Plugins」ページ | Enterprise プラン | ★ |

## Gemini・Google 検索: 画像の一部だけを選んで直せる「Nano Banana 3」

### 何が変わったか

> Today we’re introducing Nano Banana 3 — our best image model yet, built to give people more precision and control

（本日、Nano Banana 3 を発表します。より細かく、思いどおりに操作できるよう作った、これまでで最高の画像モデルです。）

> Nano Banana 3 is our best and most precise image model yet. Pick out any object in an image and edit it while the rest of the scene stays intact.

（Nano Banana 3 は、これまででもっとも優れ、もっとも精密な画像モデルです。画像の中の好きな物を選び、ほかの部分はそのままにして、その物だけを編集できます。）

Nano Banana は、Google の AI が文章の指示から画像を作ったり、手持ちの写真を直したりするときに使う画像モデル（画像を作る AI の本体）です。
今回の版では、画像の中の物を 1 つ選んで、背景などを崩さずにそこだけ直せるようになりました。
発表では、背景を透明にした画像（ステッカーやアイコンに使える）を作れること、何度かやりとりしながら少しずつ仕上げても絵柄がぶれにくいことも挙げています。

Gemini アプリでは、画像を作る画面も作り直されました。

> Upload a few reference images or save your favorite colors and fonts in Gemini to build a custom style

（参考画像を数枚アップロードするか、好きな色やフォントを Gemini に保存して、自分用のスタイルを作れます。）

> Then @mention it using tags like @stylename or @mybrand and Gemini applies that look across any type of image you want to create or edit

（そのスタイルを @stylename や @mybrand のようなタグで呼び出すと、作る画像・直す画像のどれにも、その見た目を当てはめます。）

**身近な例**: 家族写真の背景に写り込んだ通行人だけを選んで消し、ほかの部分は元のまま残す。お店のチラシ用に、いつもの色とフォントを「スタイル」として保存しておき、新しい画像にも同じ雰囲気を出す。

**使える人・始め方**: Gemini アプリの発表では、18 歳以上のすべての Gemini 利用者が使え、使える量はプランによって異なると書かれています。

> All Gemini users 18 and older have access to Nano Banana 3, though limits vary depending on your subscription.

（18 歳以上のすべての Gemini 利用者が Nano Banana 3 を使えます。ただし上限は契約によって異なります。）

一度に作れる画像は 4 枚まで、Google AI Pro と Ultra の契約者は 10 枚までです。新しい画像の画面は、Gemini で今日から順次提供されています。
Google 検索でも今日から世界で順次提供が始まり、検索窓で画像を作るよう頼むか、検索窓の「+」から画像をアップロードして編集できます。対象は、AI モードに対応した地域・言語で、ログインしている 18 歳以上の利用者です。

> To get started, simply ask Search to create an image.

（始めるには、検索に画像を作るよう頼むだけです。）

このほか、Google AI Pro・Ultra・AI Pro for Education の契約者は Google Docs・Slides・Drive などでも使えると書かれています。日本で今日から使えるかどうかは、公式ページに記載がありません（発表は「rolling out globally」＝世界で順次提供）。

出典: https://blog.google/innovation-and-ai/products/gemini-app/nano-banana-3-gemini-app/ （モデルの発表: https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/ 、Google 検索: https://blog.google/products-and-platforms/products/search/nano-banana-3-search/ ）

## ChatGPT: 不動産仲介の担当者向けプラグイン「Real Estate Agent」

### 何が変わったか

> The Real Estate Agent plugin helps residential real estate agents prepare listing and marketing materials, compare properties, organize deal deadlines, and draft client follow-ups.

（Real Estate Agent プラグインは、住宅の不動産仲介の担当者が、物件の掲載資料や販促資料を用意し、物件を比べ、取引の期限を整理し、顧客へのフォローの文面を下書きするのを手伝います。）

プラグインは、ChatGPT に特定の仕事向けの機能を追加する仕組みです。
今回のプラグインは、住宅の不動産仲介の担当者が日々行う、資料づくり・物件の比較・期限の管理・連絡文の下書きをまとめて手伝うものです。

**身近な例**: 担当している 3 件の物件の条件を並べて比べ、内見に来たお客さまへのお礼と次の提案のメールを下書きしてもらう。

**使える人・始め方**: リリースノートでは、ウェブとデスクトップの ChatGPT Plus・Pro、ChatGPT Business の Standard と Premium で使えると書かれています。

> Available on web and desktop for ChatGPT Plus, Pro, and ChatGPT Business Standard and Premium.

（ウェブとデスクトップで、ChatGPT Plus・Pro と ChatGPT Business の Standard・Premium で利用できます。）

一部の作業には別のアプリとの接続が必要だったり、アカウントで使えるツールによって変わったりするとも書かれています。対象の地域は、公式ページに記載がありません。プラグインの一覧は https://chatgpt.com/plugins?category=real-estate にあります。

出典: https://help.openai.com/en/articles/6825453-chatgpt-release-notes

## Claude: 会計ソフト QuickBooks を操作できるプラグイン

### 何が変わったか

> You can now add Intuit QuickBooks in Claude, a plugin for categorizing transactions, reconciling accounts, and managing bills in QuickBooks.

（Claude に Intuit QuickBooks を追加できるようになりました。QuickBooks で取引を分類し、口座の照合を行い、請求書を管理するためのプラグインです。）

QuickBooks は Intuit の会計ソフトです。
このプラグインを追加すると、Claude との会話から、QuickBooks での取引の分類、口座の照合（記録どうしにずれが無いかの確認）、請求書の管理ができます。

**身近な例**: 月末に、まだ分類していない取引をまとめて仕分けてもらい、銀行の明細と帳簿が合っているかを確認してもらう。

**使える人・始め方**: 米国の全プランで、ウェブとデスクトップから使えると書かれています。

> It's available on all plans in the US, on web and desktop.

（米国のすべてのプランで、ウェブとデスクトップで利用できます。）

> To start, go to **Plugins**, search for QuickBooks, select **Intuit QuickBooks**, and click **Add**.

（始めるには、**Plugins** を開いて QuickBooks を検索し、**Intuit QuickBooks** を選んで **Add** を押します。）

日本からは使えるとは書かれていません（記載は米国のみ）。

出典: https://claude.com/changelog/intuit-quickbooks-in-claude

## その他の一般向けの更新

- **ChatGPT**: ChatGPT の中で会話の合間も仕事を続けるアシスタント「dot」に専用のメールアドレスを持たせ、メールを転送したり CC に入れたりして仕事を頼めるようになりました。Pro と Business から順次提供し、Plus はその後です（[リリースノート](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)、[案内](https://help.openai.com/articles/20001732)）
- **Claude**: Slack のチャンネルで `@Claude` と呼びかけて仕事を頼める「Claude Tag」が、公開ベータを終えて Team・Enterprise プランで正式提供になりました（[changelog](https://claude.com/changelog/claude-tag-in-slack-is-generally-available)）
- **Claude**: Team・Enterprise プランの管理者が設定すると、Slack から Claude Tag に GitHub のリポジトリについて質問できるようになりました。アクセスは読み取り専用です（[changelog](https://claude.com/changelog/claude-tag-read-only-github-access)）
- **Claude**: Enterprise プランで、Claude に追加したものを 1 つのページにまとめた「Plugins」ページが使えるようになりました。自社のプラグインが先頭に並びます（[changelog](https://claude.com/changelog/plugins-page-on-enterprise-plans)）

## 開発者向けのまとめ

- **Gemini API・Antigravity**: Nano Banana 3 が、Gemini API の有料枠と、有料の API キーを使う Google AI Studio で使えるようになりました。Google Antigravity でも順次提供されています。API では SVG 形式での出力も頼めます（[Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/)、[Antigravity](https://antigravity.google/blog/nano-banana-3)）
- **Claude Code 2.1.339**: Anthropic に直接（またはゲートウェイ経由で）つなぐセッションで、オートモードに組み込まれた安全チェックが終了することを知らせる警告が出るようになりました。ツールの入力を書き換えるフックに何が変わるかの警告も出ます（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.339**: プラグインを新しく入れると、開いているセッションが自動で読み込むようになりました。`/reload-plugins` を待つ必要がありません（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.339**: Claude からの選択式の質問で、どの選択肢にも自分の言葉で書き込んで答えられるようになりました（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）

## 今日は更新がなかったもの

- Gemini アプリ（最新のリリースノートは 2026-11-17）
- Codex（最新は 0.174.0）
- Antigravity CLI（最新は 1.5.16）

## 用語メモ

- **画像モデル**: 文章の指示から画像を作ったり、画像を直したりする AI の本体。
- **透明な背景**: 画像の背景が抜けていて、ほかの画像や資料に重ねても四角い背景が出ないこと。
- **プラグイン**: AI に特定の仕事向けの機能をあとから追加する仕組み。
- **照合**: 2 つの記録を突き合わせ、ずれが無いかを確かめること。
- **公開ベータ**: 正式提供の前に、誰でも試せる段階。
- **読み取り専用**: 中身を見ることはできるが、書き換えはできない状態。
- **オートモード**: Claude Code で、操作のたびに許可を求めず、安全チェックを通して作業を進めるモード。
- **フック**: 特定のタイミングで自動的に実行される、利用者が設定した処理。
- **ゲートウェイ**: 利用者と AI サービスの間に入って通信を中継する仕組み。
