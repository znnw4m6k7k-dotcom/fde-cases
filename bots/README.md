# FDE 团队的 Orca 配置

从[团队分工](fde-4/skills/fde-team-roster/SKILL.md)和[派单与模型选择](fde-4/skills/fde-dispatch-and-models/SKILL.md)开始。总指挥负责澄清目标、协调任务和跟进结果，开发与独立验收分开进行。

| 角色配置 | Agent | 职责 | 专用技能 |
| --- | --- | --- | --- |
| [FDE 老大](fde-4/SOUL.md) | codex | 判断范围、派单、跟进与汇报 | [2 项](fde-4/skills/) |
| [FDE 诊断与老板简报](fde/SOUL.md) | antigravity | 背调、访谈拆解、选型、报价与合同草拟 | [5 项](fde/skills/) |
| [FDE 交付总控](fde-2/SOUL.md) | claude | 设计、开发和自测 | [4 项](fde-2/skills/) |
| [FDE 独立验收与复盘](fde-3/SOUL.md) | codex | 演示检查、独立复测与复盘 | [3 项](fde-3/skills/) |

[行业智能体案例调研 Skill](fde/skills/fde-industry-case-research/SKILL.md)覆盖来源核验、案例排序、企业现状查重与脱敏交付。

## 在另一台机器上使用

1. 按各目录的 `bot.example.json` 在 Orca 中创建对应角色，使用本机生成的 ID。示例只保留名称、Agent 和成员字段。保留 Orca 生成的 bot.json、AGENTS.md 和 CLAUDE.md，仓库里的后两份供对照。
2. 将各角色的 SOUL.md 和 skills 复制到对应 Bot 工作目录。已有配置先备份并逐项合并。核对实际目录名与派单目标。
3. 将文中的 `${FDE_ROOT}` 换成私有客户项目目录，`${BRAIN_ROOT}` 换成私有知识库目录，`${PSTACK_ROOT}` 换成可选的 pstack 目录。按本机环境调整 Orca 命令和工具路径。请将客户工作区放在本公开仓库之外。
4. 按需另行准备合同模板、浏览器、转写工具及第三方技能，如 impeccable、shadcn、frontend-design 和 ui-ux-pro-max。模型表是派单候选值，使用前核实账号支持情况。技能中的旧流程与角色配置冲突时，以 SOUL.md 的协作规则 2.0 为准。
5. 用虚构业务跑一次派单、交付、退回和复验，核对回执、实际执行模型和证据。对外报价、承诺或交付前由负责人确认。

公开版不含凭证、个人标识、私有头像、客户文件、会话和记忆。请勿将运行中的 Bot 目录直接同步到这里。
