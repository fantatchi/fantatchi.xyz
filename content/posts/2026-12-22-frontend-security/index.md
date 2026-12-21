---
title: "Safari 27.3.1 で脆弱性 2 件を修正、更新を"
date: 2026-12-22T05:58:14+09:00
draft: false
tags: ["frontend-security", "browser"]
categories: ["security-news"]
hiddenInHomeList: true
ShowToc: true
alertLevel: "medium"
---

> **警戒度: 中** — 今週中に更新を予定してください

## 今日の要点

- Apple が 12 月 21 日に Safari 27.3.1（macOS Sequoia・macOS Tahoe 向け）を公開し、脆弱性 2 件（CVE-2026-114015 / CVE-2026-145443）を修正しました
- 1 件は証明書の検証の不備で、通信経路上の攻撃者に通信を傍受されるおそれがあります。もう 1 件は Private Relay（Apple の IP アドレス秘匿機能）を有効にしていても、Web サイトに IP アドレスを知られるおそれがあるものです
- Node.js・npm・React・Next.js・Vite・TypeScript、主要言語・基盤には対象となる新しい告知はありませんでした

## 分野別

### Node.js / npm

更新なし

### React / Next.js

更新なし

### ブラウザ

- **Safari: Safari 27.3.1 でセキュリティ修正 2 件**（CVE-2026-114015 / CVE-2026-145443。深刻度・CVSS は公式の告知に記載がありません）
  - CVE-2026-114015（boringssl）: 原文の影響は「An attacker in a privileged network position may be able to intercept network traffic」（通信経路上の特権的な位置にいる攻撃者が、ネットワーク通信を傍受できるおそれがある）。説明は「A certificate validation issue was addressed with improved certificate validation.」（証明書の検証の問題を、検証の改善で修正した）
  - CVE-2026-145443（WebKit、WebKit Bugzilla 336615）: 原文の影響は「A website may be able to determine a user's IP address with Private Relay turned on」（Private Relay を有効にしていても、Web サイトが利用者の IP アドレスを特定できるおそれがある）。説明は「An information disclosure issue was addressed with improved state management.」（情報漏えいの問題を、状態管理の改善で修正した）
  - 対象: 原文は「macOS Sequoia and macOS Tahoe」。影響する版の範囲は公式の告知に記載がありません
  - 修正版: Safari 27.3.1
  - 悪用の確認: 公式の告知に記載がありません。CISA の KEV（悪用が確認された脆弱性の一覧）にも載っていません
  - 出典: https://support.apple.com/en-us/150293
- Chrome: 前回以降、安定版（Desktop）の新しいセキュリティ更新はありません
- Firefox: 12 月 16 日以降の新しいセキュリティ告知はありません（最新は 12 月 15 日の MFSA 2026-142）

### Vite / TypeScript

更新なし

### 全体にかかわるもの

更新なし

## 対応チェックリスト

- [ ] macOS Sequoia・macOS Tahoe で Safari を使っていれば、Safari のメニュー「Safari について」で版を確かめ、27.3.1 以上へ更新する

## 出典

- [Apple: About the security content of Safari 27.3.1](https://support.apple.com/en-us/150293)
- [Apple security releases](https://support.apple.com/en-us/100100)
- [GitHub Advisory Database](https://github.com/advisories)
- [Node.js Vulnerability Feed](https://nodejs.org/en/feed/vulnerability.xml)
- [Next.js Blog](https://nextjs.org/blog)
- [React Blog](https://react.dev/blog)
- [Chrome Releases](https://chromereleases.googleblog.com/)
- [Mozilla Foundation Security Advisories](https://www.mozilla.org/en-US/security/advisories/)
- [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [NVD（National Vulnerability Database）](https://nvd.nist.gov/)
