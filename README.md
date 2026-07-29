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
    <img src="https://img.shields.io/badge/dependencies-1%20(PyYAML)-lightgrey.svg" alt="Dependencies">
  </a>
  <a href="#">
    <img src="https://img.shields.io/badge/tests-32%20passed-brightgreen.svg" alt="Tests">
  </a>
</p>

<p align="center">
  <b>File-first · Git-native · MCP-ready</b><br>
  <sub>The AI project workspace system that solves "session amnesia"</sub>
</p>

---

<p align="center">
  <a href="README_CN.md">🇨🇳 中文文档</a>
  &nbsp;·&nbsp;
  <a href="#quick-start">Quick Start</a>
  &nbsp;·&nbsp;
  <a href="#skill-system">Skills</a>
  &nbsp;·&nbsp;
  <a href="#concepts">Concepts</a>
  &nbsp;·&nbsp;
  <a href="#roadmap">Roadmap</a>
</p>

---

## The Problem

```
Session 1: Claude builds auth module, makes 5 design decisions.
Session 2: Kimi joins — knows nothing. Has to read ALL source code.
Session 3: Copilot overwrites a "frozen" function. Pipeline breaks.
Session 4: You've forgotten why the JSON header exists.

This is "session amnesia" — the #1 pain point in AI-assisted development.
```

## The Solution

```
Session 1: Claude builds auth → writes handoff.md (500 tokens).
Session 2: Kimi reads handoff.md → understands architecture in 3 seconds.
Session 3: Copilot reads module YAML → sees "FROZEN: do not touch encode()".
Session 4: You run agentmind status → see 32 tests passed, 8 debts, 3 risks.

Each session inherits context. Nothing is lost.
```

---

## Quick Start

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

## How It Works

```mermaid
flowchart LR
    A["🧠 AI Agent"] -->|"reads"| B["📋 AGENTS.md"]
    B -->|"loads"| C["📁 project.yaml<br/>800 tokens"]
    B -->|"loads"| D["📝 handoff.md<br/>500 tokens"]
    B -->|"loads"| E["🗂️ modules/*.yaml<br/>1200 tokens"]
    C --> F["💻 Code"]
    D --> F
    E --> F
    F -->|"commit"| G["🔄 Git"]
    F -->|"distill"| H["📖 thought.md"]
    H --> G
    G -->|"next session"| A

    style A fill:#4A90D9,color:#fff
    style B fill:#50B86C,color:#fff
    style C fill:#E8A838,color:#fff
    style D fill:#E8A838,color:#fff
    style E fill:#E8A838,color:#fff
    style F fill:#E74C3C,color:#fff
    style G fill:#9B59B6,color:#fff
```

### With AgentMind vs Without

| Scenario | Without AgentMind | With AgentMind |
|----------|:--:|:--:|
| New agent understands project | Reads ALL source (~50K tokens) | Reads handoff.md (~500 tokens) |
| Knows which code is frozen | ❌ Hits and hopes | ✅ YAML `frozen_elements` blocks |
| Avoids repeating past mistakes | ❌ Same bugs re-discovered | ✅ Reads `thoughts/*.md` from previous agent |
| Passes context to next agent | ❌ Oral tradition / Slack messages | ✅ `agentmind distill --auto` |
| Verifies context integrity | ❌ No check | ✅ `agentmind verify` |

### Verified by Experiment

We stress-tested AgentMind with a real multi-agent scenario:

| Round | Agent | Task | Frozen Violations | Tests |
|:---:|-------|------|:---:|:---:|
| 1 | deepseek-v4-pro | Build v1 core | — | 32/32 ✅ |
| 2 | qwen2.5:7b (weak) | Add LZ77 | **0 violations** | 0/6 ❌ |
| 3 | Claude (strong) | Add --help | **0 violations** | N/A |

> **Key finding**: Even a 7B model respects YAML constraints. A strong model with handoff.md produces production-quality code.

---

## Skill System

<p align="center">
  <img src="docs/diagrams/skills.svg" alt="Skills" width="650">
</p>

Six core skills provide structured, queryable access to project knowledge:

| Skill | Category | What it does |
|-------|:--------:|--------------|
| `project-brief` | 📋 context | Project-level briefing: goals, constraints, module list |
| `module-context` | 📋 context | Per-module details: frozen elements, decisions, tech debt |
| `handoff` | 📋 context | 500-token summary: architecture, contracts, decisions |
| `thought-chain` | 📜 history | Task distillation: what happened, what broke, what's next |
| `decision-lookup` | 📜 history | Search architecture decisions by keyword or ID |
| `tech-debt` | 🔍 audit | Tech debt filtered by severity and module |

```bash
# Execute any skill from CLI
agentmind skill run module-context --input module=compressor section=frozen_elements
agentmind skill run decision-lookup --input query=header
agentmind skill run tech-debt --input severity=warning
agentmind skill run handoff --input format=contracts_only
```

---

## Concepts

### 🧊 Frozen Elements
Exact code that must **never** be deleted, rewritten, or relocated.

```yaml
frozen_elements:
  - element: "def compress(text: str) -> bytes:"
    location: "src/compressor.py:9"
    reason: "CLI 和外部调用方的唯一压缩入口"
    scope: "不可删除、不可改写函数签名、不可移动位置"
```

### 💭 Thought Distillation
After each task, the agent records: goal, decisions, changes, failures, next steps. Each record binds to a Git commit SHA.

```
.agentmind/mind/thoughts/
├── feat-v1-core-20260729.md      ← v1 success
└── feat-lz77-r2-20260729.md      ← R2 failure (documented 4 root causes)
```

### 🪞 Shadow Commits
Post-commit hook reminds agents to generate thought distillation. A nudge, not a hard block.

### 🌐 Language Boundary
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

## Project Stats

| Metric | Value |
|--------|-------|
| Source files | 32 |
| Lines of code | ~1,600 |
| Python dependencies | 1 (PyYAML) |
| CLI commands | 9 |
| Core skills | 6 |
| Test coverage (hcompress) | 32/32 passed |
| Git commits | 6 |

---

## Directory

```
<project>/
├── AGENTS.md                   ← Agent entry point
├── .agentmind/                  ← AgentMind root
│   ├── DESIGN.md                ← Spec
│   ├── mind/                    ← Context (Git tracked)
│   │   ├── project.yaml
│   │   ├── handoff.md           ← 👑 Crown jewel
│   │   ├── handoff-template.md
│   │   ├── modules/             ← Per-module YAML
│   │   └── thoughts/            ← Task distillation
│   ├── skills/                  ← Skill definitions
│   │   ├── registry.yaml
│   │   ├── schema.json          ← MCP compatible
│   │   └── *.yaml
│   └── hooks/                   ← Git hooks
├── docs/
│   ├── adr/                     ← Architecture decisions
│   └── diagrams/                ← Generated diagrams
├── scripts/                     ← Tooling
└── agentmind                    ← CLI entry point
```

---

## Roadmap

| Version | Milestone |
|---------|-----------|
| `v0.3` ✅ | CLI tool + templates + Git integration |
| `v0.4` 🔨 | MCP server — agents call skills directly |
| `v0.5` 📋 | Auto-distillation from `git diff` |
| `v1.0` 🎯 | Plugin system + dashboard + IDE plugins |

---

## Contributing

AgentMind is **project-agnostic**. Drop `.agentmind/` into any Git repo.

```bash
git clone https://github.com/Eric-huang799/AgentMind.git
cd AgentMind
pip install pyyaml
python agentmind init
python -m pytest tests/ -q
```

---

<p align="center">
  <sub>Built with 3 rounds of pre-experiments<br>
  Verified with real multi-agent stress tests (deepseek → qwen2.5 → Claude)</sub>
</p>

<p align="center">
  <a href="https://github.com/Eric-huang799/AgentMind">⭐ Star on GitHub</a>
</p>
