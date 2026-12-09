---
title: "AI アップデート日報 2026-12-10 - Claude Enterprise に、会社の安全設定を 1 ページで点検できる「Security Center」"
date: 2026-12-10T06:00:00+09:00
draft: false
tags: ["ai-digest", "claude", "claude-code", "codex"]
categories: ["ai-news"]
hiddenInHomeList: true
ShowToc: true
---

## 今日の 3 行

- Claude Enterprise で、会社の安全に関わる設定を 1 ページで点検できる「Security Center」が正式提供になりました。
- Claude の Team・Enterprise プランで、同僚が共有したアーティファクト（Claude が作るダッシュボードや計算ツールなど）を探して使える「Explore」ページがベータ提供になりました。
- 開発者向けでは、Claude Code のサンドボックス内のコマンドが、保存済みの SSH やクラウドのログイン情報を既定で読まなくなりました。

## 影響が大きい順

| # | 製品 | 何が変わったか | 誰に関係するか | 影響 |
|---|---|---|---|---|
| 1 | Claude | 安全設定を 1 ページで点検する Security Center | Enterprise プランのオーナーと、オーナーが選んだメンバー | ★★ |
| 2 | Claude | 同僚のアーティファクトを探せる Explore（ベータ） | Team・Enterprise プラン（ウェブ・デスクトップ） | ★★ |
| 3 | Claude | Microsoft 365 コネクタの書き込みツールが順次オンに | 11 月 9 日より前にコネクタを追加した Team・Enterprise の組織 | ★ |
| 4 | Claude Code | サンドボックスがログイン情報を既定で読まない | 開発者 | ★★ |
| 5 | Codex | スクリプトからクラウドタスクを実行する `codex exec --cloud` | 開発者 | ★★ |

## Claude: 会社の安全設定を 1 ページで点検できる「Security Center」

### 何が変わったか

> Security Center is now generally available, so Claude Enterprise Owners and members they choose can review chat, Cowork, and Claude Code security settings.

（Security Center が正式提供になりました。Claude Enterprise のオーナーと、オーナーが選んだメンバーは、チャット・Cowork・Claude Code の安全に関わる設定を確認できます。）

> Each control shows its current value and, where one configuration is clearly better, a recommended value.

（各設定項目には現在の値が表示され、明らかに良い設定がある項目には推奨値も表示されます。）

> If a control fails, you can see why it matters and where to change it.

（基準を満たしていない項目では、それがなぜ大事か、どこで変更できるかを確認できます。）

Security Center は、組織の安全に関わる設定が今どうなっているかを 1 ページで見られるページです。
推奨値がある項目ではそれも並べて表示し、基準を満たしていない項目では理由と変更場所を示します。
公式ページは、これは Anthropic の推奨設定にもとづく目安であって、認証や法令への準拠を保証するものではないとも書いています。

**身近な例**: 情報システム担当者が、社内に Claude を広げる前に、設定が推奨どおりになっているかを 1 ページで見て回り、外れている項目だけを直す。

**使える人・始め方**: Enterprise プランのオーナー、プライマリオーナー、カスタムロールに「Security posture」の権限を持つメンバーが、ウェブの **Organization settings > Security posture** から開けると書かれています。

> It's off by default for HIPAA-ready organizations.

（HIPAA に対応した構成の組織では、既定でオフです。）

対象の地域は、公式ページに記載がありません。

出典: https://claude.com/changelog/security-center-is-generally-available

## Claude: 同僚が作ったアーティファクトを探して使える「Explore」（ベータ）

### 何が変わったか

> Find and build on artifacts your coworkers share with the new Explore page, now in beta on web and desktop.

（新しい Explore ページで、同僚が共有したアーティファクトを見つけ、それをもとに自分のものを作れます。ウェブとデスクトップでベータ提供中です。）

> You can now find artifacts your coworkers share, like dashboards and calculators, on Explore. Use one as is, or choose **Make your own** to get a private copy you can change with Claude.

（同僚が共有したダッシュボードや計算ツールなどのアーティファクトを Explore で見つけられるようになりました。そのまま使うことも、**Make your own** を選んで、Claude と一緒に手を加えられる自分専用のコピーを作ることもできます。）

アーティファクトは、Claude が会話の中で作る、表・グラフ・小さなツールなどのまとまった成果物です。
Explore では、社内で共有されたものを探せます。
気に入ったものは、自分用にコピーして作り変えられます。

**身近な例**: 隣の部署が作った経費の計算ツールを Explore で見つけ、自分の部署の項目に合わせてコピーを直して使う。

**使える人・始め方**:

> Explore is in beta for eligible Team and Enterprise plans. It's on by default for Team. On Enterprise, it's off until an owner turns Explore on in **Organization settings**.

（Explore は、対象の Team プランと Enterprise プランでベータ提供中です。Team では既定でオンです。Enterprise では、オーナーが **Organization settings** で Explore をオンにするまでオフです。）

自分のアーティファクトを Explore に載せるには、会社内に共有し、**Show on Explore** をオンのままにします。
公式ページは、同僚があなたのアーティファクトから自分の版を作ると、その版にはあなたのアーティファクトのファイルや、その同僚が見られる保存データが含まれることがあると注意しています。
ログインなしで誰でも見られる公開版の Explore ページもありますが、EU と英国では使えないと書かれています。Explore は https://claude.ai/explore から開けます。

出典: https://claude.com/changelog/explore-is-now-in-beta

## Claude: Microsoft 365 コネクタの書き込みツールが順次オンに

### 何が変わったか

> Starting December 9, off-by-default Microsoft 365 write tools will gradually turn on with Always ask where the connector was first added before November 9.

（12 月 9 日から、既定でオフだった Microsoft 365 の書き込みツールが、11 月 9 日より前にコネクタを追加していた組織で、「Always ask」（毎回確認する）の設定で順次オンになります。）

> Saved settings are kept, so a blocked tool or connector stays Blocked.

（保存済みの設定は保たれるため、ブロックしたツールやコネクタはブロックされたままです。）

コネクタは、Claude をほかのサービスにつなぐ仕組みです。
Microsoft 365 コネクタでは、これまで既定でオフだった「書き込みツール」（Claude が Microsoft 365 側の内容を変更する操作）が、使うたびに確認を求める設定で順次オンになります。
公式ページは、メンバーが以前に「Always allow」（常に許可）を選んでいたツールは、確認なしに使われることがあるとも注意しています。

**身近な例**: 会社の管理者が、Claude から社内の Microsoft 365 に書き込めるようになる前に、どの操作を許すかを見直す。

**使える人・始め方**: 対象は、11 月 9 日より前に Microsoft 365 コネクタを追加した、対象の Team・Enterprise の組織です。

> You can review write tools in Connectors and block any you want off.

（Connectors で書き込みツールを確認し、オフにしたいものをブロックできます。）

管理画面は https://claude.ai/admin-settings/connectors です。順次の切り替えがいつ終わるかは、公式ページに記載がありません。

出典: https://claude.com/changelog/microsoft-365-write-tools-turning-on

## 開発者向けのまとめ

- **Claude Code 2.1.341**: サンドボックス内で動くコマンドが、保存済みの SSH・クラウドなどのログイン情報を既定で読まなくなりました。必要なものは `sandbox.filesystem.allowRead` で個別に、まとめて許すなら `sandbox.credentials.preset` を `"none"` にします（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.340**: accept edits モード（ファイル編集を確認なしで許すモード）で、`mv` のたびに確認するようになりました。このモードで無人・バックグラウンド・定期実行する場合は `Bash(mv *)` のような許可ルールが必要です（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Claude Code 2.1.340**: macOS 15 以降で、コンピュータ操作（Claude が画面上のアプリを操作する機能）がバックグラウンドで動くようになり、その間も Mac を使い続けられます。元に戻すには `/config` の「How Claude uses the apps you allow」を変えます（[changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **Codex 0.175.0**: `codex exec --cloud` で、スクリプトからクラウドタスクを実行し、既存のクラウドのスレッドを再開し、結果を JSON で流せるようになりました。あわせて従来の `codex cloud` と `codex apply` コマンドは削除されました（[リリース](https://github.com/openai/codex/releases/tag/rust-v0.175.0)）
- **Codex 0.175.0**: `/diff` が、サブディレクトリから実行しても作業ツリー全体のステージ済み・未ステージ・未追跡の変更を表示するようになりました（[リリース](https://github.com/openai/codex/releases/tag/rust-v0.175.0)）
- **Codex 0.175.0**: `-c` と `--config` が非推奨になり、従来の設定キーだけに使えるようになりました。それ以外の設定は専用のフラグか `config.toml` で指定します（[リリース](https://github.com/openai/codex/releases/tag/rust-v0.175.0)）

## 今日は更新がなかったもの

- ChatGPT（最新のリリースノートは 2026-12-08）
- Gemini アプリ（最新のリリースノートは 2026-11-17）
- Antigravity CLI（最新は 1.5.16）

## 用語メモ

- **正式提供**: ベータなどの試験段階を終え、対象の利用者が普通に使える状態になること。
- **オーナー**: Claude の組織アカウントで、設定やメンバーを管理する権限を持つ人。
- **HIPAA**: 米国の医療情報の保護に関する法律。
- **アーティファクト**: Claude が会話の中で作る、表・グラフ・小さなツールなどのまとまった成果物。
- **ベータ**: 正式提供の前に、試験的に使える段階。
- **コネクタ**: Claude をほかのサービスにつなぎ、その中の情報を読んだり操作したりできるようにする仕組み。
- **書き込みツール**: つないだ先のサービスの内容を、読むだけでなく変更できる操作。
- **サンドボックス**: コマンドが触れられるファイルや通信を制限して、安全に動かすための囲い。
- **許可ルール**: Claude Code で、確認なしに実行してよい操作をあらかじめ決めておく設定。
- **クラウドタスク**: 自分の PC ではなく、Codex のクラウド環境で実行される作業。
