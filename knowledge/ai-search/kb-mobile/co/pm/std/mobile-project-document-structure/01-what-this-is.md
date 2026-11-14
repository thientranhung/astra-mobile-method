# Mobile project document structure (the SPARK space) — What this is

> **Chuẩn · Công ty · v1.2 · review · 2026-11-13 · phần 1/14**
> Tóm tắt: Cấu trúc thư mục chuẩn cho tài liệu của một dự án mobile app, lấy từ space SPARK: bốn nhóm Strategy & Management (roadmap, bet, weekly check-in, plan & report), Production (PRD theo ba loại bet/experiment/bug fix, dev spec theo nền tảng, release, QA, checklist nộp store), Business & Growth (UA, monetization IAP & IAA, notification, ASO, store vitals) và Data & Insights (thí nghiệm iOS/Android chia theo Onboarding, Paywall, Feature, Product Page, Ads; research; báo cáo marketing và analytics), cùng 9. Archive. Mỗi thư mục ghi loại tài liệu, skill của plugin viết nó và đã có chuẩn CPO hay chưa; phần cách đọc cấu trúc là suy luận của toolkit, chưa được CPO xác nhận. Tài liệu cũng nối mỗi thư mục với playbook và chuẩn cần đọc trước khi viết, giai đoạn nào của app lấp thư mục nào, và các nguyên tắc chung cho mọi tài liệu (số liệu có nguồn, tiếng Anh đơn giản, đọc chuẩn trước, PM duyệt, giữ mọi version).
> Nguồn: Confluence SPARK (cây thư mục, đọc 2026-11-13) + standards/registry.yaml · Owner: anh Thiện

---
version: "1.2"
status: review
date: 2026-11-13
---

# Mobile project document structure (the SPARK space)

> **Source.** The folder tree is read from the Confluence space **SPARK** (Spark, the first mobile project on the
> standard), created by Hùng Hoàng on 2026-11-09 and read on 2026-11-13. On that date it held 39 folders and no
> documents yet. Which document type goes into which folder, and which plugin skill files it, comes from the
> plugin's `standards/registry.yaml`. **Sections marked "(toolkit's reading)" are inferred from the structure. The
> CPO has not confirmed them.**

## What this is

Every Astraler mobile app gets one Confluence space with the same folder tree. The tree is the team standard for
**where a project document lives**, so anyone can find an app's bets, PRDs, experiments or store reports without
asking. Numbered prefixes (`1.`, `2.1`, …) keep folder titles unique inside a space and keep the order stable.
Skills that file documents find a folder by its title.
