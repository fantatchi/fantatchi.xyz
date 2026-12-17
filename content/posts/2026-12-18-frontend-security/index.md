---
title: "Vite 開発サーバーに悪用確認済みの脆弱性、今日更新を"
date: 2026-12-17T10:01:37+09:00
draft: false
tags: ["frontend-security", "vite", "nextjs", "browser"]
categories: ["security-news"]
hiddenInHomeList: true
ShowToc: true
alertLevel: "high"
---

> **警戒度: 高** — 今日中に対応を確認してください

## 今日の要点

- Vite の開発サーバーをネットワークに公開している（`--host` か `server.host` を使っている）場合、リモートからコードを実行される脆弱性（CVE-2026-140097）があります。CISA（米国のサイバーセキュリティ・社会基盤安全保障庁）の悪用確認済み一覧に載っています。8.3.7 / 8.2.5 / 8.1.7 / 7.3.8 / 6.4.6 のいずれかへ上げてください
- Next.js の 12 月のセキュリティリリースで 8 件の告知（High 5 件・Medium 3 件）が出ました。v16.5.2 か v15.5.31 へ上げてください
- Chrome 159（159.0.8154.107/.108）と Firefox 162.0.1 がセキュリティ修正を含めて公開されました。ブラウザの更新を確認してください

## 分野別

### Node.js / npm

更新なし

### React / Next.js

- **Next.js: 12 月のセキュリティリリースで 8 件を修正**（深刻度 High 5 件・Medium 3 件。公式ブログは GHSA 番号のみを掲載し、CVE 番号と影響する版の範囲は記載がありません）
  - 修正版: 原文は「Updates are now available in v16.5.2 (Active LTS) and v15.5.31 (Maintenance LTS)」（16.5 系は v16.5.2、15.5 系は v15.5.31 で更新が公開済み）
  - High: GHSA-4f2j-f7g9-g3gf（Server Action のリダイレクトの連鎖による認証情報の漏えい）、GHSA-rq6j-fh97-5944（`distDir` の設定によってビルド成果物と Server Action の暗号鍵が見える。既定の `.next` は影響なし）、GHSA-88fg-wmqf-r2vf（ストリーミングの Route Handler の HEAD 処理によるサービス停止）、GHSA-8887-pcm3-cj28 と GHSA-7v27-pfr2-q832（画像最適化に細工した TIFF・PNG を渡すとサービス停止）
  - Medium: GHSA-v7pf-f7p7-pj9g（App Router のプリフェッチによる XSS（他人のブラウザで任意のスクリプトを動かされる脆弱性））、GHSA-v3w4-h9c5-whmh（重複したクエリパラメータによる middleware の認可回避）、GHSA-ccxq-p9j9-rxm5（Turbopack のフォント取得が侵害された認証局を信頼する）
  - 方針の変更: 原文は「Starting with this release, we no longer classify Proxy (middleware) bypasses as vulnerabilities.」（今回のリリースから、Proxy（middleware）の回避は脆弱性として扱わない）
  - 悪用の確認: 公式ブログに記載がありません
  - 出典: https://nextjs.org/blog/december-2026-security-release

React 本体（react / react-dom / react-server-dom-*）の新しい告知はありません。

### ブラウザ

- **Chrome: 安定版 159 でセキュリティ修正 236 件**（Critical の CVE 22 件を含む）
  - 修正版: 原文は「The Stable channel has been updated to 159.0.8154.107/.108 for Windows and Mac and 159.0.8154.107 to Linux」（Windows・Mac は 159.0.8154.107/.108、Linux は 159.0.8154.107）
  - 悪用の確認: 告知に記載がありません
  - 出典: https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop_0515809033.html
- **Firefox: 162.0.1 でレイアウト処理の脆弱性を修正**（CVE-2026-151049、影響度 high。MFSA 2026-142）
  - 修正版: Firefox 162.0.1
  - 出典: https://www.mozilla.org/en-US/security/advisories/mfsa2026-142/
- Safari: 12 月 15 日以降の新しいセキュリティリリースはありません（最新は 12 月 14 日の Safari 27.3）

### Vite / TypeScript

- **Vite: ネットワークに公開した開発サーバーでリモートからコードを実行できる**（CVE-2026-140097 / GHSA-p4f5-76q4-ffq7、深刻度 critical・CVSS 9.1）
  - 原文: 「By sending an HTTP request to the dev server, a arbitrary code execution was possible.」（開発サーバーに HTTP リクエストを送ることで、任意のコードを実行できた）
  - 影響の条件: 開発サーバーを `--host` または `server.host` の設定でネットワークに公開している場合だけ
  - 影響する版: `>= 8.3.0, < 8.3.7`、`>= 8.2.0, < 8.2.5`、`>= 8.0.0, < 8.1.7`、`>= 7.0.0, < 7.3.8`、`>= 4.0.0, < 6.4.6`（vite-plus は `< 1.5.1`）
  - 修正版: 8.3.7、8.2.5、8.1.7、7.3.8、6.4.6（vite-plus は 1.5.1）
  - 悪用の確認: CISA の KEV（悪用が確認された脆弱性の一覧）に 2026-12-11 から掲載されています
  - 出典: https://github.com/advisories/GHSA-p4f5-76q4-ffq7 、 https://www.cisa.gov/known-exploited-vulnerabilities-catalog

TypeScript の新しい告知はありません。

## 対応チェックリスト

- [ ] `npm ls vite` で版を確かめ、影響する版なら 8.3.7 / 8.2.5 / 8.1.7 / 7.3.8 / 6.4.6 のうち同じ系列の修正版以上へ上げる（vite-plus は 1.5.1 以上）
- [ ] 更新するまでは、開発サーバーの `--host` と `server.host` を外してネットワークに公開しない
- [ ] `npm ls next` で版を確かめ、16.5 系は 16.5.2 以上、15.5 系は 15.5.31 以上へ上げる
- [ ] Chrome が 159.0.8154.107 以上、Firefox が 162.0.1 以上になっているか確かめる

## 出典

- [GitHub Advisory Database: GHSA-p4f5-76q4-ffq7（Vite）](https://github.com/advisories/GHSA-p4f5-76q4-ffq7)
- [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [Next.js: December 2026 Security Release](https://nextjs.org/blog/december-2026-security-release)
- [Chrome Releases: Stable Channel Update for Desktop](https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop_0515809033.html)
- [Mozilla: MFSA 2026-142](https://www.mozilla.org/en-US/security/advisories/mfsa2026-142/)
- [Apple security releases](https://support.apple.com/en-us/100100)
- [Node.js: Vulnerability Reports](https://nodejs.org/en/blog/vulnerability)
- [React Blog](https://react.dev/blog)
