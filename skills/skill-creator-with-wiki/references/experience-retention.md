# Experience retention / 经验沉淀

The goal is a later task that cites and applies an earlier lesson.
A new archive alone is not proof of reuse.

## Start with one existing skill

1. Identify the user's target skill and its writable directory. Read its `SKILL.md`,
   existing rules, `wiki.md`, and relevant references before proposing changes.
   Use the configured skillsDir. Plugin-owned memory goes in
   `${CLAUDE_PLUGIN_DATA}/skill-creator-with-wiki/`, never in the installed plugin cache.
2. Show the proposed edits and ask the user to review them before changing that
   skill's instructions. Keep its current behavior and explicit permission boundaries.
3. Add an archive closing step if missing. Each run writes a dated `raw/` entry
   with `input.md`, `summary.md`, sources, and the useful result. Keep previous
   entries intact; link a correction to the earlier entry rather than rewriting evidence.
4. Add a reading step near the start of that skill: read its wiki and relevant past
   conclusions before executing. Consult raw evidence when the current task needs it;
   never load the entire archive by default.
5. If cross-skill reuse is needed, add `meta.md` with topics, product_scope,
   data_produces, and data_consumes. Run the bundled `scripts/discover.py` with
   `--skills-dir` set to the user's actual skills directory. Inspect the returned
   wiki paths and load only the relevant knowledge. Do not ask the model to read
   every Markdown file listed under raw.
6. Run the bundled `scripts/quick_validate.py` on the changed skill. For a change
   to its task behavior, use the evaluation workflow in `SKILL.md` and have the user
   review the outputs. Keep remote Git sync disabled unless separately opted in.

## Save a correction from this task

Find the exact correction, its scope, and its source in the current conversation.
If the user has not identified the target workflow, ask which skill owns the lesson.
Do not copy credentials, unrelated personal details, or unverified assertions.

Write a new archive containing what changed, why, and what earlier conclusion it
supersedes. Link the archive from the wiki. Update the wiki's current guidance and
retain a pointer to the earlier evidence. If a change to `SKILL.md` is needed, propose
it and evaluate it before applying it; storing knowledge and changing instructions
are separate actions.

## Check the first reuse

Run a similar real task in a new conversation. Ask for the earlier lesson's source
and inspect whether the output follows it. If the result still repeats the mistake,
record that failure and inspect the reading step, scope, and trigger instead of
claiming the skill improved.

A small public example: produce a weekly change summary. The first run is corrected
because a cumulative total was mistaken for the week's change. Archive the source and
correction. In the next run, check the date window, distinguish totals from changes,
and cite the saved lesson. This is an illustrative trial, not a measured success rate.

## 中文入口

- “给我的周报技能加入经验沉淀”：从上方已有技能接入流程开始。
- “保存这次纠正，供下次任务复用”：保存来源和修改原因，更新 wiki。
- “根据上次经验改进这个技能”：先查证据，再用主文件的评估流程。
- “这条经验还能供哪个技能使用”：运行关联发现，再读有用的 wiki。

如果写入权限或目标路径不明确，就先确认。
如果旧结论被推翻，就保留旧证据，并标明替代关系。
如果没有真实复用结果，就只报告归档完成。
