---
title: "AI アップデート日報 2026-12-22 - Claude に新しいモデル Opus 5.6・Sonnet 5.6、無料プランでも Sonnet 5.6 が使える"
date: 2026-12-22T05:48:10+09:00
draft: false
tags: ["ai-digest", "claude", "claude-code", "antigravity"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "明るい書斎でノートパソコンに向かう人のそばに光の球の助手が浮かび、書類や図面を一緒に整理しているイラスト"
---

## 今日の 3 行

- Claude に新しいモデル「Claude Opus 5.6」と「Claude Sonnet 5.6」が登場しました。有料プランでは両方を、無料プランでは Sonnet 5.6 を Claude のアプリで使えます。
- 作りたい物を言葉で伝えると、Claude が 3D モデルを設計する「Claude 3D Builds」がベータ版（試験提供）で始まりました（Pro・Max・Ultra プラン）。
- 対象の有料プランでは、12 月 21 日から 1 月 3 日まで、Claude の利用上限が最大 2 倍になります。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | Claude | 新モデル Opus 5.6・Sonnet 5.6 の提供開始 | 無料プランを含む利用者（無料は Sonnet 5.6 のみ） | ★★★ |
| 2 | Claude | 言葉や写真から 3D モデルを設計する 3D Builds（ベータ） | Pro・Max・Ultra プラン | ★★ |
| 3 | Claude | 年末年始に利用上限が最大 2 倍 | 対象の有料プラン | ★★ |
| 4 | Claude Code | 既定のモデルが Opus 5.6・Sonnet 5.6 に | 開発者 | ★★ |
| 5 | Antigravity | Android・iOS のアプリが登場 | 開発者（欧州経済領域・英国・スイス以外） | ★★ |
| 6 | Claude（API） | 5.6 のモデルで構造化出力などの動きが変わる | API を使う開発者 | ★ |

## Claude: 新しいモデル Opus 5.6・Sonnet 5.6 が使えるように

### 何が変わったか

> Claude Opus 5.6 and Claude Sonnet 5.6, smarter models for everyday coding and professional work, are now available.

（日々のプログラミングや仕事向けの、より賢いモデル Claude Opus 5.6 と Claude Sonnet 5.6 が使えるようになりました）

> You can use both in the Claude apps and Claude Code on paid plans, and Sonnet 5.6 in the Claude apps on the Free plan.

（有料プランでは Claude のアプリと Claude Code で両方を、無料プランでは Claude のアプリで Sonnet 5.6 を使えます）

モデルとは、Claude の頭脳にあたる部分です。今回は上位の Opus と、標準の Sonnet がそろって新しくなりました。Anthropic の発表では、Sonnet 5.6 は無料プランの新しい既定のモデルになり、Opus 5.6 は前の Opus 5.5 と同じ価格で提供されます。

> We’ve made it the new default model on our Free plan on claude.ai.

（claude.ai の無料プランで、Sonnet 5.6 を新しい既定のモデルにしました）

**身近な例**: いつもどおり Claude に文章の下書きや資料の整理を頼むだけで、新しいモデルが答えるようになります。

**使える人・始め方**: 有料プランでは Claude のアプリと Claude Code で両方、無料プランでは Claude のアプリで Sonnet 5.6 が使えます。Enterprise プランでは最初は無効になっていて、組織のオーナーが設定の Models ページから有効にします。

出典: https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6 / https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6

## Claude: 作りたい物を伝えると 3D モデルを設計する「3D Builds」（ベータ）

### 何が変わったか

> Describe an object you want to make, and Claude designs a 3D model you can refine, test, and build.

（作りたい物を説明すると、Claude が 3D モデルを設計します。そのモデルを手直しし、試し、実際に作れます）

> Export STL or 3MF files for 3D printing, or a STEP file for other CAD software.

（3D プリント用の STL・3MF ファイル、またはほかの CAD ソフト用の STEP ファイルとして書き出せます）

文章・写真・手描きのスケッチ・CAD ファイルを出発点に、Claude が立体の設計図を作ります。シミュレーションで動きを確かめたり、どこが曲がったり壊れたりしそうかの目安を見たりもできます。公式ページは、これは見積もりなので、重さを支える物や安全にかかわる物は実物でも試すよう注意しています。

**身近な例**: 机の上のケーブルをまとめる小さなフックがほしいとき、形を言葉で伝えて設計してもらい、3D プリンターで印刷する場面です。

**使える人・始め方**: 公式ページによると、Pro・Max・Ultra プランで、ウェブ・デスクトップアプリ・iOS・Android でベータとして使えます。チャットで Claude に 3D Builds を使うよう頼むか、サイドバーの Your library または Artifacts で + を選び、3D Builds を選びます。

出典: https://claude.com/changelog/design-3d-parts-in-claude

## Claude: 年末年始は利用上限が最大 2 倍に

### 何が変わったか

> For the holidays, we’re increasing usage limits up to 2x for customers on eligible paid plans from December 21 to January 3.

（年末年始の期間として、12 月 21 日から 1 月 3 日まで、対象の有料プランの利用者の利用上限を最大 2 倍に引き上げます）

Claude の有料プランには、一定の時間に使える量の上限があります。新しいモデルの登場に合わせて、期間限定でこの上限が最大 2 倍に引き上げられます。

**身近な例**: 年末に長い資料の見直しや年賀状の文面づくりをまとめて頼んでも、上限に届きにくくなります。

**使える人・始め方**: 公式ページの本文では「対象の有料プラン（eligible paid plans）」とされています。今回確認できた原文には対象プランの一覧がないため、詳しくは出典のページを確認してください。

出典: https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6

## 開発者向けのまとめ

- **Claude Code 2.1.354**: Opus 5.6（`claude-opus-5-6`）と Sonnet 5.6（`claude-sonnet-5-6`）を追加し、多くのプランと提供元で既定のモデルになりました。どちらも 100 万トークンの文脈を扱え、料金は 100 万トークンあたり Opus 5.6 が入力 $4・出力 $20、Sonnet 5.6 が入力 $2・出力 $10 です。5.6 では推論の度合い（effort）が medium から始まり、5.5 で保存した設定は引き継がれません（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.354**: `Shift+Up/Down` で推論の度合いを切り替えられるようになりました。対応するコネクタへのローカルファイルの送信と、コネクタが提供するファイルの保存にも対応しました（ターミナル・VS Code・デスクトップアプリ。`-p` は対象外）。`/goal` は 8,000 文字まで受け付けます（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude（API）**: Opus 5.6・Sonnet 5.6 では、構造化出力がスキーマとの一致を保証しなくなりました。両モデルとも思考の要約はストリーミングされず一度に届き、Sonnet 5.6 は思考（thinking）が常に有効です。Opus 5.6 は既定でデータ保持が必要で、データを保持しない契約（ZDR）の組織は切り替え前に対象かを確かめるよう案内されています（[changelog](https://claude.com/changelog)）
- **Antigravity**: Android・iOS のアプリが登場しました。個人の Google アカウントか対象の Google Workspace アカウントでサインインでき、欧州経済領域・英国・スイス以外の、Antigravity の提供地域で使えます。Gemini Enterprise のアカウントは対象外です（[ブログ](https://antigravity.google/blog/antigravity-mobile)）

## 今日は更新がなかったもの

- ChatGPT（最新のリリースノートは 2026-12-18）
- Gemini（最新のリリースノートは 2026-12-15）
- Codex（最新版は 0.179.0）
- Antigravity CLI（最新版は 1.5.30）

## 用語メモ

- **モデル**: AI の頭脳にあたる部分。新しいモデルほど賢く答えられることが多い
- **ベータ版**: 正式提供の前に、試験的に使えるようにした版
- **3D モデル**: コンピューターの中で作る立体の設計データ
- **CAD**: 部品や建物などをコンピューターで設計するためのソフト
- **トークン**: AI が文章を数える単位。料金や扱える量はこの数で決まる
- **effort（推論の度合い）**: 答える前にどれだけ考えるかの設定
- **コネクタ**: Claude をほかのサービスにつなぐ仕組み
- **構造化出力**: 決めた形式（スキーマ）どおりのデータで答えを返させる機能
