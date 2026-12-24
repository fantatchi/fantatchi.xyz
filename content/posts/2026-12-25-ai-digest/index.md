---
title: "AI アップデート日報 2026-12-25 - ChatGPT で、文章で頼むだけで作品に音を付けられるように"
date: 2026-12-25T05:48:00+09:00
draft: false
tags: ["ai-digest", "chatgpt", "codex", "claude-code"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "夜の部屋で、雨の降る森の小屋を再現した小さな紙の舞台に、人が効果音をつけているイラスト"
---

## 今日の 3 行

- ChatGPT の Work と Codex で、文章で頼むだけで、効果音・環境音・楽器だけの音楽・話し声を作り、作品に重ねられるようになりました。有料プラン向けに、Web とデスクトップで順次提供中です。
- 開発者向けの Claude Code 2.1.358 では、Windows の自動モードで、削除する対象がはっきり書かれていない `rm` の扱いが改善されました。
- Claude と Gemini のアプリには、前回の日報より後の新しい更新はありませんでした。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | ChatGPT・Codex | 文章で頼んで、作品に音を付けられる | 有料プランの利用者（Web・デスクトップ） | ★★ |
| 2 | Claude Code | 自動モードでの `rm` の扱いを改善 | Windows で Git Bash を使う開発者 | ★★ |

## ChatGPT: 文章で頼むだけで、作品に音を付けられるように

### 何が変わったか

> You can now use text prompts to generate and layer realistic sound effects, ambience, instrumental music, and speech in Codex and Work in ChatGPT. Add sound to an existing project or create something new.

（文章で指示して、本物らしい効果音・環境音・楽器だけの音楽・話し声を作り、重ねられるようになりました。Codex と、ChatGPT の Work で使えます。すでにある作品に音を足すことも、新しく作ることもできます）

動画・アニメーション・ゲームなどに付ける音を、言葉で説明するだけで作れる機能です。できた音が合わなければ、「雨の音を小さくして、雷を 2 秒遅らせて」のように頼んで直せます。

できないこともあります。公式のヘルプによると、単独の歌や歌詞、歌声は作れません。特定のアーティスト風の音楽や、声の複製にも対応していません。手持ちの音声ファイルを編集したり、手本として渡したりすることもできません。

**身近な例**: 自作の短いアニメーションに、「場面を通して静かな雨の音を入れて、ドアが開くときにきしむ音を付けて」と頼む場面です。

**使える人・始め方**: すべての有料プランが対象で、Web とデスクトップに世界中で順次提供されています。ChatGPT では、Work で高めの推論（higher reasoning）を有効にして使います。Instant では使えません。利用量の上限があり、API ではまだ使えません。

出典: https://help.openai.com/en/articles/6825453-chatgpt-release-notes / https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex

## 開発者向けのまとめ

- **Claude Code 2.1.358**: Windows の自動モードで、Git Bash の `rm` のうち `cd out && rm -rf *` のように削除の対象が明記されていないものを、確認を求めたり拒否したりする代わりに、チェックするようになりました（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）

## 今日は更新がなかったもの

- Claude（最新のリリースノートは 2026-12-22）
- Gemini（最新のリリースノートは 2026-12-15）
- Codex（最新版は 0.180.0。音の生成は ChatGPT のリリースノートに掲載）
- Antigravity CLI（最新版は 1.5.30）

## 用語メモ

- **Codex**: OpenAI の開発者向け AI エージェント（指示を受けて自分で作業を進める AI）
- **環境音**: 雨や風など、場面の背景で鳴り続ける音
- **推論**: AI が答える前に、順を追って考えること
- **API**: ほかのプログラムから AI の機能を呼び出すための窓口
- **自動モード**: Claude Code が、確認なしで進めてよい操作かを自動で判断しながら作業するモード
- **`rm`**: ファイルやフォルダを削除するコマンド
- **Git Bash**: Windows で Linux 風のコマンドを使えるようにするソフト
