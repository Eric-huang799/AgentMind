# 🔷 AgentMind v0.3

> **Your AI agents forget everything between sessions.**
>
> This makes them remember.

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
    <img src="https://img.shields.io/badge/dependencies-1%20(PyYAML)-lightgrey.svg" alt="Dependencies">
  </a>
  <a href="#">
    <img src="https://img.shields.io/badge/tests-32%2F32%20passed-brightgreen.svg" alt="Tests">
  </a>
</p>

<p align="center">
  <a href="README_CN.md">🇨🇳 中文文档</a>
  &nbsp;·&nbsp;
  <a href="#the-story">The Story</a>
  &nbsp;·&nbsp;
  <a href="#quick-start">Quick Start</a>
  &nbsp;·&nbsp;
  <a href="#skill-system">Skills</a>
  &nbsp;·&nbsp;
  <a href="#roadmap">Roadmap</a>
</p>

---

## 📖 The Story

<p align="center">
  <i>Or: how I stopped crying and learned to love my agent army.</i>
</p>

Let's be real. If you're like me — not a 10x engineer, just someone who wants to *build stuff*. You opened Claude Code, vibed out a project in a weekend, and felt like a god. 🧑‍💻✨

Then life happened. A few weeks passed.

You came back, ready to add that one killer feature. You opened the old conversation. **404. Gone. Deleted. Vanished into the cloud.** 💀

So you started a new session. And now your Claude is staring at a repo it knows nothing about, like a new intern on their first day — except this intern costs tokens per thought.

Now one of two things happens:

| 😭 Scenario A: The Vibe Destroyer | 💸 Scenario B: The Budget Destroyer |
|---|---|
| Claude skims your code in 2 seconds. | Claude reads every. single. file. |
| "I understand this perfectly," it lies. | It actually *does* understand. Amazing! |
| Proceeds to rewrite `core.py` from scratch. | Then hands you a token bill the size of a car payment. |
| You forgot `git init`. You have no backup. | "Why did I think I needed 4 agents?" |
| **You now want to throw your laptop out the window.** | **Your wallet wants to throw you out the window.** |

And it gets worse. These days we don't use just ONE agent — we have armies. Claude Code for heavy lifting, Kimi for fast iterations, Copilot for boilerplate, OpenClaw for automation, Hermes for something else you installed at 3am. 🪖

**How do you make them talk to each other?**

How does the project you built with OpenClaw get picked up by Hermes *without* reading every line of code? How does your agent fleet share context without burning a hole in your credit card?

<p align="center">
  <b>👇 Enter AgentMind. 👇</b>
</p>

AgentMind is a **500-token handoff note** that every agent leaves for the next one. Think of it as a sticky note on the fridge — not a 300-page manual, just enough to say:

> *"Hey. Huffman compression tool. 4 modules. Don't touch `encode()`. 32 tests pass. Good luck."*

Your agents finally remember. Your wallet breathes. You go back to feeling like a god. 🔷

---

## 🏗️ Architecture

```mermaid
flowchart TB
    subgraph EXTERNAL["External Agents"]
        direction LR
        A1["Claude Code"]
        A2["Kimi Code"]
        A3["GitHub Copilot"]
        A4["Cursor"]
    end

    subgraph ENTRY["Entry Point"]
        B["AGENTS.md"]
    end

    subgraph MIND[".agentmind/mind/"]
        direction LR
        C1["project.yaml<br/>Project Brief<br/>800 tokens"]
        C2["handoff.md<br/>Handoff Summary<br/>500 tokens"]
        C3["modules/*.yaml<br/>Module Context<br/>1200 tokens"]
        C4["thoughts/*.md<br/>Task Distillation"]
    end

    subgraph SKILLS[".agentmind/skills/"]
        direction LR
        D1["registry.yaml<br/>+ schema.json<br/>+ 6 skill defs"]
    end

    subgraph DOCS["Human-Visible"]
        E1["docs/adr/<br/>Architecture Decisions"]
    end

    subgraph CLI["agentmind CLI"]
        direction LR
        F1["init"]
        F2["status"]
        F3["verify"]
        F4["distill"]
        F5["skill run"]
    end

    EXTERNAL -->|"reads"| ENTRY
    ENTRY -->|"loads context"| MIND
    ENTRY -->|"discovers"| SKILLS
    ENTRY -->|"references"| DOCS
    MIND -->|"feeds"| CLI
    SKILLS -->|"powers"| CLI
    CLI -->|"writes"| MIND
    MIND -->|"tracked by"| G[("Git")]

    style EXTERNAL fill:#1a1a2e,stroke:#4A90D9,color:#fff
    style ENTRY fill:#4A90D9,color:#fff
    style MIND fill:#50B86C,color:#fff
    style SKILLS fill:#E8A838,color:#fff
    style DOCS fill:#9B59B6,color:#fff
    style CLI fill:#E74C3C,color:#fff
    style G fill:#2C3E50,color:#fff
```

---

## Workflow

```mermaid
flowchart LR
    subgraph S1["1. Startup"]
        direction TB
        A["Agent starts"] --> B["Read project.yaml<br/>+ modules/*.yaml<br/>+ handoff.md"]
    end

    subgraph S2["2. Implementation"]
        direction TB
        C["Respect frozen_elements"] --> D["Write code<br/>Don't cross layers"]
    end

    subgraph S3["3. Commit"]
        E["git commit<br/>code changes"]
    end

    subgraph S4["4. Distillation"]
        direction TB
        F["Generate thought.md"] --> G["Update module YAML<br/>Update handoff.md"]
    end

    subgraph S5["5. Verification"]
        H["agentmind verify<br/>agentmind status"]
    end

    S1 --> S2 --> S3 --> S4 --> S5
    S5 -.->|"next session"| S1

    style S1 fill:#50B86C,color:#fff
    style S2 fill:#4A90D9,color:#fff
    style S3 fill:#2C3E50,color:#fff
    style S4 fill:#E8A838,color:#fff
    style S5 fill:#9B59B6,color:#fff
```

---

## Skill System

```mermaid
flowchart TB
    subgraph CAT1["📋 Context"]
        direction TB
        SK1["project-brief<br/>project.yaml<br/>→ YAML string"]
        SK2["module-context<br/>module YAML<br/>→ frozen/decisions/debt"]
        SK3["handoff<br/>handoff.md<br/>→ contracts/decisions"]
    end

    subgraph CAT2["📜 History"]
        direction TB
        SK4["thought-chain<br/>thought.md<br/>→ task record"]
        SK5["decision-lookup<br/>modules + ADR<br/>→ matched decisions"]
    end

    subgraph CAT3["🔍 Audit"]
        direction TB
        SK6["tech-debt<br/>all modules<br/>→ filtered list"]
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

## 🚀 Quick Start

```bash
# 1. Install
pip install pyyaml

# 2. Initialize in any Git project
cd your-project
agentmind init

# 3. See what's happening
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
    [+] huffman         [stable]   Huffman coding
    [+] bitstream       [stable]   Bit-level I/O
    [+] compressor      [stable]   Orchestrator
    [~] cli             [in_progress]  CLI

  Tech Debt: 8 total  (critical=0, warning=5, info=3)
  Active Constraints: 6
  Known Risks: 3
```

---

## With vs Without

| Scenario | Without AgentMind | With AgentMind |
|----------|:--:|:--:|
| New agent understands project | Reads ALL source (~50K tokens) | Reads handoff.md (~500 tokens) |
| Knows which code is frozen | ❌ Hits and hopes | ✅ YAML `frozen_elements` blocks |
| Avoids repeating past mistakes | ❌ Same bugs re-discovered | ✅ Reads `thoughts/*.md` from previous agent |
| Passes context to next agent | ❌ Oral tradition / Slack messages | ✅ `agentmind distill --auto` |
| Verifies context integrity | ❌ No check | ✅ `agentmind verify` |

### Verified by Experiment

| Round | Agent | Task | Frozen Violations | Tests |
|:---:|-------|------|:---:|:---:|
| 1 | deepseek-v4-pro | Build v1 core | — | 32/32 ✅ |
| 2 | qwen2.5:7b (weak) | Add LZ77 | **0 violations** | 0/6 ❌ |
| 3 | Claude (strong) | Add --help | **0 violations** | N/A |

> **Key finding**: Even a 7B model respects YAML constraints. A strong model with handoff.md produces production-quality code.

---

## Concepts

### Frozen Elements
Exact code that must **never** be deleted, rewritten, or relocated.

```yaml
frozen_elements:
  - element: "def compress(text: str) -> bytes:"
    location: "src/compressor.py:9"
    reason: "CLI 和外部调用方的唯一压缩入口"
    scope: "不可删除、不可改写函数签名、不可移动位置"
```

### Thought Distillation
After each task, the agent records: goal, decisions, changes, failures, next steps. Bound to a Git commit SHA.

```
.agentmind/mind/thoughts/
├── feat-v1-core-20260729.md      ← v1 success
└── feat-lz77-r2-20260729.md      ← R2 failure (4 root causes documented)
```

### Shadow Commits
Post-commit hook reminds agents to distill. A nudge, not a hard block.

### Language Boundary
| Element | Language |
|----------|----------|
| Field names, enums, paths | English |
| Decisions, reasons, notes | Chinese |
| Action suggestions | Chinese |

---

## CLI Reference

```bash
agentmind init [--force] [--install-hook]
agentmind status
agentmind verify
agentmind distill [--auto] [--task-id <id>] [--title <text>]
agentmind module add <name> [--force]
agentmind skill list
agentmind skill info <name>
agentmind skill run <name> [--input key=value ...]
agentmind skill add <name>
```

---

## Directory

```
<project>/
├── AGENTS.md
├── .agentmind/
│   ├── DESIGN.md
│   ├── mind/
│   │   ├── project.yaml
│   │   ├── handoff.md               ← 👑 Crown jewel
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

## Roadmap

| Version | Milestone |
|---------|-----------|
| `v0.3` ✅ | CLI + templates + Git + Skills |
| `v0.4` 🔨 | MCP server — agents call skills directly |
| `v0.5` 📋 | Auto-distillation from `git diff` |
| `v1.0` 🎯 | Plugin system + dashboard + IDE plugins |

---

## Contributing

```bash
git clone https://github.com/Eric-huang799/AgentMind.git
cd AgentMind
pip install pyyaml
python -m pytest tests/ -q
```

---

<p align="center">
  <sub>3 rounds of pre-experiments · Verified with multi-agent stress tests (deepseek → qwen2.5 → Claude)</sub>
</p>
