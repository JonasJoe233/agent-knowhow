# Agent Knowhow: development and operations

[Website](https://jonasjoe233.github.io/agent-knowhow/) · [README](../README.md)

## How it works

The archive keeps execution evidence. The wiki holds current, consolidated knowledge.
A skill reads the relevant knowledge before a task; proposed instruction changes are evaluated and reviewed.
These write policies are kept separate, with local Markdown and Git as the storage substrate.

| File or tool | Purpose |
|---|---|
| `raw/YYYY-MM-DD_topic/` | Preserve a run's input, findings, sources, and useful outputs. New corrections link to earlier evidence. |
| `wiki.md` | Consolidate past runs and point to the current conclusions and their sources. |
| `SKILL.md` | Define the workflow and when to read its knowledge. Keep executable instructions compact. |
| `meta.md` + `discover.py` | Find other skills that share topics, product scope, or declared data dependencies. |
| Evaluation viewer | Compare a proposed skill change with a baseline and review the outputs. |

Discovery returns related files; the reading instructions tell the agent what to consult.
Read the wiki first and inspect raw evidence when needed. Carrying every past run in context is not the goal.

Knowledge is editable, inspectable, and portable. The model is not being retrained.
A saved lesson can still be wrong or fail to apply, so retain evidence and check the result.
The evaluation workflow supports assertions and baseline comparisons; human judgment decides whether changes ship.

## Optional Git backup

Local knowledge retention works without a remote repository.
The optional sync hooks can commit and push files in your configured skills directory.
They remain disabled unless you opt in.

Configure these options in Claude Code's plugin configuration. Non-sensitive options also appear in `/config` on supported versions:

| Option | Default | Purpose |
|---|---|---|
| `syncEnabled` | `false` | Enable the Git sync hooks. |
| `skillsDir` | `~/.claude/skills` | Directory containing the skills you manage. |
| `proxy` | Empty | Optional proxy for Git network access. |
| `keychainItem` | Empty | Optional macOS Keychain item used when `GH_TOKEN` is absent. |

When enabled, the edit hook stages changes in the owning Git repository, commits them, and pushes a branch with an upstream.
That worker currently stages the repository's changes and may run `git pull --rebase` before pushing.
The session-start sweep catches generated files under `raw/` and reports other changes.
Use a dedicated skill repository and review [the sync scripts](../scripts/) before opting in.
Credential values are passed through the subprocess environment rather than command arguments.

## Developer checks

Python 3.10+ and PyYAML are required for the helper scripts.
The description optimization workflow also needs the `claude` CLI.
Baseline comparisons require subagents; a single run alone does not establish improvement.

From the repository root:

```bash
python3 skills/skill-creator-with-wiki/scripts/quick_validate.py skills/skill-creator-with-wiki
python3 -m unittest discover -s tests -v
```

For related-skill discovery:

```bash
python3 skills/skill-creator-with-wiki/scripts/discover.py your-skill --skills-dir ~/.claude/skills
```

The validator accepts the `tags` extension used by this project's skill format and rejects malformed tag lists.
See [schemas](../skills/skill-creator-with-wiki/references/schemas.md) for evaluation data and [the viewer](../skills/skill-creator-with-wiki/eval-viewer/) for comparing runs.

## Contribute

Start with a workflow you actually repeat. Share a minimal, anonymized example:
what was corrected, what was retained, and whether a later task used the lesson.
Failed reuse cases are useful: they show where capture, consolidation, routing, or application broke.
Open an [issue](https://github.com/JonasJoe233/agent-knowhow/issues) or a pull request with the example and your proposed fix.
Keep user archives, credentials, and private work data out of submissions.

