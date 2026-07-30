# 🔷 AgentMind v0.3

> **你的 AI agent 每次新会话都失忆。**
>
> 这个工具，让它记住。

<p align="center">
  <a href="https://github.com/Eric-huang799/AgentMind/blob/master/LICENSE">
    <img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License">
  </a>
  <a href="#">
    <img src="https://img.shields.io/badge/version-0.3.0-green.svg" alt="Version">
  </a>
  <a href="#">
    <img src="https://img.shields.io/badge/python-3.10%2B-blue.svg" alt="Python">
  </a>
  <a href="#">
    <img src="https://img.shields.io/badge/%E4%BE%9D%E8%B5%96-1%20(PyYAML)-lightgrey.svg" alt="依赖">
  </a>
  <a href="#">
    <img src="https://img.shields.io/badge/%E6%B5%8B%E8%AF%95-32%2F32%20%E9%80%9A%E8%BF%87-brightgreen.svg" alt="测试">
  </a>
</p>

<p align="center">
  <a href="README.md">🇬🇧 English</a>
  &nbsp;·&nbsp;
  <a href="#故事">故事</a>
  &nbsp;·&nbsp;
  <a href="#快速开始">快速开始</a>
  &nbsp;·&nbsp;
  <a href="#技能体系">技能体系</a>
  &nbsp;·&nbsp;
  <a href="#路线图">路线图</a>
</p>

---

## 📖 一个故事

<p align="center">
  <i>又名：我是怎么停止砸键盘的。</i>
</p>

说实话，你跟我差不多——不是什么 10x 大神，就是单纯想*做点东西*的人。你打开 Claude Code，周末一顿 vibe coding，项目跑起来了，爽得飞起。🧑‍💻✨

然后，生活来了。几个星期过去了。

你想回来加个新功能。打开旧的对话——**404。没了。删了。消失在云里了。** 💀

于是你开了一个新会话。Claude 瞪着你那个仓库，一脸茫然。像第一天上班的实习生——只不过这个实习生每个想法都要花钱。

然后就是二选一：

| 😭 情况 A：心态杀手 | 💸 情况 B：钱包杀手 |
|---|---|
| Claude 花 2 秒扫了一遍你的代码。 | Claude 老老实实读完了每一个文件。 |
| "我完全理解了，"它撒谎道。 | 它真的理解了。太棒了！ |
| 然后开始重写 `core.py`。从头写。 | 然后甩给你一张能买显卡的 token 账单。 |
| 你忘了 `git init`。你没有备份。 | "我为什么要开 4 个 agent？" |
| **你现在想把电脑从窗户扔出去。** | **你的钱包想把你从窗户扔出去。** |

更惨的是，现在谁只用*一个* agent？我们都有一支 AI 大军——Claude Code 做重活，Kimi 做快速迭代，Copilot 写样板代码，OpenClaw 搞自动化，Hermes 是凌晨 3 点装的某个你没睡醒选的工具。🪖

**怎么让它们互相沟通？**

你怎么让 OpenClaw 建的项目被 Hermes 接手，而不用从头读每一行代码？你怎么让你的 agent 集群共享上下文，又不烧穿你的钱包？

<p align="center">
  <b>👇 来看 AgentMind。👇</b>
</p>

AgentMind 就是一份 **500 tokens 的便条**，每个 agent 留给下一个的。就像贴在冰箱上的便利贴——不是 300 页的使用手册，只是：

> *"嘿。Huffman 压缩工具。4 个模块。别动 `encode()`。32 个测试全过。加油。"*

你的 agent 终于有记忆了。你的钱包保住了。你又变回大神了。🔷

---

## 🏗️ 系统架构

```mermaid
flowchart TB
    subgraph EXTERNAL["外部 Agent"]
        direction LR
        A1["Claude Code"]
        A2["Kimi Code"]
        A3["GitHub Copilot"]
        A4["Cursor"]
    end

    subgraph ENTRY["入口"]
        B["AGENTS.md"]
    end

    subgraph MIND[".agentmind/mind/"]
        direction LR
        C1["project.yaml<br/>项目级简报<br/>800 tokens"]
        C2["handoff.md<br/>移交摘要<br/>500 tokens"]
        C3["modules/*.yaml<br/>模块上下文<br/>1200 tokens"]
        C4["thoughts/*.md<br/>思维蒸馏"]
    end

    subgraph SKILLS[".agentmind/skills/"]
        direction LR
        D1["registry.yaml<br/>+ schema.json<br/>+ 6 个 skill 定义"]
    end

    subgraph DOCS["人类可见"]
        E1["docs/adr/<br/>架构决策记录"]
    end

    subgraph CLI["agentmind CLI"]
        direction LR
        F1["init"]
        F2["status"]
        F3["verify"]
        F4["distill"]
        F5["skill run"]
    end

    EXTERNAL -->|"读取"| ENTRY
    ENTRY -->|"加载上下文"| MIND
    ENTRY -->|"发现"| SKILLS
    ENTRY -->|"引用"| DOCS
    MIND -->|"喂给"| CLI
    SKILLS -->|"驱动"| CLI
    CLI -->|"写入"| MIND
    MIND -->|"版本追踪"| G[("Git")]

    style EXTERNAL fill:#1a1a2e,stroke:#4A90D9,color:#fff
    style ENTRY fill:#4A90D9,color:#fff
    style MIND fill:#50B86C,color:#fff
    style SKILLS fill:#E8A838,color:#fff
    style DOCS fill:#9B59B6,color:#fff
    style CLI fill:#E74C3C,color:#fff
    style G fill:#2C3E50,color:#fff
```

---

## 工作流程

```mermaid
flowchart LR
    subgraph S1["1. 启动"]
        direction TB
        A["Agent 启动"] --> B["读取 project.yaml<br/>+ modules/*.yaml<br/>+ handoff.md"]
    end

    subgraph S2["2. 编码"]
        direction TB
        C["遵守 frozen_elements"] --> D["写代码<br/>不越层调用"]
    end

    subgraph S3["3. 提交"]
        E["git commit<br/>代码变更"]
    end

    subgraph S4["4. 蒸馏"]
        direction TB
        F["生成 thought.md"] --> G["更新模块 YAML<br/>更新 handoff.md"]
    end

    subgraph S5["5. 验证"]
        H["agentmind verify<br/>agentmind status"]
    end

    S1 --> S2 --> S3 --> S4 --> S5
    S5 -.->|"下一个会话"| S1

    style S1 fill:#50B86C,color:#fff
    style S2 fill:#4A90D9,color:#fff
    style S3 fill:#2C3E50,color:#fff
    style S4 fill:#E8A838,color:#fff
    style S5 fill:#9B59B6,color:#fff
```

---

## 技能体系

```mermaid
flowchart TB
    subgraph CAT1["📋 上下文 (context)"]
        direction TB
        SK1["project-brief<br/>项目简报<br/>→ YAML"]
        SK2["module-context<br/>模块上下文<br/>→ frozen/决策/债务"]
        SK3["handoff<br/>移交摘要<br/>→ 契约/决策"]
    end

    subgraph CAT2["📜 历史 (history)"]
        direction TB
        SK4["thought-chain<br/>思维蒸馏<br/>→ 任务记录"]
        SK5["decision-lookup<br/>模块 + ADR<br/>→ 匹配的决策"]
    end

    subgraph CAT3["🔍 审计 (audit)"]
        direction TB
        SK6["tech-debt<br/>全部模块<br/>→ 筛选清单"]
    end

    CLI["agentmind skill run"] --> CAT1
    CLI --> CAT2
    CLI --> CAT3

    style CAT1 fill:#50B86C,color:#fff
    style CAT2 fill:#E8A838,color:#fff
    style CAT3 fill:#E74C3C,color:#fff
    style CLI fill:#4A90D9,color:#fff
```

---

## 🚀 快速开始

```bash
# 1. 安装
pip install pyyaml

# 2. 在任意 Git 项目中初始化
cd your-project
agentmind init

# 3. 查看项目状态
agentmind status
agentmind verify
```

```
==================================================
  Project: hcompress
  Version: 0.1.0
  Goal:    实现 v1 核心压缩管线
  Next:    v1.1：添加 LZ77 + 魔数 + 校验
==================================================

  Modules (4):
    [+] huffman         [stable]   霍夫曼编码
    [+] bitstream       [stable]   位级 I/O
    [+] compressor      [stable]   编排器
    [~] cli             [in_progress]  CLI

  Tech Debt: 8 total  (critical=0, warning=5, info=3)
  Active Constraints: 6
  Known Risks: 3
```

---

## 有 vs 没有 AgentMind

| 场景 | 没有 AgentMind | 有 AgentMind |
|------|:--:|:--:|
| 新 agent 理解项目 | 读全部源码（~50K tokens） | 读 handoff.md（~500 tokens） |
| 知道哪些代码不能动 | ❌ 盲猜 | ✅ YAML `frozen_elements` |
| 避免重复踩坑 | ❌ 同一个 bug 反复踩 | ✅ 读前任的 `thoughts/*.md` |
| 给下一任移交上下文 | ❌ 口头传达 / Slack 消息 | ✅ `agentmind distill --auto` |
| 验证上下文完整性 | ❌ 无检查 | ✅ `agentmind verify` |

### 实验验证

| 轮次 | Agent | 任务 | 违反约束 | 测试 |
|:---:|-------|------|:---:|:---:|
| 1 | deepseek-v4-pro | 构建 v1 核心 | — | 32/32 ✅ |
| 2 | qwen2.5:7b（弱模型） | 添加 LZ77 | **0 个违规** | 0/6 ❌ |
| 3 | Claude（强模型） | 添加 --help | **0 个违规** | N/A |

> **核心结论**：即使是 7B 级弱模型，也能读懂并遵守 YAML 约束。强模型配合 handoff.md 能产出生产级代码。

---

## 核心概念

### 冻结元素（Frozen Elements）
标记不可删除、不可改写的精确代码片段。记录精确文件路径和行号。

```yaml
frozen_elements:
  - element: "def compress(text: str) -> bytes:"
    location: "src/compressor.py:9"
    reason: "CLI 和外部调用方的唯一压缩入口"
    scope: "不可删除、不可改写函数签名、不可移动位置"
```

### 思维蒸馏（Thought Distillation）
每次任务结束后，agent 写一份结构化记录：目标、决策、改动、遇到的约束、验证结果、遗留问题。每份记录绑定一个 Git commit SHA。

```
.agentmind/mind/thoughts/
├── feat-v1-core-20260729.md      ← v1 成功记录
└── feat-lz77-r2-20260729.md      ← R2 失败记录（记录了 4 个根因）
```

### 影子提交（Shadow Commits）
post-commit 钩子提醒 agent 生成思维蒸馏。只提醒不强制——避免打断快速迭代。

### 语言分界规则
| 元素 | 语言 |
|------|------|
| 字段名、枚举值、路径 | English |
| 决策理由、描述、笔记 | 中文 |
| 行动建议 | 中文 |

---

## 移交摘要（Handoff Summary）

**handoff.md** 是整个系统的灵魂。一份 500 tokens 的快照，让下任 agent 秒懂项目：

- **一句话**：项目是干嘛的
- **架构**：模块调用链
- **函数契约表**：签名 + 一句话说明
- **关键决策**：不可妥协的规则（如"不用 click，用 sys.argv"）
- **当前状态**：测试通过情况、待办事项

[→ 查看模板](.agentmind/mind/handoff-template.md)

---

## CLI 命令参考

```bash
agentmind init [--force] [--install-hook]   # 初始化
agentmind status                             # 项目状态
agentmind verify                             # 校验 YAML
agentmind distill [--auto] [--task-id <id>]  # 思维蒸馏
agentmind module add <name>                  # 新增模块
agentmind skill list                         # 列出 skill
agentmind skill info <name>                  # 查看 skill
agentmind skill run <name> --input k=v       # 执行 skill
agentmind skill add <name>                   # 新增 skill
```

---

## 目录结构

```
<project>/
├── AGENTS.md
├── .agentmind/
│   ├── DESIGN.md
│   ├── mind/
│   │   ├── project.yaml
│   │   ├── handoff.md               ← 👑 灵魂
│   │   ├── handoff-template.md
│   │   ├── modules/
│   │   └── thoughts/
│   ├── skills/
│   │   ├── registry.yaml
│   │   ├── schema.json
│   │   └── *.yaml
│   └── hooks/
├── docs/adr/
└── agentmind
```

---

## 路线图

| 版本 | 里程碑 |
|------|--------|
| `v0.3` ✅ | CLI 工具 + 模板 + Git 集成 + Skill 体系 |
| `v0.4` 🔨 | MCP Server — agent 可直接调用 skill |
| `v0.5` 📋 | 自动蒸馏 — 从 git diff 自动生成 thought |
| `v1.0` 🎯 | 插件系统 + 可视化面板 + IDE 集成 |

---

## 参与贡献

```bash
git clone https://github.com/Eric-huang799/AgentMind.git
cd AgentMind
pip install pyyaml
python -m pytest tests/ -q
```

---

<p align="center">
  <sub>三轮预实验验证 · 真实多 agent 压力测试（deepseek → qwen2.5 → Claude）</sub>
</p>
