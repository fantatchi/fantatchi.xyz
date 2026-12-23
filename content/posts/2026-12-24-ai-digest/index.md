---
title: "AI アップデート日報 2026-12-24 - Codex の承認の確認を、既定で別の AI が引き受けるように"
date: 2026-12-24T05:47:00+09:00
draft: false
tags: ["ai-digest", "codex", "claude-code"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "模型づくりに集中する職人の横で、小さな丸いロボットが虫めがねを手に部品を渡しているイラスト"
---

## 今日の 3 行

- 開発者向けの Codex 0.180.0 で、条件に合うセッションでは、操作の承認を別の AI が審査する「自動レビュー」が既定になりました。
- Codex の作業が動いている途中でも、新しいセッションを始めたり、別のスレッドを再開したり、設定を開いたりできるようになりました。
- Claude・ChatGPT・Gemini のアプリには、前回の日報より後の新しい更新はありませんでした。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | Codex | 対象のセッションで、承認の自動レビューが既定に | 開発者 | ★★ |
| 2 | Codex | 作業の実行中にセッションの切り替えや設定ができる | 開発者 | ★★ |
| 3 | Codex | `codex exec` で考える深さなどを直接指定できる | 開発者 | ★★ |
| 4 | Codex | 長くかかる MCP の作業の進み具合が見える | 開発者 | ★★ |

## Codex: 承認の確認を、既定で別の AI が審査するように

### 何が変わったか

> Eligible `workspace-write` sessions now default to automatic approval review, while respecting explicit reviewer choices and managed policies.

（対象となる `workspace-write` のセッションでは、承認の自動レビューが既定になりました。審査役を明示的に選んでいる場合や、組織が管理するポリシーがある場合は、それに従います）

Codex は、OpenAI の開発者向け AI エージェント（指示を受けて自分で作業を進める AI）です。`workspace-write` は、作業フォルダの中への書き込みを許す設定を指します。

自動レビューでは、許可された範囲の外での操作など、承認が必要な操作の一部を、人の代わりに別の AI が審査します。公式ドキュメントには、審査役の AI も間違えることがあるため、範囲の制限は残し、慎重に扱うべき作業の結果は確かめるように書かれています。

**身近な例**: テストを頼んだら、足りない部品のダウンロードにネットワークの許可が必要になった、という場面です。これまで自分で答えていた確認を、審査役の AI が依頼の内容と照らして判断します。

**使える人・始め方**: 0.180.0 の変更の説明によると、審査役を設定しておらず、OpenAI の標準の接続先を使っていることなどが条件です。条件に合わなければ、これまでどおり自分で確認します。自分で確認したい場合は、`config.toml` に `approvals_reviewer = "user"` と書きます。対象プランや地域は、リリースノートに記載がありません。

なお、自動レビューの公式ドキュメントには、CLI では設定しない限り利用者に確認を求めると書かれています（2026-12-24 朝の時点）。リリースノートの内容と異なるため、更新後は手元の設定を確かめるのが確実です。

出典: https://github.com/openai/codex/releases/tag/rust-v0.180.0 / https://github.com/openai/codex/pull/68884 / https://learn.chatgpt.com/docs/sandboxing/auto-review / https://learn.chatgpt.com/docs/agent-approvals-security

## Codex: 作業の実行中でも、別のセッションや設定へ移れるように

### 何が変わったか

> Start a new session, resume a thread by name or ID, or open settings while a turn is running.

（ターンの実行中に、新しいセッションを始めたり、名前か ID でスレッドを再開したり、設定を開いたりできます）

ターンは、こちらの指示を受けて Codex が作業し、返答するまでの 1 回分のやり取りです。その終わりを待たずに、次の作業へ移れるようになりました。

**身近な例**: 時間のかかる修正を任せている間に、新しいセッションで別の質問をする場面です。

**使える人・始め方**: 新しいセッションは `/new` で始めます。変更の説明によると、一覧から選んで再開する `/resume` の画面は、ターンが終わるまで使えません。実行中に再開するときは、名前か ID を指定します。対象プランや地域は、リリースノートに記載がありません。

出典: https://github.com/openai/codex/releases/tag/rust-v0.180.0 / https://github.com/openai/codex/pull/68939

## 開発者向けのまとめ

- **Codex 0.180.0**: `codex exec` と `codex review` で、考える深さを `--effort` で指定できるようになりました。手元で動かす `codex exec` では、サービスの階層・承認の審査役・Web 検索・メモリの読み取りもコマンドから直接指定できます（[リリース](https://github.com/openai/codex/releases/tag/rust-v0.180.0)）
- **Codex 0.180.0**: 長くかかる MCP のタスクを完了まで追い、途中の進み具合をターミナルの画面と `codex exec` に表示するようになりました（[リリース](https://github.com/openai/codex/releases/tag/rust-v0.180.0)）
- **Codex 0.180.0**: 会話の履歴が一部しか読み込まれていないとき、`/export` の書き出しからメッセージが黙って抜け落ちる不具合が直りました（[リリース](https://github.com/openai/codex/releases/tag/rust-v0.180.0)）
- **Claude Code 2.1.357**: 不具合の修正と安定性の改善のみで、新機能の記載はありません（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）

## 今日は更新がなかったもの

- Claude（最新のリリースノートは 2026-12-22）
- ChatGPT（最新のリリースノートは 2026-12-22）
- Gemini（最新のリリースノートは 2026-12-15）
- Antigravity CLI（最新版は 1.5.30）

## 用語メモ

- **自動レビュー**（Codex）: 承認が必要な操作を、人の代わりに別の AI が審査するしくみ
- **`workspace-write`**: 作業フォルダの中への書き込みを許す、Codex の権限の設定
- **セッション・スレッド**: Codex との一続きの会話と作業
- **ターン**: 指示を出してから返答が終わるまでの 1 回分のやり取り
- **`codex exec`**: 対話の画面を開かずに、コマンド 1 つで Codex に作業させる方法
- **MCP**: AI と外部のツールやデータをつなぐための共通の決まり
