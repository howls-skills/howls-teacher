# howls-teacher

Package skill độc lập; marketplace `howls-skills` ở repo riêng: https://scm.howlpendragon.io.vn/howls-skills/howls-skills.git.

## Nguồn version

- `package.json` → `version`; luôn sync `.claude-plugin/plugin.json`.
- Sau khi release: sync `version` của entry `howls-teacher` trong `.claude-plugin/marketplace.json` của repo marketplace.

## Quy tắc bump version + changelog (bắt buộc)

- Mọi commit sửa nội dung ⇒ cùng commit đó nâng version + thêm mục `CHANGELOG.md`. Không bump khi chỉ sửa `CLAUDE.md`, `.gitignore`.
- Semver: patch = fix, docs, refactor không đổi hành vi; minor = thêm skill/reference/flag/tính năng, đổi hành vi tương thích ngược; major = đổi schema JSON, tên config/env, tên skill, flag CLI, hành vi mặc định.
- Nhiều thay đổi một commit ⇒ lấy mức cao nhất, bump một lần.
- Mục changelog: `## [x.y.z] - YYYY-MM-DD` (ngày hôm nay, ISO), nhóm `### Added / Changed / Fixed / Removed`, mỗi dòng nói việc gì thay đổi cho người dùng.
- Sau khi commit: `git tag v<version>`.
- Commit message theo Conventional Commits, tiếng Việt.
