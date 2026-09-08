# Changelog

Format theo [Keep a Changelog](https://keepachangelog.com), version theo [Semantic Versioning](https://semver.org).

## [1.1.0] - 2026-09-08

### Added
- Marketplace `howls-skills` ở root repo (`.claude-plugin/marketplace.json`, track git) khai báo 2 plugin `howls-claude-init` và `howls-teacher` với danh sách skill tường minh: `npx skills add <repo>.git` tìm thấy đủ 8 skill không cần `--full-depth`, màn hình chọn tương tác gom nhóm "Howls Teacher" để bấm một lần lấy cả bộ.
- `claude plugin marketplace add <url repo>` rồi `claude plugin install howls-teacher@howls-skills` dùng được với clone mới; `.claude-plugin/plugin.json` được track lại.

### Changed
- Lệnh cài plugin đổi thành `howls-teacher@howls-skills` (trước là `@howls-teacher-skills`); `install.sh --plugin` đăng ký marketplace root thay vì marketplace con (đã xoá).

### Fixed
- README và `install.sh` ghi đúng tên 8 skill để dùng với `-s`; `howls-teacher-skills` là tên package, không phải tên skill nên `--skill howls-teacher-skills` không cài được.

## [1.0.1] - 2026-09-08

### Fixed
- Frontmatter `math-worksheet/SKILL.md`: description chứa `: ` chưa quote nên YAML parse lỗi, `npx skills add` bỏ qua skill này. Đã bọc trong dấu nháy đơn.
- README: lệnh `npx skills add` phải dùng URL có hậu tố `.git` (server tự host không được CLI nhận là git source) và thêm `--full-depth` để tìm skill trong `howls-teacher-skills/skills/`.

## [1.0.0] - 2026-09-08

### Added
- Skill `howls-signature`: đặt, đổi, xoá, xem chữ ký giáo viên (tên trên header, tên lớp, Zalo, chân trang, font, lề) bằng chat, không cần chạy lệnh.
- `install.sh` cài được nhiều agent cùng lúc qua flag `--agent` lặp lại: `claude-code`, `codex`, `hermes-agent`, `openclaw`, `antigravity`.
- Eval đề 45 phút Toán 6 chương I–II; assertion bố cục trắc nghiệm 1 dòng và dòng họ tên; `inspect_outputs.py` đếm bảng 1×4 / 2×2.
- Trigger eval cho `math-worksheet` (20 câu, 3 lượt) kèm patch harness skill-creator để mỗi worker có project root riêng.

### Changed
- Đổi tên toàn bộ `calcifer` → `howls`: skill `howls-core`, module `howls_docx.py`, config `howls.config.json` / `~/.config/howls/config.json`, env `HOWLS_CONFIG`, plugin `howls-teacher`.
- Cài đặt và config mặc định scope project (`./.claude/skills`, `./howls.config.json`); `-g` mới cài user-level. Chạy `install.sh` trong thư mục repo chuyển sang dev mode symlink.
- Description `math-worksheet` viết lại theo kết quả trigger eval: recall 72% → 94%, precision 100%.
- Trắc nghiệm ngắn in 4 phương án trên 1 dòng; dòng họ tên dài hơn; signature rút còn 1 câu.
- Gộp vào monorepo `howls-skills` cùng `howls-claude-init`, giữ nguyên lịch sử git.

### Fixed
- `points_each` dạng phân số (ví dụ 2/3) in đúng.
- Cảnh báo lời giải trắc nghiệm nhắc chữ cái đáp án chỉ bắt chữ hoa A–D, không bắt nhầm chữ thường trong câu.

## [0.3.0] - 2026-09-08

- Bản đầu: 7 skill `calcifer-core`, `math-knowledge`, `math-mcq`, `math-essay`, `math-worksheet`, `math-lesson-plan`, `math-solver-grader`; `install.sh` / `install.js`; manifest plugin và marketplace; bộ eval 4 test; `docs/HANDOFF.md`.
