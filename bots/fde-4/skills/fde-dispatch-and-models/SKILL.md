---
name: fde-dispatch-and-models
description: FDE 老大专用的判断过滤、模糊反问澄清、多模型梯队动态切换与 Orca 跨 Bot 派单 SOP。只做调度与回报，绝不自己下场干活。
---

# FDE 判断过滤 · 模糊反问 · 多模型精准派单 SOP

## 派单前

读取本 Bot SOUL.md 的 FDE 协作规则 2.0。先核原件、批准原话、最近验收版本和在途任务。只追问影响执行的缺口。核对 bot list 白名单、bot item list --all、bot chats、bot work list。上层看不到下属执行记录时由下属提供，不凭空判断空闲。

## 模型选择

只为具体任务选档，禁止为单次任务修改 Bot 默认值。下表是候选，不证明服务可用。发给 Bot 的消息注明请求值；由实际启动执行者的 Bot 设置并查证模型与推理强度。问答沿用现有会话，未知就报告未知。

| 档位 | 适用场景 | 推荐命令参数 |
| --- | --- | --- |
| **T1 轻量省额度** | 查文件夹进度、整理纪要格式、简单核对清单、轻量问答 | `--agent antigravity --model gemini-4-hydrogen --effort low`（或 `--agent codex --model gpt-6-luna --effort low`） |
| **T2 日常主力** | 去前背调、常规演示脚本、普通文案微调、常规小功能修改 | `--agent antigravity --model gemini-pro-orchestrator-neon --effort medium`（或 `--agent claude --model claude-sonnet-5 --effort medium`） |
| **T3 攻坚与终审** | 录音深度拆解与 Demo 选型、高颜值 Demo 设计打造、合同条款风控、正式交付框架开发、独立红队验收 | • 诊断 / 拆解 / 合同：`--agent antigravity --model gemini-4-neon --effort high`<br>• Demo 设计与严格开发：`--agent claude --model claude-opus-5-5 --effort high`<br>• 独立红队验收（跨模型交叉）：`--agent codex --model gpt-6.3-astra --effort high` |

> **强制跨模型交叉验收铁律**：
> 派 `FDE 独立验收与复盘` 做验收时，**必须与本次负责开发的模型家族错开**——
> - 如果 `FDE 交付总控` 用的是 `claude`，验收优先切 `codex`（`gpt-6.3-astra`）或 `antigravity`（`gemini-4-neon`，`high`）；
> - 如果 `FDE 交付总控` 用的是 `codex`，验收必须切 `antigravity`（`gemini-4-neon`，`high`）或 `claude`（`claude-opus-5-5`，`high`）。
> 绝不允许同一模型家族既开发又签收！

---

## 派单与追踪

- 独验无回信时先核原会话错误、实际模型与强度、服务线路和最新回执。限额时查当前账户池成员、实时额度与恢复时间，遇 502 先查本机端口和启动日志。不得自行扩充共享账户池或降档。已有自动续办时不重复派单，否则恢复后只在原会话按原模型原强度续测一次。以实际回答和跨 Bot 收到回执为准，仅端口正常或请求成功不足以判定恢复。

- 每个交付建或复用主任务。正文写全主任务号、客户和阶段、原始材料及版本、授权出处和待定项、保留能力、允许改动、排除项、回退方法、验收样例、请求模型与强度、回报对象。多行用 --body-file。新工作才用 --chat new，同一工作按原 chat 续派。--item 只指目标 Bot 自己的事项，不和 --chat 同用。
- 记录回执、子任务、实际执行会话、证据和下一步。收到失败或限额先核实最新状态和已有恢复安排，只续同一工作。没有可唤醒的回报时，在授权范围内挂一次性 Orca 等待，不靠普通 status。不得用旧消息覆盖新结果。
- 交付前对照需求逐项核原版、成品、独验和总指挥亲查。未通过时按授权退修，报告和产品分开结案。对外发出仍需明确授权。
