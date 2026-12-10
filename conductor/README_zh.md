# Conductor v2 — 面向前沿大模型的通用规范与架构工程操作系统

[English Documentation (README.md)](./README.md)

> **对齐结果与不变量，在里程碑内彻底释放模型智能，用外部客观裁判验证一切。**

**Conductor v2**（`nooooocato/conductor`）是面向当代高智商编码智能体（**Antigravity**、**Claude Code** 及兼容 `AGENTS.md` 的各类宿主）重构的**全领域通用、实证驱动（Spec + Evidence Driven）**工程工作流插件。

旧版 Conductor 诞生于早期弱模型与 Web CRUD 场景：充满冗长的“20 问”请示循环、全量塞入上下文的 Token 浪费、微观到私有函数名的任务拆解、每做一步都要拆成两次提交（代码提交 + `conductor(plan)` 提交）的噪音，以及脱离实际的“所有胶水代码必须写 Mock 凑够 80% 单测覆盖率”教条。在当代聪明的大模型与硬核工程项目（图形/游戏引擎、编译器、操作系统/底层库、分布式后端、AI/科学计算、SDK 或现代全栈应用）中，旧脚手架非但不能提效，反而锁死了模型的跨层设计与自治深潜能力。

Conductor v2 将在 [`VoxelC`](https://github.com/nooooocato/VoxelC) 高强度实战中锤炼出的工程精神抽象为一套**零领域偏见**的通用体系：**渐进式上下文披露、决策三态新陈代谢、结果里程碑颗粒度、无偏子智能体阶段验证（`E2A`）、单变量科学爬山（`hillclimb`）与全脑多视角决策议会（`council`）**。

---

## 核心进化对比（旧版 v0.3 vs. Conductor v2）

| 维度 | 旧版 Conductor (v0.3) | Conductor v2 (`nooooocato/conductor`) |
| :--- | :--- | :--- |
| **领域适用性** | 重度偏向 Web/移动端 CRUD 与 Firebase/GCP | **100% 领域无关**：底层系统、GPU/引擎、编译器、AI/数值、后端、SDK、Web/CLI 自适应 |
| **上下文加载** | 每次命令全量硬塞所有文档与全部风格指南 | **渐进式按需披露**：轻量跨平台 `AGENTS.md`（`<=60` 行）+ `conductor/index.md` 按需懒加载 |
| **架构记忆与防腐** | 静态 `product.md` + 扁平 `tracks.md` 列表 | **三层决策新陈代谢**：Tier-1 `architecture-paradigms.md`（宪法+CI）→ Tier-2 `decisions/ACTIVE.md`（`<=15` 条前瞻契约 + `Kill-Switch`）→ Tier-3 Track `spec.md` 唯一阈值源 |
| **规划与提交粒度** | 微观步骤管控 + 每小步双次仪式性提交 | **结果里程碑（Outcome Milestone）**（锁定可观测结果、不变量与门禁）+ **单次原子提交**（代码 + `plan.md` 合一 + `git notes`） |
| **验证哲学** | 一刀切要求单测 Mock 与全模块 >80% 覆盖 | **分层比例验证（`L0`–`L4`）+ 外部客观裁判**，严格执行**校验层开销与性能测量的物理隔离** |
| **阶段门禁体验** | 每个中间 Phase 都停下来让人肉跑固定模板 | **无偏干净上下文 `E2A` 验证**自动放行中间阶段；**仅在最终阶段（或前提被证伪时）请求人类签字** |
| **重大架构抉择** | 单模型顺从附和用户倾向（容易和稀泥） | **`conductor-council` 全脑议会**：Round-0 零观点事实包 → 盲评首轮三席（务实构建 / 10× 破题 / 实证红队证伪，“以动词分席、零视野盲罩”）→ 禁止和稀泥合成 → 前台上下文防火墙 |
| **性能/指标调优** | 靠猜改代码、无效复杂度层层堆叠 | **`conductor-hillclimb` 科学爬山**：冻结 `<=5s` 外部裁判、仓外 TSV 双基线噪底校准、单变量假设、无效即刻 `git checkout` 回滚、3 连败熔断升维 |

---

## 安装指南

### 1. Antigravity

**一键安装：**
```bash
agy plugins install https://github.com/nooooocato/conductor
```

**开发者实时软链安装（推荐，修改即时生效）：**
```bash
git clone https://github.com/nooooocato/conductor.git
cd conductor
mkdir -p ~/.gemini/config/plugins/ && ln -sfn "$(pwd)" ~/.gemini/config/plugins/conductor
```

**单项目工作区隔离软链：**
```bash
mkdir -p .agents/plugins/
ln -sfn /absolute/path/to/conductor .agents/plugins/conductor
```

### 2. Claude Code

```text
/plugin marketplace add nooooocato/conductor
/plugin install conductor
```

---

## 工作区目录结构（由 `conductor-setup` 自动构建或平滑升级）

```text
<project-root>/
├── AGENTS.md                         # 轻量（<=60行）跨操作系统路由地图与核心边界铁律
├── AGENTS.local.md                   # Git 忽略的本机硬件参数/路径偏好（绝不污染共享文档）
├── conductor/
│   ├── index.md                      # 渐进式上下文导航入口（Handshake）
│   ├── product.md                    # 项目愿景及明确标注 [Live] vs [Planned] 的能力清单
│   ├── product-guidelines.md         # 领域自适应质量准则（UX / API DX / CLI / 帧率尾延迟等）
│   ├── tech-stack.md                 # 工具链、模块拓扑与验证栈
│   ├── architecture-paradigms.md     # Tier-1 架构宪法（模块依赖铁律、反架构盆景、机械 CI 门禁）
│   ├── decisions/
│   │   ├── ACTIVE.md                 # Tier-2 活跃阶段决策账本（硬上限 <=15 条，必填 Kill-Switch）
│   │   └── archive/                  # 已毕业入 CI 或已替代的历史决策（日常编码严禁加载）
│   ├── workflow.md                   # 结果里程碑执行闭环、L0-L4 验证命令与 E2A 阶段门禁协议
│   ├── release-checklist.md          # 按需懒加载的热修与发版清单（从日常 workflow 中剥离减重）
│   ├── code_styleguides/             # 按需加载的语言规范（general, java, rust, cpp, go, py, ts...）
│   ├── tracks.md                     # 结构化路线图注册表（Active/Queued, Deferred, Superseded）
│   ├── tracks/<track_id>/            # 活跃轨道：Tier-3 spec.md（唯一动态数值门槛源）、plan.md
│   └── archive/<track_id>/           # 已归档或被替代的历史轨道
└── research/scratch/                 # 可选的仓内 Git 忽略一次性数学推导/仿真/微基准草稿本
```

> **支持 `v1 -> v2` 无损升级**：在已使用旧版 Conductor 的项目中运行 `/conductor:conductor-setup`，会自动识别旧版结构并在保留全部历史 Track 的前提下平滑升级至 v2 体系。

---

## 八大技能参考

| 命令 / 技能 | 核心职责 |
| :--- | :--- |
| `/conductor:conductor-setup` | 零废话只读扫描代码库，一次性生成贴合项目真实领域的 v2 架构护栏，或完成 `v1 -> v2` 平滑迁移。 |
| `/conductor:conductor-new-track` | 先核查 `decisions/ACTIVE.md` 与前置未完门禁、直接扫描受影响模块，再以 1–3 个高杠杆问题对齐并产出 Tier-3 `spec.md` 与结果里程碑 `plan.md`。 |
| `/conductor:conductor-implement` | 按需加载上下文，在里程碑内用 `<5s` 快速回路自治深潜，单次原子提交 + `git notes`，阶段末执行无偏 `E2A` 验证并在结轨时触发决策毕业检查。 |
| `/conductor:conductor-council` | *(仅限用户显式触发)* 重大架构/产品方向辩论：仓外沙箱只读实证、盲评全脑三席（务实派 / 10× 破题派 / 红队证伪派）、禁止和稀泥报告、`q-blind` 盲算防火墙及三层决策落盘代谢。 |
| `/conductor:conductor-hillclimb` | 单变量科学爬山：冻结快速外部客观裁判、仓外 TSV 双基线测噪底、一次只改一处、不显著超噪底立即 `git checkout` 回滚、3 连败熔断跳出局部调优。 |
| `/conductor:conductor-review` | 实证优先的首席级审查：逐项核验 `spec.md`/`[DEC-*]`、零调用“架构盆景”与遗留死代码审计、模块边界及实跑 `L0`–`L4` 门禁，拒绝凑数建议。 |
| `/conductor:conductor-revert` | 兼容 v2 单次提交与 v1 双次提交的 Git 逻辑回滚，同时支持轨道 `[-] Superseded`（保留前置成果、遗留门禁显式结转新轨）。 |
| `/conductor:conductor-status` | 高信噪比进度与健康度面板：展示当前里程碑、阶段 Checkpoint、结转门禁及 `ACTIVE.md`（`N / 15`）代谢健康度。 |

---

## 开源许可与致谢

基于 **Apache License 2.0**（[LICENSE](./LICENSE)）开源。衍生自 [`gemini-cli-extensions/conductor`](https://github.com/gemini-cli-extensions/conductor)（最初受 Keith Ballinger `.conductor` 启发），并融合了 [`nooooocato/VoxelC`](https://github.com/nooooocato/VoxelC) 的完整前沿大模型工程方法论实践。
