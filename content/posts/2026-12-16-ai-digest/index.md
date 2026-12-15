---
title: "AI アップデート日報 2026-12-16 - Mac の Gemini アプリが、パソコンの面倒な作業を無料で代わりにやってくれるように"
date: 2026-12-16T06:00:00+09:00
draft: false
tags: ["ai-digest", "gemini", "chatgpt", "claude", "claude-code"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
cover:
  image: "cover.webp"
  alt: "コーヒーを飲んでくつろぐ人の横で、ノートパソコンが画面の中の小さな画面で作業を進めているイラスト"
---

## 今日の 3 行

- Mac 用の Gemini アプリで、パソコンの操作を代わりに行う「コンピュータ操作」が無料でも使えるようになり、日本を含む 4 か国の英語で順次提供が始まりました。
- Windows 用の Gemini アプリに、どのアプリの上にも開ける小さなチャット「Mini chat」と、開いているウィンドウを Gemini に見せる機能などが加わりました。
- ChatGPT の「dot」（会話の合間も作業を続けるアシスタント）に専用のメールアドレスを持たせる機能が、Plus でも使えるようになります。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | Gemini | Mac での操作の代行が無料でも使える | 米国・インド・日本・韓国の 18 歳以上の個人アカウント（英語） | ★★★ |
| 2 | Gemini | Windows 版に Mini chat・ウィンドウ共有など | Mini chat とウィンドウ共有はすべての利用者 | ★★ |
| 3 | ChatGPT | dot のメールが Plus でも使える | Plus（ほかの人へのメール送信は Plus・Pro・Business） | ★★ |
| 4 | Gemini | Mac 版で資料・表などのファイルを作って並べて作業 | Mac 版の利用者（フォルダからの作成は対象地域の 18 歳以上の個人アカウント） | ★★ |
| 5 | Gemini | Mac 版が Apple のメール・メモ・カレンダーなどとつながる | 米国の 18 歳以上の個人アカウント（英語） | ★★ |
| 6 | Google Flow | 60 秒までの動画を計画から編集まで手伝うエージェント | Google AI Ultra の対象者（デスクトップのウェブ、18 歳以上） | ★★ |
| 7 | ChatGPT | 読み上げ（Read Aloud）の声が新しくなった | 対象プランは公式ページに記載なし | ★★ |
| 8 | Claude | Salesforce との連携が正式提供に | Team・Enterprise | ★ |
| 9 | Claude Code | `/code-review` が細かい指摘を既定で隠す | 開発者 | ★★ |
| 10 | Claude Desktop | SSH でリモートのマシン上の Claude Code を使う機能が正式提供 | 開発者 | ★★ |
| 11 | Claude Code | MCP サーバーからのイベントに反応する機能（ベータ） | 開発者 | ★ |

## Gemini: Mac での面倒な作業を、無料で代わりにやってもらえる

### 何が変わったか

> Offload tedious, multi-step desktop chores without giving up your screen.

（何段階もある面倒なパソコン作業を、自分の画面を明け渡さずに任せられます。）

> Rolling out free of charge in English to personal Google accounts (18+) in the U.S., India, Japan, and Korea.

（米国・インド・日本・韓国の 18 歳以上の個人の Google アカウントに、英語で無料で順次提供します。）

Mac 用の Gemini アプリにある「コンピュータ操作」（AI が画面を見ながら、クリックや入力などのパソコン操作を代わりに行う機能）が、有料プラン以外でも使えるようになりました。
リリースノートでは、パソコン内のファイル・デスクトップのアプリ・ウェブをまたいだくり返しの作業を Gemini に任せられると説明されています。
作業は Gemini 専用の仮想の画面（"in its own virtual display"）で進むため、その間も自分の画面とマウスカーソルはふさがりません。
Gemini に触らせるアプリは自分で選び、作業の様子はチャットで見られ、ワンクリックでいつでも止められます。大事な操作の前には確認を求められると書かれています。

**身近な例**: PDF に書かれた仕様をウェブのフォームに入力してもらう、写真をまとめて編集してもらう、フォルダの写真から中古品の相場を調べて出品の下書きを作ってもらう、といった例がリリースノートに挙がっています。

**使える人・始め方**: 米国・インド・日本・韓国の 18 歳以上の個人の Google アカウントに、英語で無料で順次提供されます。日本語で使えるかは公式ページに記載がありません。始め方は、gemini.google/desktop から Mac 用の Gemini アプリをダウンロードする、とだけ書かれています。

出典: https://gemini.google/release-notes/ （アプリの案内: https://gemini.google/desktop/ ）

## Gemini: Windows 版に、どこでも開ける小さなチャットとウィンドウ共有

### 何が変わったか

> Three new desktop features are rolling out on the Gemini app for Windows:

（Windows 用の Gemini アプリに、3 つの新しいデスクトップ機能を順次提供します。）

> Mini chat and window sharing are rolling out globally to all users, including Workspace accounts.

（Mini chat とウィンドウ共有は、Workspace のアカウントを含むすべての利用者に、全世界で順次提供します。）

Windows 用の Gemini アプリに、3 つの機能が加わりました。
1 つ目の Mini chat は、使っているアプリの上に浮かぶ小さなチャット画面で、`Alt+G` で開きます。ちょっとした質問や、読んでいるものの要約、返信の下書きに使え、必要ならアプリ全体の画面に広げられます。
2 つ目のウィンドウ共有は、開いているウィンドウを Gemini に見せて、作業しながら手順の案内や見直し、意見をもらえる機能です。
3 つ目は、パソコン内のフォルダを Gemini の Task モードにつなぎ、ダウンロードしたファイルの整理や、メモから文書を作る、表を更新するといった作業を任せる機能です。作業は安全のため隔離された場所で行われ、自動でバックアップが取られると説明されています。

**身近な例**: メールを読んでいる途中で `Alt+G` を押し、そのまま返信の下書きを Gemini に頼む、という使い方です。

**使える人・始め方**: Mini chat とウィンドウ共有は、Workspace のアカウントを含むすべての利用者に全世界で順次提供されます。フォルダの接続は、Gemini アプリが使えるすべての地域の 18 歳以上の個人の Google アカウントが対象で、EEA（欧州経済領域）・ナイジェリア・スイス・英国は除かれます。料金やプランの条件は公式ページに記載がありません。始め方は、gemini.google/desktop からアプリをダウンロードする、とだけ書かれています。

出典: https://gemini.google/release-notes/ （アプリの案内: https://gemini.google/desktop/ ）

## ChatGPT: dot にメールで仕事を頼む機能が Plus でも使える

### 何が変わったか

> We’re rolling out email for dots on ChatGPT Plus.

（ChatGPT Plus で、dot のメール機能を順次提供します。）

> Once you have access, you can claim an email address for your dot and send it tasks from your inbox,

（使えるようになったら、dot 用のメールアドレスを取得し、自分の受信箱から仕事を送れます。）

dot は、会話と会話の合間も作業を続けられる、ChatGPT の中の先回り型のアシスタントです。
今回、dot に専用のメールアドレスを持たせる機能が Plus でも順次使えるようになります。
メールを転送したり、dot を CC に入れたりして仕事を頼むと、dot がメールで返事や途中経過を送ってきます。自分の受信箱を ChatGPT につなぐ必要はないと書かれています。
Plus・Pro・Business では、dot に頼んでほかの人へメールを送ってもらうこともできます。送る内容と相手を承認済みなら、dot はもう一度確認せずに送り、既定では自分を CC に入れます。

**身近な例**: 業者から届いた請求書を dot に転送して、見積もりと比べてもらう、という例がリリースノートに挙がっています。チームの食事会の会場候補に dot からメールで問い合わせ、返信を読んで料金や空きを比べてもらう、という例もあります。

**使える人・始め方**: Plus に順次提供されます。ほかの人へのメール送信は Plus・Pro・Business で使えます。Enterprise では、dot がメールを受け取るのは本人からだけです。プレビュー期間中、メールは既定でオフになっており、管理者がワークスペースの設定でオンにできます。対象の地域は公式ページに記載がありません。設定のしかたは OpenAI のヘルプ記事で案内されています。

出典: https://help.openai.com/en/articles/6825453-chatgpt-release-notes （設定の案内: https://help.openai.com/articles/20001732 ）

## そのほかの一般向けの更新

- **Gemini**: Mac 用のアプリで、つないだフォルダや CSV、メモ、PDF から、文書・スライド・表計算のファイルを作り、並べて作業できるようになりました。Mac 用アプリで全世界に順次提供され、フォルダからのファイル作成（Task モード）は 18 歳以上の個人アカウントが対象で、EEA・ナイジェリア・スイス・英国は除かれます（[リリースノート](https://gemini.google/release-notes/)）
- **Gemini**: Mac 用のアプリが、Apple のメール・メモ・リマインダー・カレンダー・メッセージに直接つながるようになりました。米国の 18 歳以上の個人アカウントに英語で順次提供され、ほかの国は後から広げる予定です（[リリースノート](https://gemini.google/release-notes/)）
- **Google Flow**（Google の動画制作ツール）: 作り直されたエージェントが、60 秒までの複数カットの動画を計画・生成・音楽付け・編集まで手伝うようになりました。Google AI Ultra の対象者にデスクトップのウェブ（flow.google.com、18 歳以上）で早期アクセスとして順次提供され、対象者は自動で切り替わります。設定から従来の Flow に戻せます。2027 年の早い時期に、より広く提供する予定です（[Google のブログ](https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-agent-preview/)）
- **ChatGPT**: 回答を読み上げる Read Aloud の声が新しくなりました。前の声がよければ、これから 21 日間はウェブ版の「Settings → Voice → Read Aloud → Model」で Legacy を選んで戻せます。2027 年 1 月 5 日に古い声は廃止されます（[リリースノート](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)）
- **Claude**: Claude から Salesforce を使う連携が、Team・Enterprise プランで正式提供になり、マーケティングなどの新しいスキルが加わりました（[changelog](https://claude.com/changelog/salesforce-in-claude-is-generally-available)）

## 開発者向けのまとめ

- **Claude Code 2.1.348**: Opus 5.5 と Fable で最大より下の effort の `/code-review` が、見落とされたバグを探すことに絞り、細かい指摘を既定で隠すようになりました。表示するには `--include-nits` か `--include-pre-existing` を付けます（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.348**: 自動モードが止めたコマンドのうち、パイプや `&&` を含むものも、1 回だけでなくセッションの間ずっと許可できるようになりました。また、自動メモリの `MEMORY.md` は「必ず従う指示」としては Claude に渡されなくなりました。厳密なルールは CLAUDE.md に書くよう案内されています（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Desktop**: Code タブの SSH セッションが正式提供になり、自分で管理するリモートのマシン上で Claude Code を動かせます（[changelog](https://claude.com/changelog/ssh-sessions-in-claude-desktop-are-generally-available)）
- **Claude Code**: MCP サーバーから届くイベントに Claude Code が反応する仕組みを、ベータとして試しています（[changelog](https://claude.com/changelog/mcp-event-subscriptions-in-claude-code)）

## 今日は更新がなかったもの

- Codex（最新は 0.177.4）
- Antigravity CLI（最新は 1.5.30）

## 用語メモ

- **コンピュータ操作**: AI が画面を見ながら、クリックや入力などのパソコン操作を代わりに行う機能。
- **dot**（ChatGPT）: 会話と会話の合間も作業を続けられる、ChatGPT の中の先回り型のアシスタント。
- **EEA（欧州経済領域）**: EU 加盟国にアイスランド・リヒテンシュタイン・ノルウェーを加えた地域。
- **エージェント**: 指示を受けて、自分で手順を考えて作業を進める AI。
- **早期アクセス**: 正式に広く提供する前に、一部の利用者が先に使えるようにした段階。
- **自動モード**: Claude Code で、安全と判断した操作を確認なしで進め、危ない操作だけ止める動き方。
- **MCP**: AI のアプリを外部のツールやデータにつなぐための共通の仕組み。
- **SSH**: 離れた場所のコンピュータに安全に接続して操作するための仕組み。
- **ベータ**: 正式提供の前に、試験的に使えるようにした段階。
