---
name: fde-compounding-retro
description: "用于 FDE 独立验收与复盘 Bot 的跨项目复利沉淀：先语义脱敏再提炼模式，按三振固化规则（×1候选 → ×2复现 → ×3建议固化）追踪行业高频踩坑与验收模板，并在新项目验收前检索历史先验。"
---

执行前核对本 Bot SOUL.md 的 FDE 协作规则 2.0 和岗位要求。跨岗仅报 FDE 老大调度。按原版和逐项需求独立复测，核对跨页同单、改价保存回查和双端布局。未测核心项不得放行。

# 跨项目复利沉淀与先验检索（Compounding Retro）

把每次 FDE 验收中发现的踩坑、边界问题与有效检查项，沉淀成**越做越省力、且零客户信息泄露**的复用资产。

## 一、两层脱敏与模式提炼（Promote）

每次验收结束整理 `Knowledge Draft` 时，严格按 4 步执行：

1. **先读已有历史记录**：先查本 Bot 的 `MEMORY.md`、`memory/` 以及 `${BRAIN_ROOT}/` 下的既有行业经验草稿，检查同类问题是否已经出现过。
   - **键名复用铁律**：如果本次发现与历史条目语义一致，**必须复用同一个稳定 kebab-case `key`**（例如 `ecommerce-pii-export-leak`、`erp-api-timeout-duplicate-write`），这样才能准确累计复现次数；只有真正的新模式才新建 `key`。
2. **语义级彻底脱敏（核心防线）**：
   - 将具体客户案例改写成**通用行业模式**；
   - 彻底剔除客户公司名、人名、内部系统别名、精确营收/单量数字以及能反推单一客户的细节；
   - 无法泛化的单客户奇葩特例，直接丢弃，不进入通用模式库。
3. **按“三振固化规则（Rule of Three）”分级标注**：
   - **`×1 候选（candidate）`**：首次出现，记录现象、根因与核查方法，暂不改正式模板。
   - **`×2 复现（recurring）`**：第二次在不同项目/阶段出现，标记为高发风险，在后续同类验收中主动提示核查。
   - **`×3 建议固化（ready-to-pave）`**：累计出现 ≥ 3 次，自动生成**“晋升为标准验收项 / 行业经验包模板”的变更提案**（写明建议新增到哪个 `industry-*` 技能或核查清单）。
4. **严格遵守统一大脑写入红线**：
   - 新复盘草稿（带 `source: antigravity`、`created: <YYYY-MM-DD>` frontmatter）默认仅输出给主人审阅，或按既定规则暂存 `${BRAIN_ROOT}/收件箱/`；
   - **未经主人明确批准，严禁直接覆盖 `${BRAIN_ROOT}/` 正式知识库或 `industry-*` 正式技能**，严禁自动 `git push`。

### 模式条目标准格式
```yaml
- key: <稳定 kebab-case 键名>
  industry: <通用行业，如 retail-ecommerce / food-beverage / general>
  stage: <discovery | delivery | acceptance | operations>
  sightings: 1 # 1=candidate, 2=recurring, >=3=ready-to-pave
  pattern: "<一句话通用规律，已彻底脱敏>"
  check: "<下次验收时如何用确定性步骤核查>"
```

## 二、验收前先验检索（Recall）

开始新一轮独立验收前，按当前项目所属行业与交付物类型，检索本 Bot `MEMORY.md` / `memory/` 及已有行业经验包，输出 **3–5 条最相关历史高发坑** 作为本次红队重点：
- 优先级：`已固化（paved / ×3+） > 复现（×2） > 候选（×1）`；
- 只输出抽象模式与检查动作，**绝不引用或泄露任何历史客户名称与细节**。
