# Agent Knowhow

**让 Agent 复用做过的经验。**

一个 Claude Code 插件。
它把任务中的发现与纠正整理成知识。
后续任务可以继续使用这些知识。
技能规则的更新经过评估和你的审阅。

[English](README.md) · [从一个已有技能开始](#从一个已有技能开始) · [经验如何保留](#经验如何保留) · [一起改进](#一起改进)

![保存纠正与来源，整理成 wiki，在新会话核验是否复用。](skills/skill-creator/assets/images/experience-loop.png)

## 谁适合用

你已经用 Claude Code 做重复工作。
例如周报、发布说明、研究或代码审阅。
你希望下一次任务复用上次的经验。
你也希望这些知识保存在自己的文件里。

## 安装

在 Claude Code 中输入：

```text
/plugin marketplace add JonasJoe233/skill-creator
/plugin install skill-creator@skill-creator-marketplace
```

插件展示名为 **Agent Knowhow**。
仓库名和安装标识沿用 `skill-creator`。
已有安装可以继续使用。
远端 Git 同步默认关闭。
已有技能需要先接入经验保留步骤。

## 从一个已有技能开始

选一个你经常使用的技能。
替换下面的技能名称，再发给 Claude Code：

```text
使用 skill-creator 技能，为我的 [技能名称] 加入经验沉淀。
保留原有功能。
保存任务中的发现、纠正和来源。
维护 wiki，在下次任务前读取有用的经验。
先展示拟议改动，再由我确认应用。
保持远端 Git 同步关闭。
```

接入后，用这个技能完成一次真实任务。
如果你纠正了它，就告诉它：

```text
把这次纠正保存到这个技能的归档和 wiki。
保留旧证据，写明它替代哪条结论。
```

再开一个**新会话**，用该技能做相似任务。
让 Agent 引用旧经验的来源。
检查产出是否应用了这条经验。

第一次验收看两件事：来源可查，产出有用。
如果它还犯同样的错，就保留失败记录。
再检查技能的读取步骤和经验适用范围。

你可以先试一次周报。
例如第一次把累计值误当成了本周变化。
保存正确的日期窗口和计算规则。
下一次核对计算结果，并检查引用来源。
这是试用示例，尚无实测成功率。

## 可以怎么说

- **“给这个技能加入经验沉淀。”** 保留工作流，补归档和读取步骤。
- **“保存这次纠正，供下次任务复用。”** 保存来源和原因，更新 wiki。
- **“根据过去的执行记录改进这个技能。”** 先查证据，再评估规则改动。
- **“这条经验还能给哪个技能使用？”** 根据主题和数据依赖发现关联。
- **“把这套工作流做成技能。”** 整理已用过的步骤，再检查触发效果。

[经验沉淀指南](skills/skill-creator/references/experience-retention.md)描述前两条入口。
[技能主文件](skills/skill-creator/SKILL.md)保留创建与评估流程。

## 经验如何保留

执行归档保存原始证据。
wiki 整理当前知识，并指向来源。
技能在任务前读取有用的知识。
规则更新经过评估，再由你决定是否应用。

不同写入策略分别管理。
文件保存在本地，使用 Markdown 和 Git。

| 文件或工具 | 用途 |
|---|---|
| `raw/YYYY-MM-DD_主题/` | 保存输入、发现、来源和产出。新纠正指向旧证据。 |
| `wiki.md` | 整理经验，标出当前结论及其来源。 |
| `SKILL.md` | 定义工作流和知识读取步骤，控制指令体积。 |
| `meta.md` 与 `discover.py` | 按主题、业务范围和数据依赖发现关联技能。 |
| 评估查看器 | 对照规则改动前后的产出，供你审阅。 |

关联脚本返回文件位置。
技能的读取步骤决定要查哪些经验。
先读 wiki，需要证据时再查 raw。

你可以查看、编辑和迁移这些知识。
保存知识不会重新训练模型。
经验仍可能出错，也可能未被正确应用。
因此需要保留证据，并核对后续产出。
评估支持结构断言和基线对照。
技能更新仍由人审阅。

## 可选 Git 备份

本地经验保留不要求远端仓库。
可选同步钩子可以提交并推送技能文件。
用户主动开启后，钩子才会运行。

在 Claude Code 的插件配置中设置选项。
支持的版本也会在 `/config` 中展示选项。

| 选项 | 默认值 | 用途 |
|---|---|---|
| `syncEnabled` | `false` | 开启 Git 同步钩子。 |
| `skillsDir` | `~/.claude/skills` | 指定需要管理的技能目录。 |
| `proxy` | 空 | Git 联网的可选代理。 |
| `keychainItem` | 空 | 环境变量未提供 `GH_TOKEN` 时的可选钥匙串条目。 |

现有编辑钩子会暂存所属仓库的改动。
随后提交，并在存在上游分支时推送。
推送前可能运行 `git pull --rebase`。
会话开始时的扫描补收 raw 产物。
raw 之外的改动只报告。

如果启用同步，就使用独立的技能仓库。
启用前查看[同步脚本](scripts/)。
凭据通过子进程环境传入。

## 开发者验证

辅助脚本需要 Python 3.10+ 和 PyYAML。
触发优化还需要 `claude` CLI。
基线对照需要子 Agent。
单次运行不能证明技能改进。

在仓库根目录运行：

```bash
python3 skills/skill-creator/scripts/quick_validate.py skills/skill-creator
python3 -m unittest discover -s tests -v
```

查看技能关联：

```bash
python3 skills/skill-creator/scripts/discover.py your-skill --skills-dir ~/.claude/skills
```

校验器支持本项目使用的 `tags` 扩展。
它会拒绝格式错误的标签列表。
评估数据格式见 [schemas](skills/skill-creator/references/schemas.md)。
对照产出可用[评估查看器](skills/skill-creator/eval-viewer/)。

## 一起改进

从你重复使用的工作流开始。
提供一个脱敏的经验复用例子。
说明第一次纠正了什么。
再说明保存了什么，以及下一次是否用上。

复用失败的例子也有价值。
它能帮助定位捕获、整理或读取的问题。
你可以提交 [Issue](https://github.com/JonasJoe233/skill-creator/issues) 或 PR。
不要提交凭据、用户归档和私有工作数据。

## 来源

基于 Anthropic 官方 [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) 改造。
持久知识的设计受 Karpathy [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) 启发。

## 许可

MIT
