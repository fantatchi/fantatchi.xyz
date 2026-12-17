---
title: "AI アップデート日報 2026-12-18 - 話すだけで、ほかのアプリに Claude が文章を入力してくれるように"
date: 2026-12-18T05:47:45+09:00
draft: false
tags: ["ai-digest", "claude", "claude-code", "antigravity"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "机に向かった人がパソコンに話しかけ、画面の文書に文章が入っていくイラスト"
---

## 今日の 3 行

- Claude のデスクトップアプリに「クイックライト」（ベータ）が加わり、話した内容をほかのアプリのカーソルの位置に Claude が入力できるようになりました。無料プランも対象です。
- Outlook で使える Claude for Outlook が、すべての有料プランで正式提供になりました。
- 開発者向けには、Claude Code 2.1.352 で、積み重ねたブランチをまとめてレビューする `/code-review --stack` が加わりました。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | Claude | 話した内容をほかのアプリへ入力するクイックライト（ベータ） | Free・Pro・Max・Ultra のデスクトップアプリ利用者 | ★★★ |
| 2 | Claude | Claude for Outlook が正式提供 | すべての有料プラン | ★★★ |
| 3 | Claude | 組織での Claude の使われ方をチャットで尋ねる Smart Reports MCP（ベータ） | Enterprise の管理者 | ★ |
| 4 | Claude Code | 積み重ねたブランチをまとめてレビューする `/code-review --stack` | 開発者 | ★★ |
| 5 | Antigravity CLI | 複数のエージェントを 1 画面で見る Agent View | 開発者 | ★★ |
| 6 | Claude Code | MCP ツールの引数ごとに拒否・確認のルールを設定 | 開発者 | ★★ |
| 7 | Claude Platform | 自社製品の利用者にデータを保持しない設定を提供（ベータ） | Claude で製品を作る企業 | ★ |

## Claude: 話すだけで、ほかのアプリに文章を入力できるように

### 何が変わったか

> In Claude Desktop for macOS, Windows, and Linux (X11), you can now dictate with Claude into other apps on your computer.

（macOS・Windows・Linux（X11）向けの Claude デスクトップアプリで、パソコンのほかのアプリに Claude を使って音声入力できるようになりました。）

> Quick write is rolling out in beta on Free, Pro, Max, and Ultra plans.

（クイックライトは、Free・Pro・Max・Ultra の各プランでベータとして順次提供中です。）

クイックライトは、キーボードで打つ代わりに話した内容を、いま開いているアプリのカーソルの位置へ Claude が入力してくれる機能です。
公式ページによると、話した言葉は既定で整えてから入力され、「Clean up dictation」をオフにすると話したとおりの言葉で入力されます。
対応する言語は、公式ページに記載がありません。

**身近な例**: メールソフトで返信を書くときに、キーを押したまま話すだけで、返信の文面がそのまま入っていく、という場面です。

**使える人・始め方**: Free・Pro・Max・Ultra のプランで、Claude デスクトップアプリ（macOS・Windows・Linux（X11））を使っている人が対象で、ベータとして順次提供中です。デスクトップアプリの「Settings > Desktop app」で、Quick write の「Dictate anywhere」をオンにします。macOS では右の Command キー、Windows と Linux では右の Ctrl キーを押したまま話します。macOS では、アクセシビリティとマイクの許可を求められたら許可します。組織が管理するパソコン（Claude のデバイスポリシーがあるもの）では、管理者がオンにするまで使えません。

出典: https://claude.com/changelog/dictate-with-quick-write

## Claude: Outlook の Claude がすべての有料プランで正式提供に

### 何が変わったか

> Claude for Outlook ... is now generally available on all paid plans, joining Claude for Excel, PowerPoint, and Word

（Claude for Outlook が、すべての有料プランで正式提供になり、Claude for Excel・PowerPoint・Word に加わりました。）

Claude for Outlook は、メールソフトの Outlook の中で Claude を使えるようにする追加機能（アドイン）です。
これで、Microsoft 365 の Excel・PowerPoint・Word・Outlook の 4 つで、Claude が正式に使えるようになりました。
あわせて、Amazon Bedrock・Google Cloud Vertex AI・Microsoft Foundry や自社のゲートウェイ経由で Claude を使っている組織も、これらのアドインを Enterprise Admin Console（ベータ）から管理できるようになったと書かれています。

**身近な例**: 長いメールのやり取りを開いたまま、Outlook の中で Claude に要点をまとめてもらう、という場面です。

**使える人・始め方**: Claude のすべての有料プランが対象です。具体的な導入手順と提供地域は、確認した範囲の公式ページに記載がありません。

出典: https://claude.com/resources/articles/claude-for-microsoft-365-enterprise

## Claude: 管理者が、組織での Claude の使われ方をチャットで尋ねられるように

### 何が変わったか

> Smart Reports MCP lets Claude Enterprise admins ask Claude in a chat how their organization uses Claude.

（Smart Reports MCP を使うと、Claude Enterprise の管理者が、組織で Claude がどう使われているかをチャットで Claude に尋ねられます。）

MCP（AI のアプリを外部のツールやデータにつなぐ共通の仕組み）を使って、組織での Claude の利用状況を、管理者がふつうの会話で調べられるようにするものです。
どんな項目を尋ねられるかは、公式ページの見出しと冒頭の範囲では確認できていません。

**身近な例**: 会社の担当者が「先月、どの部署がよく Claude を使ったか」をチャットで尋ねる、という場面です。

**使える人・始め方**: Claude Enterprise の管理者が対象で、ベータです。始め方の手順は、確認した範囲の公式ページに記載がありません。

出典: https://claude.com/changelog/smart-reports-mcp

## 開発者向けのまとめ

- **Claude Code 2.1.352**: `/code-review --stack` で、あるブランチと、その土台になっているブランチをまとめて 1 回でレビューし、指摘をブランチごとに分けて出せるようになりました。`--comment` を付けると、指摘はそれぞれのブランチのプルリクエストに書き込まれます（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.352**: 設定ファイルで、MCP ツールの 1 つの引数に対して拒否（deny）・確認（ask）のルールを書けるようになりました（例: `mcp__github__create_pull_request(repo:acme*)`）。また `/diff` が、`/add-dir` で加えたリポジトリなどをタブで切り替えて表示できるようになりました（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Antigravity CLI**: 複数のリポジトリ・ブランチ・SSH 先で並行して動かしているエージェントを、共有のローカル CLI サーバーを通じて 1 画面で見る Agent View が発表されました。ブログでは 1.6.0 からの機能とされ、`agy agentview` で試せます。これまでの起動方法は、自分で選ばない限り変わりません。なお、changelog の最新は 1.5.30 で、1.6.0 はまだ載っていません（[ブログ](https://antigravity.google/blog/agent-view-in-antigravity-cli)）
- **Claude Platform**: Claude を使って製品を作る企業が、対象となる自社の顧客に、データを保持しない（zero data retention）設定を Enterprise Frontier Safeguards として提供できるようになりました（ベータ）（[changelog](https://claude.com/changelog/enterprise-frontier-safeguards-for-platforms-beta)）

## 今日は更新がなかったもの

- ChatGPT（最新のリリースノートは 2026-12-15）
- Gemini アプリ（最新のリリースノートは 2026-12-15）
- Codex（最新は 0.178.0）

## 用語メモ

- **ベータ**: 正式提供の前に、試験的に使えるようにした段階。
- **アドイン**: アプリにあとから機能を足すための追加部品。
- **MCP**: AI のアプリを外部のツールやデータにつなぐための共通の仕組み。
- **スタック（積み重ねたブランチ）**: あるブランチの上に次のブランチを作り、変更を段階的に積み上げる進め方。
- **エージェント**: 指示を受けて、自分で手順を考えながら作業を進める AI。
