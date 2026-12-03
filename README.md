# Agent Knowhow

**Keep the lessons. Reuse them next time.**

A Claude Code plugin that turns task findings and your corrections into reusable knowledge and skills.

You corrected your agent last week. A new session should be able to use that lesson.
Agent Knowhow keeps the source, consolidates the lesson into a local wiki, and helps the next task use it.
Changes to skill instructions go through evaluation and your review.

[中文说明](README.zh-CN.md) · [Try one existing skill](#try-one-existing-skill) · [How it works](#how-it-works) · [Contribute](#contribute)

![Keep a correction, retain its source, consolidate the lesson, and check reuse in a new session.](skills/skill-creator/assets/images/experience-loop.png)

## Who it is for

You already use Claude Code for repeated work: release notes, weekly reports, research, spreadsheets, or code review.
You want the next task to start from what you learned last time, while keeping the knowledge in files you own.

## Install

Run these in Claude Code:

```text
/plugin marketplace add JonasJoe233/skill-creator
/plugin install skill-creator@skill-creator-marketplace
```

The display name is **Agent Knowhow**. The repository, marketplace, and `skill-creator` skill identifiers stay compatible with earlier installs.
Git sync is off by default. Installation does not automatically retrofit all your existing skills.

## Try one existing skill

Pick one workflow you repeat. Paste this into Claude Code, replacing the skill name:

```text
Use the skill-creator skill to add experience retention to my existing [skill name].
Keep its current behavior. Retain useful findings and corrections with their sources.
Maintain a wiki and read relevant past lessons before the next task.
Show me the proposed changes before applying them. Keep remote Git sync disabled.
```

Then do one real task. If you correct the agent, ask:

```text
Save this correction in this skill's archive and wiki for the next task.
Keep the earlier evidence and explain which conclusion this correction replaces.
```

In a **new conversation**, run a similar task with that skill. Ask the agent to cite the saved lesson and inspect whether the result applies it.
The first win is a source you can inspect and a lesson actually used in the output.
If the same mistake recurs, keep that failed run and improve the reading step.

For example, a weekly report confused a cumulative total with that week's change.
Save the corrected date window and calculation rule. In the next report, check the calculation and its source.
This is an illustrative trial; the project does not claim a measured success rate for it.

## What you can ask

- **“Add experience retention to this skill.”** Keep the workflow and add an archive, wiki, and reading step.
- **“Save this correction for next time.”** Retain the source and correction reason, then update the wiki.
- **“Improve this skill from its past runs.”** Review the evidence, propose instruction changes, and evaluate them.
- **“Which other skill could use this lesson?”** Discover related skills from declared topics and data dependencies.
- **“Create a skill from this workflow.”** Turn an already tested workflow into a reusable skill and check its trigger.

The [retention guide](skills/skill-creator/references/experience-retention.md) defines the first two paths.
The [skill instructions](skills/skill-creator/SKILL.md) include the authoring and evaluation workflow.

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
Use a dedicated skill repository and review [the sync scripts](scripts/) before opting in.
Credential values are passed through the subprocess environment rather than command arguments.

## Developer checks

Python 3.10+ and PyYAML are required for the helper scripts.
The description optimization workflow also needs the `claude` CLI.
Baseline comparisons require subagents; a single run alone does not establish improvement.

From the repository root:

```bash
python3 skills/skill-creator/scripts/quick_validate.py skills/skill-creator
python3 -m unittest discover -s tests -v
```

For related-skill discovery:

```bash
python3 skills/skill-creator/scripts/discover.py your-skill --skills-dir ~/.claude/skills
```

The validator accepts the `tags` extension used by this project's skill format and rejects malformed tag lists.
See [schemas](skills/skill-creator/references/schemas.md) for evaluation data and [the viewer](skills/skill-creator/eval-viewer/) for comparing runs.

## Contribute

Start with a workflow you actually repeat. Share a minimal, anonymized example:
what was corrected, what was retained, and whether a later task used the lesson.
Failed reuse cases are useful: they show where capture, consolidation, routing, or application broke.
Open an [issue](https://github.com/JonasJoe233/skill-creator/issues) or a pull request with the example and your proposed fix.
Keep user archives, credentials, and private work data out of submissions.

## Credits

Adapted from Anthropic's [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator).
The persistent-knowledge design was inspired by Andrej Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).

## License

MIT
