---
title: "Node.js 26 に重大な脆弱性、26.15.1 へ更新を"
date: 2026-12-19T05:57:48+09:00
draft: false
tags: ["frontend-security", "nodejs", "browser", "platform"]
categories: ["security-news"]
hiddenInHomeList: true
ShowToc: true
alertLevel: "high"
---

> **警戒度: 高** — 今日中に対応を確認してください

## 今日の要点

- Node.js 26 の `JSON.parse()` に、細工した入力でメモリが壊れる脆弱性（CVE-2026-143945、深刻度 Critical）があります。Node.js 26 は 26.15.1 へ上げてください（Node.js 24・22 は影響を受けません）
- PHP のセキュリティリリース（8.2.37 / 8.3.38 / 8.4.29 / 8.5.14 / 8.6.1）で、CVSS 9.2〜9.3 の脆弱性 5 件が修正されました
- Chrome の安定版 159.0.8154.112/.113 がセキュリティ修正 16 件（Critical 1 件を含む）を含めて公開されました

## 分野別

### Node.js / npm

- **Node.js: `JSON.parse()` が不正な入力を拒否したあとメモリが壊れたまま動き続ける**（CVE-2026-143945、深刻度 Critical。CVSS の点数は公式の告知に記載がありません）
  - 原文: 「When JSON.parse() rejects certain deeply nested, malformed documents, the JSON parser in V8 14.6, the version bundled with Node.js 26, leaves internal state in an inconsistent condition.」（深くネストした特定の不正な文書を `JSON.parse()` が拒否すると、Node.js 26 に同梱された V8 14.6 の JSON パーサーが内部状態を不整合なまま残す）
  - 影響: 原文は「Denial of service: the process crashes.」（サービス停止: プロセスが落ちる）と「Remote code execution: a working exploit against an official Node.js 26.15.0 binary running a minimal HTTP application was reported to the project and reproduced by the Node.js security team.」（リモートコード実行: 最小構成の HTTP アプリを動かす公式の Node.js 26.15.0 バイナリに対して動作する攻撃コードが報告され、Node.js のセキュリティチームが再現した）
  - 影響する版: 「Node.js 26, up to 26.15.0」、「Node.js 27 alpha releases up to 27.0.0-alpha.0.3.0」。Node.js 24 と Node.js 22 は影響なし
  - 修正版: 26.15.1、27.0.0-alpha.0.4.0
  - 回避策: 原文は「Upgrading is the only fix.」（更新が唯一の対処）。エラーを `catch` しても防げないと書かれています
  - 悪用の確認: 実際の攻撃での悪用は公式の告知に記載がありません。CISA の KEV（悪用が確認された脆弱性の一覧）にも載っていません
  - 出典: https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability

npm（CLI）の新しい告知はありません。

### React / Next.js

更新なし

### ブラウザ

- **Chrome: 安定版 159.0.8154.112/.113 でセキュリティ修正 16 件**（Critical 1 件: CVE-2026-155242「Use after free in FileAPI」（解放済みメモリの使用）。High 13 件、Medium 1 件、Low 1 件）
  - 修正版: 原文は「The Stable channel has been updated to 159.0.8154.112/.113 for Windows and Mac and 159.0.8154.112 to Linux」（Windows・Mac は 159.0.8154.112/.113、Linux は 159.0.8154.112）
  - 悪用の確認: 告知に記載がありません
  - 出典: https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop_01147941507.html
- Firefox: 12 月 16 日以降の新しいセキュリティ告知はありません（最新は 12 月 15 日の MFSA 2026-142）
- Safari: 12 月 15 日以降の新しいセキュリティリリースはありません（最新は 12 月 14 日の Safari 27.3）

### Vite / TypeScript

更新なし

### 全体にかかわるもの

- **PHP: 12 月 17 日のセキュリティリリースで critical の脆弱性 5 件を修正**（CVE-2026-128988 / CVE-2026-150630 / CVE-2026-150691 / CVE-2026-151070 / CVE-2026-151113、いずれも critical。CVSS 4.0 で 9.2、CVE-2026-151070 のみ 9.3）
  - CVE-2026-128988（GHSA-8w5p-3fr7-83xp）: `escapeshellcmd()`・`escapeshellarg()`・`mail()` の第 5 引数のエスケープが、GBK・GB18030・Big5・Shift_JIS などの文字コードでシェルのメタ文字を取りこぼし、コマンドインジェクション（外部から任意のコマンドを実行される）につながる
  - CVE-2026-151070（GHSA-2pc2-jj6q-5rph）: 接続の文字コードが gb18030 のとき、mysqlnd のエスケープ（`mysqli_real_escape_string()`・`PDO::quote()`・PDO_MySQL のエミュレートされたプリペアドステートメント）を回避され、SQL インジェクションにつながる
  - CVE-2026-150630（GHSA-q3c8-9r63-7m6r）・CVE-2026-151113（GHSA-6mvj-rw88-vq2q）: Apache モジュール（apache2handler）で動かす PHP のメモリ破壊。原文は「PHP-FPM and PHP-CGI are not affected.」（PHP-FPM と PHP-CGI は影響なし）
  - CVE-2026-150691（GHSA-72xx-jh52-448m）: OPcache の JIT がコンパイル中にプロセスが終了すると共有メモリに古いポインタが残り、メモリ破壊につながる。JIT は既定では無効
  - 影響する版: 原文は「This issue affects PHP versions before 8.2.37, 8.3.* before 8.3.38, 8.4.* before 8.4.29, 8.5.* before 8.5.14 and 8.6.* before 8.6.1.」（5 件とも同じ）
  - 修正版: 8.2.37、8.3.38、8.4.29、8.5.14、8.6.1（原文は「These are security releases.」）
  - 悪用の確認: 公式の告知に記載がありません。CISA KEV にも載っていません
  - 出典: https://www.php.net/news/2026-12-17-1/php-8-2-37-php-8-3-38-php-8-4-29-php-8-5-14-and-php-8-6-1-released 、 https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp

## 対応チェックリスト

- [ ] `node -v` で版を確かめ、Node.js 26 なら 26.15.1 以上へ上げる（27 alpha を使っていれば 27.0.0-alpha.0.4.0 以上）
- [ ] Chrome が 159.0.8154.112 以上になっているか確かめる
- [ ] PHP を使っていれば `php -v` で版を確かめ、8.2.37 / 8.3.38 / 8.4.29 / 8.5.14 / 8.6.1 のうち同じ系列の修正版以上へ上げる

## 出典

- [Node.js: Node.js 26.15.1 fixes a critical vulnerability in JSON.parse](https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability)
- [Chrome Releases: Stable Channel Update for Desktop](https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop_01147941507.html)
- [PHP: PHP 8.2.37, PHP 8.3.38, PHP 8.4.29, PHP 8.5.14, and PHP 8.6.1 Released!](https://www.php.net/news/2026-12-17-1/php-8-2-37-php-8-3-38-php-8-4-29-php-8-5-14-and-php-8-6-1-released)
- [GitHub: GHSA-8w5p-3fr7-83xp（PHP）](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp)
- [NVD: CVE-2026-128988](https://nvd.nist.gov/vuln/detail/CVE-2026-128988)
- [NVD: CVE-2026-150630](https://nvd.nist.gov/vuln/detail/CVE-2026-150630)
- [NVD: CVE-2026-150691](https://nvd.nist.gov/vuln/detail/CVE-2026-150691)
- [NVD: CVE-2026-151070](https://nvd.nist.gov/vuln/detail/CVE-2026-151070)
- [NVD: CVE-2026-151113](https://nvd.nist.gov/vuln/detail/CVE-2026-151113)
- [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [Mozilla Foundation Security Advisories](https://www.mozilla.org/en-US/security/advisories/)
- [Apple security releases](https://support.apple.com/en-us/100100)
- [GitHub Advisory Database](https://github.com/advisories)
- [Next.js Blog](https://nextjs.org/blog)
- [React Blog](https://react.dev/blog)
