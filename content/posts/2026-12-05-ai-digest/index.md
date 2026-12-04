---
title: "AI アップデート日報 2026-12-05 - ChatGPT が米国で税金の準備を手伝うように"
date: 2026-12-05T06:00:00+09:00
draft: false
tags: ["ai-digest", "chatgpt", "claude", "claude-code", "codex"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "ダイニングテーブルに書類を並べ、ノートパソコンを見ながらお金の整理をしている人のイラスト"
---

## 今日の 3 行

- ChatGPT で、税金の申告に向けて情報を集めて整理する「Tax Checkup」が、米国の利用者に順次提供されています（無料プランを含む）。
- ChatGPT で、プラグインの中身（スキルの指示や参照ファイル）を会話を始めずに直接編集できるようになりました。
- Claude Code で、`/plugin install` に git のアドレスを渡してプラグインを入れ、そのまま使えるようになりました。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | ChatGPT | 税金の準備を手伝う Tax Checkup | 米国の Free・Go・Plus・Pro の対象者（順次提供） | ★★ |
| 2 | ChatGPT | プラグインを直接編集できる | プラグインの編集権限がある人 | ★★ |
| 3 | Claude | 組織の仕組みでアップロードされたファイルを検査できる（ベータ） | Claude Enterprise の組織 | ★ |
| 4 | Claude Code | git のアドレスからプラグインを入れられる | 開発者 | - |
| 5 | Codex | 端末から Cloud のチャットを始められる | 開発者 | - |

## ChatGPT: 税金の申告に向けた準備を手伝う「Tax Checkup」

### 何が変わったか

> Tax Checkup helps you gather and organize information to prepare for tax season. It estimates what you may owe or get back and explores tax breaks that may apply to you.

（Tax Checkup は、確定申告の時期に備えて情報を集めて整理するのを手伝います。納める額や戻ってくる額の見込みを出し、当てはまりそうな税の優遇措置を調べます。）

ChatGPT の会話の中で、税金の申告に向けた下準備を手伝ってもらえる機能です。
必要な情報の整理に加えて、追加で納める額や還付される額の見込みを出し、使えそうな控除などの優遇措置を探します。
提供先は米国の利用者で、日本の税金に対応するかどうかは公式ページに記載がありません。

**身近な例**: 年末に、1 年分の収入や支出のメモを渡して、申告までに何をそろえればよいか一緒に整理する。

**使える人・始め方**: 公式ページには次のように書かれています。

> Tax Checkup is rolling out in Chat to eligible Free, Go, Plus, and Pro users in the U.S.

（Tax Checkup は、米国の対象となる Free・Go・Plus・Pro の利用者に、Chat で順次提供されています。）

「対象となる（eligible）」の条件は、このリリースノートには書かれていません。

出典: https://help.openai.com/en/articles/6825453-chatgpt-release-notes （関連する案内「Finances in ChatGPT」: https://help.openai.com/articles/20001222 ）

## ChatGPT: プラグインの中身を会話なしで直接編集できる

### 何が変わったか

> You can now edit a plugin directly in ChatGPT without starting a conversation, if you have plugin edit permissions. For example, you can open a skill and update a single instruction or correct a detail in a reference file.

（プラグインの編集権限があれば、会話を始めずに ChatGPT の中でプラグインを直接編集できるようになりました。たとえば、スキルを開いて指示を 1 つだけ書き換えたり、参照ファイルの細かい誤りを直したりできます。）

プラグインは、ChatGPT に特定の作業の手順や資料をまとめて覚えさせる追加機能です。
これまでより手軽に、中の指示や資料の一部だけを直せるようになりました。

**身近な例**: 社内の書式に合わせて文章を整えるプラグインで、変わった部署名を 1 か所だけ書き換える。

**使える人・始め方**: プラグインの編集権限がある人が対象です。対象プランや地域は公式ページに記載がありません。

出典: https://help.openai.com/en/articles/6825453-chatgpt-release-notes （プラグインの案内: https://help.openai.com/en/articles/20001256-plugins-in-chatgpt ）

## Claude: 組織の仕組みで、アップロードされたファイルを保存前に検査できる（ベータ）

### 何が変わったか

> File checks, now in beta for Inference hooks, let your organization's endpoint deny covered file uploads

（Inference hooks でベータ提供が始まったファイルチェックを使うと、組織のエンドポイントが対象のファイルのアップロードを拒否できます。）

Inference hooks は、Claude とのやりとりを組織側の仕組み（エンドポイント）に渡して確認させる機能です。
今回、claude.ai のチャットとクラシックプロジェクトにアップロードされたファイルも、Claude が保存する前に検査できるようになりました。
公式ページによると、ファイルの情報、Microsoft の機密ラベル、ファイルの内容をもとに、許可するか拒否するかを決められます。

**身近な例**: 社外秘のラベルが付いた資料を社員がうっかり Claude に渡そうとしたとき、会社の仕組みが受け付けを止める。

**使える人・始め方**: 公式ページには次のように書かれています。

> File checks are in beta on Claude Enterprise and off by default.

（ファイルチェックは Claude Enterprise でベータ提供されており、既定ではオフです。）

組織のオーナーが、組織の設定の「Data and privacy」→「Inference hooks」で「Check files」をオンにします。

出典: https://claude.com/changelog/inference-hooks-check-uploaded-files （説明書: https://platform.claude.com/docs/en/manage-claude/inference-hooks-file-checks ）

## 開発者向けのまとめ

- **Claude Code 2.1.337**: 端末の `/plugin install` に `git@`・`https://`・`owner/repo` 形式のアドレスを入力して、プラグインを入れてすぐ使えるようになりました（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.337**: Desktop・クラウド・Remote Control のセッションで、実行中のスキルを「Run in background」で裏に回せるようになりました（サードパーティのプロバイダーは対象外。frontmatter に `background: false` と書くと会話の中に残ります）（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.337**: 別の端末の `claude plugin install` や SessionStart フックで入れたプラグインを、開いているセッションが `/reload-plugins` なしで読み込めるようになりました（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Codex 0.174.0**: `codex --cloud` で Cloud のチャットを始め、`codex resume --cloud` で開き直せるようになりました。`--env <ENV_ID>` で環境を選べます（[リリース](https://github.com/openai/codex/releases/tag/rust-v0.174.0)）
- **Codex 0.174.0**: Agent Command Center で、手元のタスクとつないだ Cloud のタスクをまとめて一覧できるようになりました（[リリース](https://github.com/openai/codex/releases/tag/rust-v0.174.0)）
- **Codex 0.174.0**: `/status` が、使用量・レート制限・今のチャットで確定した権限をタブで見せる表示になりました（[リリース](https://github.com/openai/codex/releases/tag/rust-v0.174.0)）

## 今日は更新がなかったもの

- Gemini アプリ（最新のリリースノートは 2026-11-17）
- Antigravity CLI（最新は 1.5.16）

## 用語メモ

- **プラグイン**: AI に特定の作業の手順・資料・ツールをまとめて追加する仕組み。
- **スキル**: AI に特定の作業のやり方を教えるための、指示と参照ファイルのまとまり。
- **Inference hooks**（Claude）: Claude とのやりとりを、組織が用意した仕組みに渡して確認・制限させる機能。
- **エンドポイント**: 依頼を受け付けて処理する、ネットワーク上の窓口。
- **機密ラベル**（Microsoft）: 会社のファイルやメールに付ける「社外秘」などの区分の印。
- **フック**: AI がツールを使う前後などに、決めておいた処理を自動で実行させる仕組み。
- **レート制限**: 一定時間内に使える回数や量の上限。
- **ベータ**: 正式提供の前に試せる段階。仕様が変わることがある。
