# AgentMind v0.3

> **File-first, Git-native, MCP-ready AI project workspace system.**
>
> Solve the "session amnesia" problem in vibe coding.  
> Let agents inherit context across sessions, not start from scratch.

<p align="center">
  <img src="docs/diagrams/architecture.svg" alt="Architecture" width="800">
</p>

---

## What is AgentMind?

When you code with AI agents (Claude Code, Kimi Code, GitHub Copilot, Cursor), every new session starts **blind**. The agent doesn't know:
- What modules exist and how they connect
- Which design decisions were made (and why)
- Which code is **frozen** and must not be touched  
- What the previous agent already tried and failed at

AgentMind stores this knowledge as **version-controlled YAML files**. A new agent reads 500 tokens of structured context instead of 50,000 tokens of raw source code.

---

## Architecture

```mermaid
graph TD
    A["External Agent<br/>(Claude / Kimi / Copilot)"] --> B["AGENTS.md<br/>Entry Point"]
    B --> C[".agentmind/mind/<br/>Structured Context"]
    B --> D[".agentmind/skills/<br/>Skill Registry"]
    B --> E["docs/adr/<br/>Architecture Decisions"]

    C --> C1["project.yaml<br/>Project Brief"]
    C --> C2["handoff.md<br/>Handoff Summary"]
    C --> C3["modules/*.yaml<br/>Module Context"]
    C --> C4["thoughts/*.md<br/>Task Distillation"]

    D --> D1["registry.yaml"]
    D --> D2["6 Core Skills"]

    C1 --> F["agentmind CLI"]
    C2 --> F
    C3 --> F
    D1 --> F
    E --> F

    F --> G["Git Versioned<br/>Commits + Distillation"]

    style A fill:#4A90D9,color:#fff
    style B fill:#4A90D9,color:#fff
    style C fill:#50B86C,color:#fff
    style D fill:#E8A838,color:#fff
    style E fill:#9B59B6,color:#fff
    style F fill:#E74C3C,color:#fff
```

---

## Quick Start

```bash
# Install (Python 3.10+, requires PyYAML)
pip install pyyaml

# Initialize in any Git project
agentmind init

# Check project status
agentmind status

# Run verification
agentmind verify
```

<p align="center">
  <img src="docs/diagrams/workflow.svg" alt="Workflow" width="700">
</p>

---

## CLI Commands

| Command | Description |
|---------|-------------|
| `agentmind init` | Initialize `.agentmind/` directory structure |
| `agentmind status` | Show project context: modules, tech debt, risks, thoughts |
| `agentmind verify` | Validate all YAML files against spec |
| `agentmind distill` | Generate a thought distillation record (interactive/auto) |
| `agentmind module add <name>` | Create a new module YAML template |
| `agentmind skill list` | List all registered skills |
| `agentmind skill run <name> --input k=v` | Execute a skill |
| `agentmind skill info <name>` | Show skill definition |

---

## Skill System

Six core skills provide structured access to project knowledge:

<p align="center">
  <img src="docs/diagrams/skills.svg" alt="Skills" width="650">
</p>

| Skill | Category | Purpose |
|-------|----------|---------|
| `project-brief` | context | Project-level briefing: constraints, goals, module list |
| `module-context` | context | Module context: frozen elements, decisions, tech debt |
| `handoff` | context | Handoff summary for the next agent (500 tokens) |
| `thought-chain` | history | Task distillation: what was done, what broke, what's next |
| `decision-lookup` | history | Search architecture decisions across modules and ADRs |
| `tech-debt` | audit | Tech debt inventory filtered by severity and module |

```bash
# Get compressor module's frozen elements
agentmind skill run module-context --input module=compressor section=frozen_elements

# Search all decisions related to "header"
agentmind skill run decision-lookup --input query=header

# List all warning-level tech debt
agentmind skill run tech-debt --input severity=warning
```

---

## Handoff Summary

The **handoff.md** is the crown jewel. A 500-token snapshot that lets the next agent understand the project instantly:

- **One-liner**: what the project does
- **Architecture**: module call chain
- **Function contracts**: signatures with one-line descriptions
- **Key decisions**: non-negotiable rules (e.g. "don't use click, use sys.argv")
- **Current state**: test pass/fail, pending tasks

[View the template →](.agentmind/mind/handoff-template.md)

---

## Directory Structure

```
<project-root>/
├── AGENTS.md                     # External agent entry point
├── .agentmind/                    # AgentMind system root
│   ├── DESIGN.md                  # Design specification
│   ├── mind/                      # Structured context (Git tracked)
│   │   ├── project.yaml           # Project-level briefing
│   │   ├── handoff.md             # Handoff summary for next agent
│   │   ├── handoff-template.md    # Template for handoff.md
│   │   ├── modules/               # Per-module context YAML
│   │   └── thoughts/              # Task thought distillation
│   ├── skills/                    # Skill definitions
│   │   ├── registry.yaml          # Skill registry
│   │   ├── schema.json            # MCP-compatible schema
│   │   └── *.yaml                 # Individual skill definitions
│   └── hooks/                     # Git hooks
├── docs/
│   ├── adr/                       # Architecture Decision Records
│   └── diagrams/                  # Generated architecture diagrams
├── scripts/
│   └── generate_diagrams.py       # Diagram generation script
├── src/                           # Business code
├── tests/                         # Tests
├── agentmind                      # CLI entry point
└── .agentmindignore               # Files excluded from agent context
```

---

## Key Concepts

### Frozen Elements
Exact code units that must **never** be deleted, rewritten, or relocated. Stored with precise file path and line number.

### Thought Distillation
After each task, the agent writes a structured Markdown record: goal, decisions, changes, constraints encountered, verification results, and remaining issues. Each record binds to a Git commit SHA.

### Shadow Commit Pattern
Post-commit hooks remind agents to generate thought distillation if none exists for the latest commit. A nudge, not a hard block.

### Language Boundary Rules
| Category | Language |
|----------|----------|
| Structure (field names, enums) | English |
| Technical identifiers | English |
| Decision content, descriptions | Chinese |
| Action suggestions | Chinese |

---

## Roadmap

| Version | Focus |
|---------|-------|
| v0.3 | CLI tool + YAML templates + Git integration |
| v0.4 | MCP server implementation + multi-agent validation |
| v0.5 | Auto-distillation from git diff + token budget enforcement |
| v1.0 | Plugin system + visual dashboard + IDE integrations |

---

## Contributing

AgentMind is designed to be **project-agnostic**. Drop `.agentmind/` into any Git repo and start building context.

```bash
git clone https://github.com/<your-org>/agentmind.git
cd agentmind
pip install pyyaml
python agentmind init
```

---

<p align="center">
  <sub>Built with experiments. Verified with real multi-agent stress tests.</sub>
</p>
