<p align="center">
  <img src="docs/diagrams/architecture.svg" alt="AgentMind" width="720">
</p>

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
  <b>文件优先 · Git 原生 · MCP 就绪</b><br>
  <sub>解决 AI 协作编程中"会话即遗忘"的 AI 项目工作空间系统</sub>
</p>

---

<p align="center">
  <a href="README.md">🇬🇧 English</a>
  &nbsp;·&nbsp;
  <a href="#快速开始">快速开始</a>
  &nbsp;·&nbsp;
  <a href="#技能体系">技能体系</a>
  &nbsp;·&nbsp;
  <a href="#核心概念">核心概念</a>
  &nbsp;·&nbsp;
  <a href="#路线图">路线图</a>
</p>

---

## 痛点

当你同时用 Claude、Kimi、Copilot、Cursor 写代码时，每个新会话都是从零开始的：

```
会话 1：Claude 搭了认证模块，做了 5 个设计决策。
会话 2：Kimi 接手——完全不知道之前发生了什么，得把全部源码读一遍。
会话 3：Copilot 误删了一个标记为"不可动"的函数，管线崩了。
会话 4：你自己都忘了为什么 header 要用 JSON 格式。

这就是"会话即遗忘"——AI 协作编程的头号痛点。
```

## 解法

```
会话 1：Claude 写代码 → 写 handoff.md（500 tokens 移交摘要）。
会话 2：Kimi 读 handoff.md → 3 秒理解架构，直接开工。
会话 3：Copilot 读模块 YAML → 看到 "FROZEN: 不可修改 encode()"。
会话 4：你跑 agentmind status → 32 测试全过、8 条技术债务、3 个风险。

每个会话都能继承上下文。不会丢失任何信息。
```

---

## 快速开始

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

## 工作原理

```mermaid
flowchart LR
    A["🧠 AI Agent"] -->|"读取"| B["📋 AGENTS.md"]
    B -->|"加载"| C["📁 project.yaml<br/>800 tokens"]
    B -->|"加载"| D["📝 handoff.md<br/>500 tokens"]
    B -->|"加载"| E["🗂️ modules/*.yaml<br/>1200 tokens"]
    C --> F["💻 写代码"]
    D --> F
    E --> F
    F -->|"提交"| G["🔄 Git"]
    F -->|"蒸馏"| H["📖 thought.md"]
    H --> G
    G -->|"下一会话"| A

    style A fill:#4A90D9,color:#fff
    style B fill:#50B86C,color:#fff
    style C fill:#E8A838,color:#fff
    style D fill:#E8A838,color:#fff
    style E fill:#E8A838,color:#fff
    style F fill:#E74C3C,color:#fff
    style G fill:#9B59B6,color:#fff
```

### 有 AgentMind vs 没有

| 场景 | 没有 AgentMind | 有 AgentMind |
|------|:--:|:--:|
| 新 agent 理解项目 | 读全部源码（~50K tokens） | 读 handoff.md（~500 tokens） |
| 知道哪些代码不能动 | ❌ 盲猜 | ✅ YAML `frozen_elements` |
| 避免重复踩坑 | ❌ 同一个 bug 反复踩 | ✅ 读前任的 `thoughts/*.md` |
| 给下一任移交上下文 | ❌ 口头传达 / Slack 消息 | ✅ `agentmind distill --auto` |
| 验证上下文完整性 | ❌ 无检查 | ✅ `agentmind verify` |

### 实验验证

我们用一个真实的多 agent 场景做了压力测试：

| 轮次 | Agent | 任务 | 违反约束 | 测试 |
|:---:|-------|------|:---:|:---:|
| 1 | deepseek-v4-pro | 构建 v1 核心 | — | 32/32 ✅ |
| 2 | qwen2.5:7b（弱模型） | 添加 LZ77 | **0 个违规** | 0/6 ❌ |
| 3 | Claude（强模型） | 添加 --help | **0 个违规** | N/A |

> **核心结论**：即使是 7B 级弱模型，也能读懂并遵守 YAML 约束。强模型配合 handoff.md 能产出生产级代码。

---

## 技能体系

<p align="center">
  <img src="docs/diagrams/skills.svg" alt="Skills" width="650">
</p>

6 个核心 Skill，提供结构化、可查询的项目知识访问：

| Skill | 分类 | 用途 |
|-------|:---:|------|
| `project-brief` | 📋 context | 项目级简报：目标、约束、模块清单 |
| `module-context` | 📋 context | 模块详情：冻结元素、决策、技术债务 |
| `handoff` | 📋 context | 500 token 移交摘要：架构、函数契约、关键决策 |
| `thought-chain` | 📜 history | 思维蒸馏：做了什么、哪里崩了、下一步 |
| `decision-lookup` | 📜 history | 按关键词或 ID 检索架构决策 |
| `tech-debt` | 🔍 audit | 按严重度和模块筛选技术债务 |

```bash
# 在 CLI 中执行任意 skill
agentmind skill run module-context --input module=compressor section=frozen_elements
agentmind skill run decision-lookup --input query=header
agentmind skill run tech-debt --input severity=warning
agentmind skill run handoff --input format=contracts_only
```

---

## 核心概念

### 🧊 冻结元素（Frozen Elements）
标记不可删除、不可改写的精确代码片段。记录精确文件路径和行号。

```yaml
frozen_elements:
  - element: "def compress(text: str) -> bytes:"
    location: "src/compressor.py:9"
    reason: "CLI 和外部调用方的唯一压缩入口"
    scope: "不可删除、不可改写函数签名、不可移动位置"
```

### 💭 思维蒸馏（Thought Distillation）
每次任务结束后，agent 写一份结构化记录：目标、决策、改动、遇到的约束、验证结果、遗留问题。每份记录绑定一个 Git commit SHA。

```
.agentmind/mind/thoughts/
├── feat-v1-core-20260729.md      ← v1 成功记录
└── feat-lz77-r2-20260729.md      ← R2 失败记录（记录了 4 个根因）
```

### 🪞 影子提交（Shadow Commits）
post-commit 钩子提醒 agent 生成思维蒸馏。只提醒不强制——避免打断快速迭代。

### 🌐 语言分界规则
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

## 项目统计

| 指标 | 数值 |
|------|------|
| 源文件 | 32 |
| 代码行数 | ~1,600 |
| Python 依赖 | 1（PyYAML） |
| CLI 命令 | 9 |
| 核心 skill | 6 |
| 测试覆盖率（hcompress） | 32/32 通过 |
| Git 提交 | 7 |

---

## 目录结构

```
<project>/
├── AGENTS.md                   ← Agent 入口指令
├── .agentmind/                  ← AgentMind 根目录
│   ├── DESIGN.md                ← 设计规范
│   ├── mind/                    ← 上下文存储（Git 追踪）
│   │   ├── project.yaml         ← 项目级简报
│   │   ├── handoff.md           ← 👑 移交摘要（灵魂）
│   │   ├── handoff-template.md  ← 移交摘要模板
│   │   ├── modules/             ← 模块级 YAML
│   │   └── thoughts/            ← 思维蒸馏记录
│   ├── skills/                  ← Skill 定义
│   │   ├── registry.yaml        ← 注册中心
│   │   ├── schema.json          ← MCP 兼容接口
│   │   └── *.yaml               ← 各 skill 定义
│   └── hooks/                   ← Git 钩子
├── docs/
│   ├── adr/                     ← 架构决策记录
│   └── diagrams/                ← 自动生成的架构图
├── scripts/                     ← 工具脚本
└── agentmind                    ← CLI 入口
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

AgentMind 是**项目无关的**。把 `.agentmind/` 丢进任意 Git 仓库就能用。

```bash
git clone https://github.com/Eric-huang799/AgentMind.git
cd AgentMind
pip install pyyaml
python agentmind init
python -m pytest tests/ -q
```

---

<p align="center">
  <sub>三轮预实验验证 · 真实多 agent 压力测试（deepseek → qwen2.5 → Claude）</sub>
</p>

<p align="center">
  <a href="https://github.com/Eric-huang799/AgentMind">⭐ 给个 Star</a>
  &nbsp;·&nbsp;
  <a href="README.md">🇬🇧 Read in English</a>
</p>
