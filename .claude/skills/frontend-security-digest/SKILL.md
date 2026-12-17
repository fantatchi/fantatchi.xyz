---
name: frontend-security-digest
description: Node.js・npm・React・Next.js・ブラウザ（Chrome / Firefox / Safari）・Vite・TypeScript の公式なセキュリティ告知（GitHub Advisory Database・各公式ブログ・ブラウザのセキュリティリリース）と、主要言語・基盤（PHP・Python・Java・Go・Ruby・.NET・OpenSSL・Apache httpd / Tomcat・nginx・curl・Git・Docker・Kubernetes・OpenSSH）の CVSS 9.0 以上の脆弱性・CISA KEV（悪用が確認された脆弱性の一覧）に載った Linux kernel から前回以降の更新を集め、警戒度つきのフロントエンドセキュリティ日報を fantatchi.xyz に書いて公開用 PR を作る。Muse の定期実行から無人で呼ばれる。「セキュリティ日報を作って」「今日のフロントエンドの脆弱性情報をまとめて」で使う。
---

# フロントエンドセキュリティ日報

毎朝、フロントエンド開発で使う製品の公式なセキュリティ告知を集め、「何を・どの版へ上げればよいか」が分かる日報にする。
無人で動く前提で書いている。**ユーザーに質問しない。迷ったら載せない側に倒す。**

## 対象範囲

- **対象**: Node.js、npm（CLI）、React（react / react-dom / react-server-dom-*）、Next.js、ブラウザ（Chrome / Firefox / Safari）、Vite、TypeScript
- **対象（全体にかかわるもの）**: 主要言語・基盤の**本体**のうち、深刻度 critical・CVSS 9.0 以上のもの、または CISA KEV に載ったもの。PHP、Python（CPython）、Java（Java SE / JDK / OpenJDK）、Go（標準ライブラリ・ツールチェーン）、Ruby、.NET（.NET / .NET Framework / ASP.NET Core）、OpenSSL、Apache httpd、Apache Tomcat、nginx、curl、Git、Docker（Docker 製品・Moby・runc・containerd）、Kubernetes、OpenSSH
  - **Linux kernel は CISA KEV に載ったものだけ**（critical は月に数十件あり、多すぎるため）
- **対象外**: npm のサプライチェーン攻撃全般（malware 告知・乗っ取られたパッケージの一覧など）、Cloudflare、Deno、Bun、Electron。言語のパッケージ（composer / pip / maven / go modules（`golang.org/x/*` を含む）/ rubygems / nuget の個別パッケージ。pip 自体も含む）、主要フレームワーク（Struts・Django・Spring・Rails など）。対象の製品が直接の当事者でない限り載せない
- 範囲を変えたのは 2026-12-18 号の後（運営者の決定）。それより前の号は書き換えない

## 守ること（最優先）

- **公式の告知に書かれていないことは書かない**。影響する版・修正版・CVE / GHSA 番号・深刻度は原文どおり。推測で補わない。原文に無ければ「公式の告知に記載がありません」と書く
- 版番号の範囲は原文の表記をそのまま写す（`>= 8.3.0, < 8.3.7` を「8.3 系」とまとめない）
- 取得できなかった情報源は「## 出典」の末尾に「取得できなかった情報源」として理由つきで書く。黙って省かない
- 文体は説明調の通常の文体。専門用語は初出で 1 行の言い換えを添える
- **見出しの直後には必ず空行を 1 行入れる**

## 手順

作業場所はリポジトリのルート（WSL の `~/work/fantatchi.xyz`）。以下 `$D` は `TZ=Asia/Tokyo date +%F` の日付（依頼文で日付の指定があればそれ）。

### 1. 準備

```bash
git switch main && git pull --rebase --ff-only
```

- 作業ツリーに未コミットの変更があれば何もせず `blocked`（summary に `git status --short` の要約）で終える
- `content/posts/$D-frontend-security/` がある、または `git ls-remote --heads origin fesec/$D` が返る → 今日は作成済み。`done`（summary: 作成済み）で終える
- 設定を読む: `cat data/frontend-security/config.json`（`publish_mode`: `approval` か `auto`）

### 2. 収集

```bash
W=$(mktemp -d)
python3 scripts/frontend_security/collect.py > $W/collected.json
```

- `status: new` の源は `items` に新しい項目がある
  - `ghsa`（GitHub Advisory Database。人が確認済みの npm 告知だけ）: `affected` に影響する版と修正版、`severity`・`cvss_score`・`cve_id`・`url`
  - `nodejs-vulnerability` / `nextjs-blog` / `react-blog`: 告知記事の題名と URL。**本文は WebFetch で読み**、影響する版・修正版・CVE 番号を原文から控える
  - `chrome-releases`: 安定版（Desktop）の更新。`content` に版番号とセキュリティ修正の一覧がある。足りなければ `url` を WebFetch で読む
  - `kev`（CISA KEV のうち全体にかかわる製品と Linux kernel の追加分）: `label`・`cve_id`・`name`・`description`・`required_action`・`date_added`。古い CVE が今になって追加されることもある（追加日が新しければ載せる）。影響する版・修正版は KEV に無いので、`notes` の参照先か製品の公式告知を WebFetch で読んで原文から控える
  - `nvd-platform`（NVD に公開された主要言語・基盤の CVSS 9.0 以上）: `label`・`cve_id`・`cvss`（点数・版・付けた組織）・`description`・`references`。`description` は CVE を発行した開発元（CNA）が書いたもので、影響する版が書かれていることが多い。修正版・告知の題名は `references` の公式告知（php.net・openssl.org・tomcat.apache.org・nginx.org など）を WebFetch で読んで原文から控える。**同じ製品の同じ日の CVE は 1 つの告知としてまとめる**（Tomcat は 1 回に 10 件以上出ることがある）
    - 製品は「CNA × 説明文の製品名」で機械的に絞っている。説明文を読んで本体の脆弱性でない（製品に同梱された別ソフト・パッケージ・フレームワークの話）と分かったものは載せない
- `status: fetch_with_agent` の源（Firefox・Safari）は WebFetch で `url` を読み、**`newer_than` より後の日付**の告知だけを拾う。Safari は Apple のセキュリティリリース一覧のうち Safari を含む行だけ。各項目の日付・題名・原文 1〜2 文・URL を控える
- `status: error` の源は「取得できなかった情報源」に入れる
- 同じ脆弱性がブログと GHSA の両方に出たら 1 項目にまとめ、出典を両方書く
- 載せる候補に CVE 番号があれば（`kev` の項目を除く）、CISA の KEV（悪用が確認された脆弱性の一覧）に載っているか確かめる。載っていれば `dateAdded` を控え、出典に https://www.cisa.gov/known-exploited-vulnerabilities-catalog を足す（警戒度「高」の根拠になる）:

  ```bash
  curl -s https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json > $W/kev.json
  python3 -c "import json,sys; d=json.load(open('$W/kev.json')); ids=set(sys.argv[1:]); [print(v['cveID'], v['dateAdded'], v['vulnerabilityName']) for v in d['vulnerabilities'] if v['cveID'] in ids]" CVE-XXXX-YYYY ...
  ```

### 3. 選別と警戒度

対象範囲（上記）に入る告知だけを残す。対象外の製品・malware 告知・ベータ版だけに影響するもの（原文に beta only などとあるもの）は載せない。迷ったら載せない。

全体にかかわるもの（`kev` / `nvd-platform`）は、CVSS 9.0 以上か KEV 入りのものだけを載せる（CVSS 7.x などは対象外。公式ブログ等で別に見かけても載せない）。Linux kernel は KEV 入りのものだけ。

その日の警戒度（`alertLevel`）は、載せる項目のうちいちばん重いもので決める:

| alertLevel | 表示 | 基準 |
|---|---|---|
| `high` | 高 | 対象範囲で悪用が確認されている（原文に exploited in the wild などとある、または CISA KEV に載っている）、または深刻度 critical・CVSS 9.0 以上で修正版がある |
| `medium` | 中 | 深刻度 high・CVSS 7.0 以上、またはブラウザの安定版のセキュリティ更新 |

全体にかかわるものは、載せた時点で CVSS 9.0 以上か KEV 入りなので、修正版があれば `high` になる。修正版が無く回避策だけのものは、KEV 入りなら `high`、そうでなければ `medium` にする。
| `low` | 低 | それ以外の修正・注意喚起 |
| `none` | 特記なし | 対象範囲で新しい告知が無い |

**更新が無い日も記事を出す**（`alertLevel: "none"` の特記なしの 1 号。毎日の確認の記録として残すため）。

### 4. 執筆

`.claude/skills/frontend-security-digest/template.md` の型で `content/posts/$D-frontend-security/index.md` を書く。

- タイトル: **25 字前後**。いちばん大事な対応を読者の言葉で（例: 「Vite 開発サーバーに重大な脆弱性、8.3.7 へ」）。日付や「日報」などの接頭辞は入れない（一覧に日付が出るため）。特記なしの日は「フロントエンドの新しい脆弱性告知はなし」のような 1 文
- `date` は書く直前に `TZ=Asia/Tokyo date +%FT%T%:z` を実行した出力をそのまま使う（切り上げない）。数分でも未来の時刻にすると Hugo が記事を出力しない。`$D` が翌日の日付でも `date` は実時刻にする
- 構成は **今日の要点 → 分野別 → 対応チェックリスト → 出典** の順。分野は「Node.js / npm」「React / Next.js」「ブラウザ」「Vite / TypeScript」「全体にかかわるもの」の 5 つを毎回この順で並べ、項目の無い分野は「更新なし」の 1 行。「全体にかかわるもの」の項目は製品名を太字の先頭に置く（例: **PHP: ...**）。KEV 入りのものは「CISA KEV 追加日 YYYY-MM-DD」を添える
- タグは登場した製品から付ける。全体にかかわるものが 1 件でもあれば `platform` を付ける
- 対応チェックリストは読者がそのまま実行できる操作（どのパッケージを何版以上へ、確認コマンド）。原文に書かれた修正版・回避策だけを使う
- 英語の原文を引用するときは直後に和訳を付ける
- テンプレートの `{{ }}` と `<!-- -->` は残さない

画像は作らない（時間と失敗点を減らすため）。

### 5. 検証

```bash
python3 scripts/frontend_security/check.py content/posts/$D-frontend-security/index.md
rm -rf public && hugo --gc --minify
```

（hugo は snap 版で、`/tmp` に書き出すとホスト側から見えない。出力先は git の管理外の `public/` にする。PATH に無ければ `/snap/bin/hugo`）

- 両方とも終了コード 0 であること（パイプでつながず単独で実行し、終了コードを見る）
- `grep -c "$D-frontend-security" public/index.html` が 0（トップの一覧に出ていない）、`public/posts/$D-frontend-security/index.html` があること
- 失敗したら直して再実行する。同じ失敗が 2 回続いたら `failed` で終える
- 最後に、記事の各項目（版番号・CVE / GHSA 番号・深刻度）を控えた原文と見比べ、原文に無い主張が混ざっていないか読み直す

### 6. 公開と記録

commit メッセージは日本語。Claude の表記（Co-Authored-By など）は付けない。

**approval モード**:

```bash
git switch -c fesec/$D
git add content/posts/$D-frontend-security && git commit -m "フロントエンドセキュリティ日報 $D を追加"
git push -u origin fesec/$D
GH_TOKEN="$(gh auth token --user fantatchi)" gh pr create --base main --head fesec/$D \
  --title "フロントエンドセキュリティ日報 $D" --body "<警戒度、記事のプレビュー URL、今日の要点、取得できなかった情報源>"
git switch main
```

記事のプレビュー URL は `https://fesec-$D.fantatchi-xyz.pages.dev/posts/$D-frontend-security/`（Cloudflare Pages のブランチ別 URL）。PR のマージはこのスキルでは行わない（Muse が別に依頼する）。

**auto モード**: main で記事を commit して push する（`config.json` を `auto` にするのはユーザーの判断。このスキルでは変えない）。

**どちらのモードでも**、記録は main に commit して push する（approval で PR がマージされていなくても、翌朝に同じ項目を拾い直さないため）:

```bash
python3 scripts/frontend_security/collect.py --update-seen $W/collected.json --web firefox=<最新日付> --web safari=<最新日付>
git add data/frontend-security/seen.json && git commit -m "フロントエンドセキュリティ日報の取得記録を $D 分に更新" && git push
```

`--web` は手順 2 で項目を拾えた web 源だけ付ける（載せなかった項目も「拾えた」に含める）。それ以外の源の記録は `--update-seen` が自動で進める。

## 終わり方

最後の出力は次の JSON 1 行にする（Muse が読む）。**summary の先頭は固定書式** `frontend-security: alertLevel=<high|medium|low|none> <PR の URL または公開した記事の URL> <プレビュー URL>` にし、続けて今日の要点と取得できなかった源を書く（Muse が通知と NewsFeed の判断に使う）:

```
{"status": "done|blocked|failed", "summary": "frontend-security: alertLevel=high https://github.com/fantatchi/fantatchi.xyz/pull/N https://fesec-YYYY-MM-DD.fantatchi-xyz.pages.dev/posts/YYYY-MM-DD-frontend-security/ 要点: ... 取得できなかった源: なし", "verification": "実行で確認済み", "next": "<approval なら「PR を確認してマージ」>"}
```

作成済み・blocked・failed の日も先頭は `frontend-security: alertLevel=<分かれば値、分からなければ unknown>` で始める。

このタスクでは context-load / context-save / session-save は呼ばない（毎日の日報で作業ログと context.md を埋めないため）。状態は `data/frontend-security/` にだけ置く。
