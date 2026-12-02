---
title: "AI アップデート日報 2026-12-02 - Apple Watch から声で Claude と話せるように"
date: 2026-12-02T06:00:00+09:00
draft: false
tags: ["ai-digest", "claude", "chatgpt", "claude-code", "codex", "antigravity"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "朝の散歩中の人が腕時計に話しかけているイラスト"
---

## 今日の 3 行

- Claude が Apple Watch に対応し、腕時計から声で会話できるようになりました（無料プランを含む全プラン）。
- ChatGPT で近くの上映中の映画や上映時間を探せるようになります（米国で順次提供）。
- ChatGPT の中でデジタルギフトカードを買えるようになります（米国の Web 版・デスクトップ版で順次提供）。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | Claude | Apple Watch から声で会話 | 全プラン（Apple Watch の利用者） | ★★ |
| 2 | ChatGPT | 映画と上映時間を検索 | 米国の Free・Go・Plus と未ログインの利用者 | ★★ |
| 3 | ChatGPT | ギフトカードを ChatGPT 内で購入 | 米国の Web 版・デスクトップ版の利用者 | ★★ |
| 4 | Claude | 月ごとの振り返りに利用時間の目安 | 対象プランの記載なし | ★★ |
| 5 | Claude Code | `/code-review` が上位フォルダの REVIEW.md にも従う | 開発者 | - |
| 6 | Codex | MCP 接続の共有が既定に | 開発者 | - |
| 7 | Antigravity CLI | 複数の手順を進める作業でチェックリストを表示 | 開発者 | - |

## Claude: Apple Watch から声で話しかけられる

### 何が変わったか

> You can now have voice conversations with Claude from your Apple Watch.

（Apple Watch から Claude と音声で会話できるようになりました。）

スマートフォンを取り出さなくても、腕時計に話しかけるだけで Claude に質問や相談ができます。
文字を打つ必要がないので、手がふさがっているときにも使えます。

**身近な例**: 買い物袋を両手に持ったまま、夕飯の献立を腕時計に向かって相談する。

**使える人・始め方**: 公式ページには次のように書かれています。

> Claude for Apple Watch is available on all plans (Free, Pro, Max, Ultra, Team, and Enterprise).

（Claude for Apple Watch は全プラン（Free、Pro、Max、Ultra、Team、Enterprise）で利用できます。）
Enterprise プランでは初期設定で無効になっており、Claude for Intune や一部の組織では使えないと書かれています。
始め方の手順は下のヘルプ記事を参照してください。

出典: https://support.claude.com/en/articles/12138966-release-notes （詳細: https://support.claude.com/en/articles/18637277 ）

## ChatGPT: 近くで上映中の映画と上映時間を探せる

### 何が変わったか

> ChatGPT can now help you find movies playing nearby, compare theaters and showtimes…

（ChatGPT で、近くで上映中の映画を探し、映画館や上映時間を比べられるようになりました。）

観たい映画を伝えると、近くの映画館と上映時間を並べて比べられます。
公式ページによると、チケットは提供元のサイトへのリンクから開く形です。

**身近な例**: 「今夜 7 時以降に近くで観られるアニメ映画は？」と聞いて、上映館と時間をまとめて確認する。

**使える人・始め方**: 公式ページには次のように書かれています。

> Movie search is rolling out gradually in the United States on ChatGPT Free, Go, and Plus, and when you’re not signed in.

（映画検索は、米国の ChatGPT Free・Go・Plus と、ログインしていない状態で、順次提供中です。）
日本での提供については公式ページに記載がありません。

出典: https://help.openai.com/en/articles/6825453-chatgpt-release-notes

## ChatGPT: ギフトカードを ChatGPT の中で買える

### 何が変わったか

> We’re introducing a new way to buy digital gift cards directly in ChatGPT, alongside existing retailer options.

（これまでの販売店での購入に加えて、ChatGPT の中で直接デジタルギフトカードを買える方法を導入します。）

これまでは販売店で買う方法がありましたが、ChatGPT の画面から直接デジタルギフトカードを購入できるようになります。
受け取った人は chatgpt.com/redeem で受け取れると書かれています。何に使えるかは下のヘルプ記事を参照してください。

**身近な例**: 離れて暮らす家族への贈り物を、ChatGPT と話しているその画面で用意する。

**使える人・始め方**: 公式ページには次のように書かれています。

> This is rolling out in the United States on ChatGPT web and desktop.

（米国の ChatGPT Web 版とデスクトップ版で順次提供中です。）
日本での提供については公式ページに記載がありません。

出典: https://help.openai.com/en/articles/6825453-chatgpt-release-notes （購入と利用の方法: https://help.openai.com/articles/20001491 ）

## その他の一般向けの更新

- **Claude**: 設定の Reflect ページにある月ごとの振り返り（monthly recap）に、Claude を使った時間の目安が出るようになりました。2026 年 11 月 22 日以降の日が対象です（[公式](https://support.claude.com/en/articles/15672559-see-your-monthly-recap)）。

## 開発者向けのまとめ

- **Claude Code 2.1.334**: `/code-review` が、変更したファイルより上のフォルダにある REVIEW.md にも従うようになりました（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.334**: 多くの 1M モデルで、会話の自動要約（auto-compact）が始まる既定の大きさが約 400K トークンになりました。順次提供中で、`/autocompact` で確認できます（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.334**: VS Code 拡張の新しい見た目で、Claude の返答に含まれる Mermaid の図が表示されるようになりました（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Codex 0.173.0**: MCP 接続を既定で共有するようになり、最初のリクエストに `initialize` を求める古いローカルサーバーにも対応しました（[changelog](https://github.com/openai/codex/releases/tag/rust-v0.173.0)）
- **Codex 0.173.0**: 同期実行のコマンドフックと MCP ツールフックで `onFailure` を `block` にできます。`PreToolUse` のチェックが失敗するとツールは実行されません（[changelog](https://github.com/openai/codex/releases/tag/rust-v0.173.0)）
- **Codex 0.173.0**: カスタムのステータスラインで、項目を左・中央・右に寄せたり、端末の幅いっぱいに広げたりできるようになりました（[changelog](https://github.com/openai/codex/releases/tag/rust-v0.173.0)）
- **Antigravity CLI 1.5.16**（11 月 24 日公開）: 複数の手順を踏む作業の間、プロンプトの上に「N/M steps」と、最大 7 項目のチェックリストが出るようになりました。全部終わると自動で消えます（[changelog](https://antigravity.google/releases?tab=cli&version=1.5.16)）
- **Antigravity CLI 1.5.16**: `~/.agents/skills` に置いたスキルも見つけるようになりました。ほかの AI ツールと共通の置き場に入れたスキルを、`/skills` やエージェントの作業から使えます（[changelog](https://antigravity.google/releases?tab=cli&version=1.5.16)）
- **Antigravity CLI 1.5.16**: Auto モードで、Git などのバージョン管理下にあるファイルや、既存の行を書き換えない追記だけの変更なら、作業フォルダの外のファイルでも確認なしで作成・編集するようになりました。隠しパスや `.git`・`hooks.json` などは引き続き確認が出ます（[changelog](https://antigravity.google/releases?tab=cli&version=1.5.16)）

## 今日は更新がなかったもの

- Gemini（最新のリリースノートは 2026-11-17）

## 用語メモ

- **MCP**: AI が外部のツールやデータにつながるための共通の決まり（Model Context Protocol）。
- **フック**: AI がツールを使う前後などに、決めておいた処理を自動で実行させる仕組み。
- **auto-compact（自動要約）**: 会話が長くなったとき、古いやりとりを自動で要約して記憶の枠に収める機能。
- **Mermaid**: 文字で書いた記述から図を描く記法。
- **Auto モード**（Antigravity CLI）: 安全と判断した操作は確認なしで進め、危ない操作だけ確認を求める動かし方。
