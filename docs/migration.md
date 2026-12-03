# Agent Knowhow 2.0: distinct plugin and skill names

The old package used the same skill name as the official skill-creator.
Version 2.0 uses distinct identifiers:

| Component | 1.x | 2.0 |
|---|---|---|
| Marketplace | skill-creator-marketplace | agent-knowhow-marketplace |
| Plugin | skill-creator | agent-knowhow |
| Skill | skill-creator | skill-creator-with-wiki |
| Explicit call | /skill-creator:skill-creator | /agent-knowhow:skill-creator-with-wiki |

New installations use:

```text
/plugin marketplace add JonasJoe233/agent-knowhow
/plugin install agent-knowhow@agent-knowhow-marketplace
/agent-knowhow:skill-creator-with-wiki
```

## If you installed the old package

Keep the official skill-creator if you use it. Identify the old **Jonas** plugin
by its marketplace before disabling it; do not remove the official skill by name.
In `/plugin`, disable `skill-creator@skill-creator-marketplace`, then add and install
the package above. If the old marketplace is still registered under `skill-creator-marketplace`,
remove that marketplace entry in `/plugin` before adding the new catalog. This
removes a catalog registration; do not delete your archived knowledge. Restart the session after installation so the
new skill is loaded.

User-created skills and their raw/wiki files in your configured skills directory
stay where they are. Plugin-owned state lives in a different plugin data directory
after the rename. This release does not move or delete old archives or Git-sync
configuration. Keep them until you review any migration you need. The new plugin's
Git sync defaults to off.

## 中文

新技能名为 `skill-creator-with-wiki`。
明确调用为 `/agent-knowhow:skill-creator-with-wiki`。
官方 `skill-creator` 可以继续保留。

如果装过旧版，就先在 `/plugin` 找到 Jonas 的旧插件。
用市场名 `skill-creator-marketplace` 区分它。
停用旧插件，再按上方命令安装新版。
如果旧市场仍注册，就在 `/plugin` 移除旧市场条目。
再添加新市场，保留已有知识归档。
安装后重开会话，加载新技能。

用户技能目录里的 raw 和 wiki 保持原位。
插件自身的数据目录会随新插件标识变化。
本版本不移动或删除旧归档。
新版远端同步默认关闭。
迁移旧归档和同步设置前，先查看并保留旧数据。
