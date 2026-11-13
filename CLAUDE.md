# howls-teacher

Standalone skill package; the `howls-skills` marketplace lives in its own repo: https://github.com/howls-skills/howls-skills-marketplace.git.

## Version source

- `package.json` → `version`; always sync `.claude-plugin/plugin.json`.
- After a release: sync the `version` of the `howls-teacher` entry in `.claude-plugin/marketplace.json` of the marketplace repo.

## Version bump + changelog rules (mandatory)

- Every commit that changes content ⇒ the same commit bumps the version and adds a `CHANGELOG.md` entry. No bump when only `CLAUDE.md` or `.gitignore` changes.
- Semver: patch = fix, docs, refactor with no behaviour change; minor = new skill/reference/flag/feature, backward-compatible behaviour change; major = changing a JSON schema, a config/env name, a skill name, a CLI flag, or default behaviour.
- Several changes in one commit ⇒ take the highest level, bump once.
- Changelog entry: `## [x.y.z] - YYYY-MM-DD` (today, ISO), groups `### Added / Changed / Fixed / Removed`, each line says what changed for the user.
- After committing: `git tag v<version>`.
- Commit messages follow Conventional Commits, in Vietnamese.

## Conventions

- CLAUDE.md in English; README + CHANGELOG follow DOC_LANG (Vietnamese); commit messages Conventional Commits in Vietnamese; skill content (SKILL.md, references, templates) stays in Vietnamese, not translated.
