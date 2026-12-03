# Agent Knowhow repository rules

This checkout is the public Claude Code plugin.

- README.md and README.zh-CN.md explain the same user promise.
- `.claude-plugin/` contains public metadata and installation identifiers.
- `skills/skill-creator/` contains the skill, its tools, and its retention guide.
- `scripts/` and `hooks/` contain optional Git sync; keep it disabled by default.
- `tests/` contains focused Python regression tests. Run with unittest discovery.
- `docs/index.html` is the public landing page; keep it self-contained and bilingual.
- `docs/development.md` holds the detailed development and sync documentation.
- The public repository is agent-knowhow; legacy plugin identifiers remain compatible.
- Public diagrams live in `skills/skill-creator/assets/images/`.
- User archives belong in their configured skills directory or plugin data directory.
- Never place user archives, credentials, private work examples, or local paths here.
- Keep the plugin name, marketplace name, and skill directory stable for existing users.
- Keep bilingual documentation and the skill file index in sync with new files.
- Do not claim automatic quality improvement without an evaluation result.
- Keep generated previews outside this repository. Do not commit temporary output.

Before publishing, run the skill validator, focused tests, JSON checks, relative-link
checks, and a privacy scan of the working tree and Git history. Inspect new images.
Use the repository's existing human author identity. Do not rewrite Git history.
