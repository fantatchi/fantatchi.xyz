---
title: "MCP サーバーがスキルを配れるようになった: Skills 拡張と Claude Code の対応状況"
date: 2026-12-03T08:53:48+09:00
draft: false
tags: ["mcp", "claude-code", "agent-skills"]
categories: ["tech"]
---

MCP の公式ドキュメントに Skills 拡張のページができていたので、どういうものか、自分の環境で使い道があるかを Claude Code に調べさせながら整理した。ひとことで言うと、MCP サーバーがツール（機能の窓口）だけでなく、そのツールをどう組み合わせて使うかの手順書（スキル）まで配れるようになる拡張である。この記事の内容は公式ドキュメントと CHANGELOG を読んで確認したもので、実際に MCP サーバーからスキルを読み込ませる動作はまだ試していない。

## これまでの MCP と何が違うのか

これまでの MCP にも、ツールに加えて[プロンプト](https://modelcontextprotocol.io/specification/2026-07-28/server/prompts)やリソースを渡す仕組みはあった。Skills 拡張では、どの順番でツールを呼ぶか、社内のどんな決まりに沿って使うかといった手順を、Agent Skills 形式のスキルとして発見・取得できるようになる。手元のスキル（Claude Code なら `SKILL.md` を置いたディレクトリ）と同じ形式で配れるのが違いである。

[Skills 拡張](https://modelcontextprotocol.io/extensions/skills/overview)（SEP-2640、拡張 ID は `io.modelcontextprotocol/skills`）では、サーバーが `skills/list` で自分の持つスキルの一覧を、`skills/get` で個別のスキルのメタデータを返す。クライアントは必要になったときに `resources/read` で `SKILL.md` や付属ファイルを読む。スキルの形式は Agent Skills 仕様の `SKILL.md` そのままで、新しい書式を覚える必要はない。仕様のページでは SEP-2640 は Final になっているが、SDK とクライアントの対応は「実装中」と書かれていた。

最初は「公式のスキル置き場があって、ローカルには一覧だけ持ち、使うときに最新版を取ってくる仕組み」かと思った。半分は合っていて、一覧を先に受け取り、本文は使う直前に読むのはそのとおりだった。仕様にも、接続時や一覧取得時に中身を先読みしてはいけないと書かれている。ただ、スキル専用の中央の置き場があるわけではない。

## 誰が一覧を持っているのか

`skills/list` はサーバーが実装する API なので、何を載せるかはそのサーバーを作って運用する側が決める。中央のレジストリのようなものは仕様にない。

ここで次に引っかかったのが「スキルセットを選んで登録する」のかどうかだった。仕様を読む限り、そういう手順はない。利用者は今までどおり MCP サーバーを登録し、クライアントとサーバーの両方が拡張に対応していて利用が許可されていれば、スキルの一覧も受け取れる。

以下は配布のイメージで、各サービスが実際にこのスキルを提供しているという意味ではない。

```
クライアント（Claude Code など）
├─ Figma の MCP サーバー → ツール群 + 「デザインから実装する手順」スキル
├─ GitHub の MCP サーバー → ツール群 + 「PR の作り方」スキル
└─ 社内 DB の MCP サーバー → ツール群 + 「クエリの書き方」スキル
```

スキルを配るためだけのサーバーも作れるが、仕様が狙っているのは「サービスの使い方の手順書を、そのサービスと同じ場所に置く」ことだと読める。そのサービスを一番よく知っている提供元が手順書も更新でき、利用者は手元でスキルを書いて保守し続けなくて済む。

## 使いたくないスキルを使わされないか

サーバーが一覧を握っているなら、要らないスキルまで勝手に使われるのではと気になった。仕様上は、どのスキルを使うかと承認はクライアントが判断することになっていて、一覧に載っただけで何かが実行されることはない。ファイルのハッシュを持つスキルでは、サーバー側の変更を検出すると以前の内容に対する承認は無効になる。動的生成などでハッシュを持たないスキルもあり、その場合は内容の同一性を検証できず、以前の承認を新しい内容へ使い回せない。同じ名前のスキルで手元のスキルが黙って置き換えられないよう、クライアントに防ぐ義務もある。

この承認とハッシュ照合の扱いは [SEP-2640](https://modelcontextprotocol.io/seps/2640-skills-extension#security-implications) に記載されている。

ただし、モデルに選ばせる設定なら、説明文が一致したスキルが意図せず選ばれることはありうる。これは手元のスキルが勝手に発動するのと同じ話である。また、クライアントがスキルの説明文を一覧としてコンテキストに入れる実装なら、使わないスキルの説明文もトークンを消費する。

## Claude Code の対応状況

ここからは 2026 年 12 月 3 日時点の [Claude Code の MCP ドキュメント](https://code.claude.com/docs/en/mcp#use-skills-from-mcp-servers)、[スキルのドキュメント](https://code.claude.com/docs/en/skills#skills-from-mcp-servers)、CHANGELOG を読んで確認した内容である。

- CHANGELOG の 2.1.332 に「Added skills from MCP servers (beta)」とある。MCP のページには v2.1.331 以降が必要と書かれていて、1 バージョンずれている
- スキル名は `<サーバー名>:<スキル名>` になり、`/` メニューに出る
- claude.ai のコネクタ、`claude mcp add` で追加したサーバー、プラグインに入ったサーバーのどれでも使える
- `/login` でサインインする場合、Pro / Max / Ultra では最初から有効、Team / Enterprise では組織が有効にするまで無効。長期トークンなど、認証方法によって条件は異なる
- `claude -p`、クラウドセッション、Agent SDK、GitHub Actions、クラウドプロバイダ経由では使えない
- サーバーから来たスキルでは `allowed-tools`・`hooks`・`model` などの frontmatter と、`!` によるコマンド実行が無視される。これらの指定による権限拡張や読み込み時のコマンド実行はできない。ただし、本文の指示に従って Claude が通常の権限確認を経てツールやコマンドを実行することはある
- auto mode では通常、利用者への確認なしに分類器が読み込みの可否を判断する。毎回確認したいなら `ask` ルールを、止めたいなら `permissions.deny` に `Skill(docs:pdf)`（スキル単位）や `Skill(mcp__docs__*)`（サーバー単位）を書く
- Anthropic がスキャンするのは一部のコネクタ由来のスキルで、それ以外のコネクタやサーバーは対象外である。Directory 掲載サーバーでも `claude mcp add` で追加した場合は対象外になる

私の手元の Claude Code は 2.1.334 で、バージョンは足りている。ただ、会社のアカウントで使っているので、組織側で有効になっていなければ使えない。接続中の MCP サーバー由来のスキルは、スキル一覧に出ていなかった。組織側で無効なのか、サーバーがスキルを配っていないだけなのかは切り分けていない。

対応するモデルや接続方式など、バージョン以外の条件もある。スキルが見えない場合は、[公式ドキュメントの利用条件](https://code.claude.com/docs/en/mcp#mcp-skill-availability)も確認する必要がある。

## 自分の環境での使い道

個人用のスキルは dotfiles 管理ツール（chezmoi）で全マシンに配っているので、MCP を通しても手間が増えるだけで得るものはない。使い道があるのは、社内向けの MCP サーバーに使い方の手順書を同梱するときだと考えている。たとえば社内 Wiki の MCP サーバーに「ページの命名規則」「個人ノートエリアに書く」といった決まりをスキルとして持たせれば、誰がつないでも同じ手順で使える。スキルを更新したいときはサーバーのリポジトリに入れてデプロイし直すだけで、各利用者は次に使うときから新しい版を受け取る。

今すぐ全面的に移す理由はないので、当面はこう考えている。チームへの配布は、これまでどおりプラグインと社内マーケットプレイスで行う。社内の MCP サーバーを作ったり手を入れたりする機会があれば、`skills/list` と `skills/get`、`resources/read` によるファイル配信、対応能力の宣言を実装することを検討する。拡張に対応していないクライアントからは普通の MCP サーバーとして見えるだけなので、損はない。会社のアカウントで実際に動かすのは、組織で有効になってからになる。コネクタは「Skills over MCP」設定、それ以外のサーバーは管理設定の `disableDirectMcpSkills: false` が必要になる。

なお、外部の MCP サーバーが配るスキルを取り込むときは、ハッシュの照合でわかるのは「サーバーが申告したとおりの中身か」までで、中身が安全かどうかではない。手元にスキルを入れるときと同じく、入手元と中身は自分で確かめる必要がある。

## 参考リンク

- [Skills extension overview (Model Context Protocol)](https://modelcontextprotocol.io/extensions/skills/overview)
- [SEP-2640 Skills extension](https://modelcontextprotocol.io/seps/2640-skills-extension)
- [MCP クライアント対応表](https://modelcontextprotocol.io/extensions/client-matrix)
- [Skills over MCP are now available in VS Code (Microsoft Tech Community)](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/skills-over-mcp-are-now-available-in-vs-code/4574580)
- [Claude Code Docs: MCP](https://code.claude.com/docs/en/mcp)
- [Claude Code Docs: Skills](https://code.claude.com/docs/en/skills)
- [Claude Code CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)
