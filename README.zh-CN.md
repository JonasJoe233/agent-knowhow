# Agent Knowhow

**让 Agent 复用做过的经验。**

这次你纠正了口径。下次又要解释一遍。
Agent Knowhow 把任务中的发现与纠正留下来。
让它们成为下一次任务的起点。

**[打开官网，看看怎么用](https://jonasjoe233.github.io/agent-knowhow/)** · [English](README.md)

[![Agent Knowhow 官网：让 Agent 复用做过的经验。](docs/preview.png)](https://jonasjoe233.github.io/agent-knowhow/)

## 干过的活，留得下经验

有效的做法，接口的坑，和你的纠正。
这些发现不该只留在聊天里。
保存来源，整理结论，下次执行前再读。
一项工作确认的知识，也能给另一项工作使用。

知识保存在你的文件里。
你可以查看、修正、备份和迁移。
技能规则的更新经过评估和你的审阅。

## 从一个已有技能开始

在 Claude Code 中安装：

```text
/plugin marketplace add JonasJoe233/agent-knowhow
/plugin install agent-knowhow@agent-knowhow-marketplace
```

安装后使用下方完整命令，调用带 wiki 的技能。

然后，把这段话发给 Claude Code：

```text
/agent-knowhow:skill-creator-with-wiki 为我的 [技能名称] 加入经验沉淀。
保留原有功能。
保存任务中的发现、纠正和来源。
维护 wiki，在下次任务前读取有用的经验。
先展示拟议改动，再由我确认应用。
保持远端 Git 同步关闭。
```

用这个技能做一次任务，保存一条纠正。
再开新会话，做相似任务。
检查它引用的来源，以及产出是否用上旧经验。

**[看使用例子，复制接入提示词](https://jonasjoe233.github.io/agent-knowhow/#start-zh)**

## 把你的使用例子带回来

第一次纠正了什么，下一次有没有用上？
成功和失败的例子，都能帮助改进经验复用。
[分享使用例子](https://github.com/JonasJoe233/agent-knowhow/issues)，或提交修改。
不要提交私有工作数据。

[经验沉淀指南](skills/skill-creator-with-wiki/references/experience-retention.md) · [开发与可选 Git 同步](docs/development.md) · [旧版迁移](docs/migration.md)

基于 Anthropic [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) 改造。
受 Karpathy [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) 启发。MIT。
