# Agent Knowhow

**Keep the lessons. Reuse them next time.**

You corrected your agent last week. A new session should start with that lesson.
Agent Knowhow turns task findings and your corrections into knowledge the next task can use.

**[Explore the website](https://jonasjoe233.github.io/agent-knowhow/#start-en)** · [中文](README.zh-CN.md)

[![Agent Knowhow website: keep the lessons and use them next time.](docs/preview-en.png)](https://jonasjoe233.github.io/agent-knowhow/)

## What stays after a task?

The useful approach. The API quirk. The correction you do not want to explain again.
Keep their sources, consolidate the lessons, and let the next task consult them.
Related skills can reuse what another workflow has already learned.

The knowledge stays in your files. You inspect it, revise it, and take it with you.
Changes to skill instructions go through evaluation and your review.

## Start with one skill

Install inside Claude Code:

```text
/plugin marketplace add JonasJoe233/agent-knowhow
/plugin install agent-knowhow@agent-knowhow-marketplace
```

Use the full command below to invoke the wiki-enabled skill explicitly.

Then ask Claude Code:

```text
/agent-knowhow:skill-creator-with-wiki Add experience retention to my existing [skill name].
Keep its current behavior. Save useful findings and corrections with their sources.
Maintain a wiki and read relevant lessons before the next task.
Show proposed changes before applying them. Keep remote Git sync disabled.
```

Try one task and retain one correction. In a new conversation, do a similar task.
Ask for the earlier source and check whether the output applies the lesson.

**[See the example and copy the prompts](https://jonasjoe233.github.io/agent-knowhow/#start-en)**

## Bring back a real example

What did you correct? What did the next run use? Where did reuse fail?
[Share a use case](https://github.com/JonasJoe233/agent-knowhow/issues) or propose a fix.
Keep private work data out of submissions.

[Retention guide](skills/skill-creator-with-wiki/references/experience-retention.md) · [Development and optional Git sync](docs/development.md) · [Migrate from 1.x](docs/migration.md)

Adapted from Anthropic [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator), inspired by Karpathy [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). MIT.
