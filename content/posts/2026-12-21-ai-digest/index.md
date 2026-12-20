---
title: "AI アップデート日報 2026-12-21 - Claude Code の全画面表示で、キーボードだけで文字を選び、リンクを開けるように"
date: 2026-12-21T05:47:04+09:00
draft: false
tags: ["ai-digest", "claude", "claude-code"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "机に向かい、キーボードだけで画面の文章を選んでいる人のイラスト"
---

## 今日の 3 行

- 一般向けの Claude・ChatGPT・Gemini のアプリには、前回以降の新しい更新がありませんでした。
- Claude Code の全画面表示で、マウスを使わずにキーボードで文字を選んだり、リンクを開いたりできるようになりました。
- VS Code 版の Claude Code で、要約（コンパクト化）された会話を開き直したときに、前の発言を表示し直せるようになりました。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | Claude Code | 全画面表示でキーボードから文字選択・リンクを開く | 開発者 | ★★ |
| 2 | Claude Code | VS Code で要約済みの会話の古い発言を表示し直す | VS Code で使う開発者 | ★★ |
| 3 | Claude Code | `/code-review --stack` で積み重ねたブランチをまとめてレビュー | 開発者 | ★★ |
| 4 | Claude Code | `/diff` がリポジトリごとのタブ表示に | 複数のリポジトリを扱う開発者 | ★ |
| 5 | Claude Code | 自社の LLM ゲートウェイ経由でも会社のアカウントでサインイン | 管理者 | ★ |

一般向けのアプリの更新はなかったため、今日は開発者向けの上位 2 件を詳しく紹介します。出典はいずれも、Claude の更新履歴に 12 月 19 日付で載った「Also shipped this week: December 14–18」（12 月 14〜18 日の週に出たもののまとめ）です。

## Claude Code: 全画面表示で、キーボードだけで文字を選び、リンクを開ける

### 何が変わったか

> In Claude Code's fullscreen mode, press `Shift+Left` at an empty prompt to get a cursor you can select text from

（Claude Code の全画面モードでは、空の入力欄で `Shift+Left` を押すと、文字を選べるカーソルが出ます）

> press `Ctrl+]` to open the link under it.

（`Ctrl+]` を押すと、カーソルの下にあるリンクを開きます）

Claude Code は、ターミナル（文字だけで操作する画面）で動く開発者向けの AI です。全画面モードで、キーボードだけでカーソルを動かして文字を選べるようになりました。カーソルを置いたリンクも、キーボードから開けます。

**身近な例**: Claude が返した説明の中にあるエラーメッセージの一部や URL を、手をキーボードから離さずに選んだり開いたりする場面です。

**使える人・始め方**: 全画面モードの空の入力欄で `Shift+Left` を押します。対象プランは公式ページに記載がありません。

出典: https://claude.com/changelog/also-shipped-december-14-2026

## Claude Code: VS Code で、要約された会話の前の発言を表示し直せる

### 何が変わったか

> you can now bring back earlier messages with **Show older messages** when you reopen a compacted session

（コンパクト化された会話を開き直したとき、**Show older messages** で前の発言を表示し直せるようになりました）

Claude Code は会話が長くなると、それまでのやり取りを要約して短くします（コンパクト化）。VS Code 版では、こうして要約された会話を後から開き直したときに、前の発言を画面に呼び戻せるようになりました。公式ページによると、とても長い会話でも使えます。

**身近な例**: 昨日の長い作業の続きを始めるときに、最初のほうで Claude と決めた方針を見返す場面です。

**使える人・始め方**: VS Code 版の Claude Code で、コンパクト化された会話を開き直し、**Show older messages** を選びます。対象プランは公式ページに記載がありません。

出典: https://claude.com/changelog/also-shipped-december-14-2026

## 開発者向けのまとめ

- **Claude Code**: `/code-review --stack` で、ブランチと、その下に積み重ねたブランチをまとめてレビューできます。指摘はブランチごとに分かれ、`--comment` を付けると各ブランチのプルリクエストに書き込まれます（[changelog](https://claude.com/changelog/also-shipped-december-14-2026)）
- **Claude Code**: `/diff` が、セッションで扱うリポジトリごと（`/add-dir` で加えたものを含む）のタブ表示になりました（[changelog](https://claude.com/changelog/also-shipped-december-14-2026)）
- **Claude Code（管理者向け）**: 自社の LLM ゲートウェイ経由で Claude Code を使う組織で、端末管理から会社のサインインを設定し、利用者が自社の ID プロバイダーでサインインできるようになりました。`apiKeyHelper` のスクリプトは不要です（[changelog](https://claude.com/changelog/also-shipped-december-14-2026)）

## 今日は更新がなかったもの

- ChatGPT（最新のリリースノートは 2026-12-18）
- Gemini（最新のリリースノートは 2026-12-15）
- Claude Code の changelog（最新版は 2.1.353）
- Codex（最新版は 0.179.0）
- Antigravity CLI（最新版は 1.5.30）

## 用語メモ

- **ターミナル**: 文字を打ち込んでパソコンを操作する画面
- **コンパクト化**: 長くなった会話を Claude Code が要約して短くすること
- **ブランチ**: プログラムの変更を、本体とは別の流れで進めるための枝分かれ
- **LLM ゲートウェイ**: 組織が AI モデルへの接続をまとめて管理するための中継の仕組み
- **ID プロバイダー**: 会社のアカウントでのサインインをまとめて受け持つサービス
