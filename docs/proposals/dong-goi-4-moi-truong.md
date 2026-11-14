# Đóng gói cho bốn môi trường Claude: bản nháp 1

Ngày 2026-11-12. Bảng dưới đối chiếu từ tài liệu chính thức của Anthropic (một agent đọc, xem ngày 2026-11-12). Ô ghi "chưa rõ" là chỗ tài liệu không nói, cần thử thật.

## Môi trường nào chạy được gì

| | claude.ai (web) | Cowork | Claude Code desktop | Claude Code CLI |
|---|---|---|---|---|
| MCP từ xa (HTTP, đăng nhập) | Có. Owner thêm một lần cho cả tổ chức | Có | Có | Có |
| MCP chạy trên máy (Python, npx) | Không | Một phần: chỉ khi phiên chạy trên máy người dùng | Có | Có |
| Skill | Có (tải file zip lên) | Có | Có | Có |
| Plugin | Một phần: chỉ skill, lệnh và MCP từ xa | Có, gần đủ | Có | Có, đủ |
| Hook đầu phiên | Không | Có hook; riêng SessionStart chưa rõ | Có | Có |
| Subagent | Không | Có | Có | Có |
| Gọi skill bằng `/` | Có | Có | Có | Có |
| Đọc ghi file trên máy | Không | Chưa rõ (tác vụ chạy trong máy ảo) | Có | Có |
| Biến `${CLAUDE_PLUGIN_ROOT}` | Chưa rõ | Chưa rõ | Có | Có |

Định dạng plugin của Cowork và Claude Code là một. Plugin cài ở tài khoản thì đồng bộ sang Claude Code; cài bằng CLI thì chỉ nằm trên máy đó.

Nguồn: `claude.com/docs/plugins/platform-support`, `claude.com/docs/cowork/guide/plugins`, `claude.com/docs/skills/how-to`, `code.claude.com/docs/en/plugins/components`, `code.claude.com/docs/en/mcp`, `code.claude.com/docs/en/desktop`, và bài hỗ trợ về custom connector dùng remote MCP.

## Kết luận

1. **Không cần viết hai bản plugin.** Một plugin phục vụ được CLI, Claude Code desktop và Cowork. Cowork cần thử thật bốn điểm:
   - hook SessionStart có chạy không;
   - `${CLAUDE_PLUGIN_ROOT}` có được thay trong `.mcp.json` không;
   - máy có `uv` và `npx` không;
   - có ghi được vào `~/.claude-astraler-pm` không.
2. **claude.ai chỉ dùng được skill và MCP từ xa.** Skill nào gọi tool của server Python trên máy sẽ hỏng ở đó. Muốn dùng đủ thì phải đưa các tool đó lên server từ xa. Đây là thay đổi kiến trúc, không phải đóng gói lại.
3. **KB không vướng gì.** Nó đã là MCP từ xa, nên Owner thêm một lần là claude.ai và Cowork đều dùng được. Thiết kế "đội dự án chỉ cần MCP" vì vậy chạy được ở cả bốn môi trường.
4. **Lưu ý khi đóng gói.** Plugin sạch có khoảng 100 file. Nếu gói kèm `.venv` và `node_modules` thì thành hơn 6.700 file, vượt giới hạn 5.000 file của plugin.

## Cây thư mục sau khi sửa

> **Đã thay.** Cây dưới đây là bản phác cũ. Bản đã chốt và đã dựng (bước 1, 2026-11-12) nằm trong `actor-va-thu-muc.md` (nay ở `docs/history/` của repo astraler-knowledge-plugin): `kb-template/` nằm trong gói PM, và có thêm gói `astraler-mobile-team`.

```
astraler-mobile-pm/
├── kb/                          hạ tầng KB dùng chung (Worker, sync, eval)
├── kb-template/                 mẫu master cho KB dự án (mới)
│   ├── template/                kb.yaml, README, các sổ rỗng
│   ├── scripts/                 hash theo mục, kiểm định dạng, đẩy lên Worker
│   └── agents/kb-keeper.md
├── plugins/
│   └── astraler-mobile-pm/      MỘT plugin cho CLI, desktop và Cowork
└── docs/
```

So với bản phác trước, bỏ `skills-src/` và bản plugin riêng cho Cowork. Gói riêng cho dev và designer cũng không cần: họ chỉ cài MCP của KB.

## Hai hướng cho claude.ai

| Hướng | Việc phải làm | Được gì |
|---|---|---|
| A. Chỉ skill | Xuất file zip skill từ plugin | PM dùng được các skill viết tài liệu; không có tool, không có manifest dự án |
| B. Đưa tool lên server từ xa | Chuyển manifest dự án và các tool cần thiết vào Worker chung | Dùng đủ ở cả bốn môi trường; bỏ được phụ thuộc vào `uv` trên máy |

Hướng B hợp với Worker chung đã chốt: manifest dự án nằm cạnh KB dự án. Đây là việc lớn, nên làm sau khi KB dự án chạy ổn.

## Còn mở

- Thử plugin trên Cowork (bốn điểm ở trên).
- Anh Thiện chọn hướng A hay B cho claude.ai, và có cần ngay không.
- Repo plugin là repo riêng tư; Cowork lấy plugin từ GitHub riêng tư thì cần cài Claude GitHub App.
