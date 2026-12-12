---
title: "AI アップデート日報 2026-12-13 - Codex の既定のモデルが GPT-6.3 Astra に"
date: 2026-12-13T06:00:00+09:00
draft: false
tags: ["ai-digest", "codex"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "作業机でノートパソコンの横に置いた道具箱から、新しい道具を手に取っている人のイラスト"
---

## 今日の 3 行

- 今日は Claude・ChatGPT・Gemini のアプリ（一般向け）に新しい更新はありませんでした。
- Codex 0.177.3 で、同梱のモデル一覧の既定のモデルが GPT-6.3 Astra になりました。
- 同じ版で、GPT-6.3 Astra が Amazon Bedrock と Google Vertex AI でも使えると書かれています。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | Codex | 既定のモデルが GPT-6.3 Astra に | 開発者 | ★★ |

## Codex: 既定のモデルが GPT-6.3 Astra に

### 何が変わったか

> GPT-6.3 Astra is now the default model in the bundled catalog and is available on Amazon Bedrock and Google Vertex AI.

（GPT-6.3 Astra が同梱のカタログの既定のモデルになり、Amazon Bedrock と Google Vertex AI で利用できるようになりました。）

Codex は、OpenAI の開発者向けの AI ツールです。
0.177.3 では、Codex に同梱されているモデル（AI の中身にあたる部分）の一覧で、特に指定しないときに使われるモデルが、昨日の日報で紹介した GPT-6.3 Astra になりました。
同じ版では、Amazon Bedrock と Google Vertex AI で対応していない設定項目を表示しないようにする修正も入っています。

> Hide unsupported Persistent reasoning options on Bedrock and Vertex AI, and Fast mode on Vertex AI.

（Bedrock と Vertex AI では対応していない Persistent reasoning の選択肢を、Vertex AI では Fast モードを表示しないようにしました。）

**身近な例**: いつも使っている道具箱の、いちばん手前に入っている標準の道具が新しいものに入れ替わったようなものです。何も選ばずに使い始めると、新しい道具が使われます。

**使える人・始め方**: Codex を 0.177.3 に更新した人が対象です。対象プランや地域は公式ページに記載がありません。

出典: https://github.com/openai/codex/releases/tag/rust-v0.177.3

## 開発者向けのまとめ

- **Codex 0.177.3**: 同梱のモデル一覧の既定のモデルが GPT-6.3 Astra になり、Amazon Bedrock と Google Vertex AI でも使えると書かれています。Bedrock・Vertex AI では対応していない Persistent reasoning の選択肢が、Vertex AI では Fast モードが表示されなくなりました（[リリース](https://github.com/openai/codex/releases/tag/rust-v0.177.3)）

## 今日は更新がなかったもの

- Claude アプリ（最新のリリースノートは 2026-12-11）
- ChatGPT（最新のリリースノートは 2026-12-11）
- Gemini アプリ（最新のリリースノートは 2026-11-17）
- Claude Code（最新は 2.1.346）
- Antigravity CLI（最新は 1.5.16）

## 用語メモ

- **モデル**: AI の中身にあたる部分。新しいモデルになると、できることや答えの質が変わる。
- **既定のモデル**: 利用者が特に選ばなかったときに使われるモデル。
- **Amazon Bedrock・Google Vertex AI**: Amazon と Google のクラウドで、さまざまな AI モデルを呼び出して使えるサービス。
