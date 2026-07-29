# AgentMind v0.3 Design Specification

## Overview

AgentMind is a file-first, Git-native, MCP-ready AI project workspace system. It solves the "session amnesia" problem in vibe coding by providing structured context persistence.

## Core Principles

1. **File-first** — All context is stored as version-controlled files. No external database required.
2. **Git-native** — Context evolves alongside code. Thought distillation binds to commits via SHA.
3. **YAML-structured** — Machine-parseable context with explicit constraint enforcement.
4. **Human-auditable** — Decisions and architecture records live in visible directories for team alignment.
5. **Zero external dependencies** — Works offline with no API calls or cloud services.

## Directory Layout

```
<project-root>/
├── src/                          # Business code (not created by agentmind init)
├── tests/                        # Tests (not created by agentmind init)
├── .agentmind/                   # AgentMind system root (hidden, agent-facing)
│   ├── DESIGN.md                 # This file
│   ├── mind/                     # Structured context (Git tracked)
│   │   ├── project.yaml          # Project-level briefing (500-800 tokens)
│   │   ├── modules/              # Module-level context
│   │   ├── thoughts/             # Thought distillation (task chain)
│   ├── skills/                   # MCP Skill definitions (future)
│   │   └── schema.json           # Skill interface schema
│   └── hooks/                    # Git hooks
│       └── post-commit           # Auto-remind thought distillation
├── docs/
│   └── adr/                      # Architecture Decision Records (human-visible)
├── .agentmindignore              # Files excluded from agent context
└── AGENTS.md                     # Entry point for external agents (Codex/Claude)
```

## Language Boundary Rules

| Category | Field | Language |
|----------|-------|----------|
| Structure skeleton | `module`, `status`, `version`, `task_id`, `commit`, `location`, `severity`, `scope` | English |
| Technical identifiers | Code snippets, file paths, function signatures, type annotations | English |
| Status enums | `stable`, `in_progress`, `completed`, `critical`, `warning`, `adopted` | English |
| Decision flesh | `reason`, `description`, `note`, `attitude`, `responsibility` | 中文 |
| Action suggestions | `next_suggestions`, `action`, `warnings` | 中文 |

## Token Budget

- `project.yaml`: max 800 tokens
- `modules/*.yaml`: max 1200 tokens
- Token measurement is advisory only. Agents estimate freely without hard enforcement to avoid the token-counting paradox.

## Key Concepts

### Frozen Elements
Precise code units (strings, functions, imports) that must NOT be deleted, rewritten, or relocated. Each entry records exact text, file location, and reason.

### Implicit Dependencies
Imports or references that appear unused but serve a latent purpose. Marked as "awaiting activation, do not delete."

### Thought Distillation
After each task, the agent produces a condensed Markdown/YAML record of: goal, key decisions, modified locations, constraints encountered, verification results, and remaining issues. Bound to a Git commit SHA.

### Shadow Commit Pattern
Thought distillation files reference the commit hash they correspond to. Post-commit hooks remind the user if no distillation exists for the latest commit. Unlike hard enforcement, this is a nudge mechanism to avoid interrupting rapid iteration.

## Version History

| Version | Date | Changes |
|---------|------|---------|
| v0.3 | 2026-07-29 | Initial spec: frozen_elements, thought distillation, Git binding, ADR split to docs/adr/, language boundary rules |
