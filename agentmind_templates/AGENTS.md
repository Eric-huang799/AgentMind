# AgentMind Project Entry

This project uses AgentMind v0.3 for AI context management. All agents (Codex, Claude, Cursor, etc.) should follow this protocol.

## Startup Protocol

### Preferred: Use Skills (Discovery + Query)

```bash
# Discover what's available
agentmind skill list

# Quick context — what is this project?
agentmind skill run handoff --input format=full

# Deep dive — specific module details
agentmind skill run module-context --input module=<name> section=frozen_elements

# Search decisions
agentmind skill run decision-lookup --input query=<keyword>

# Check tech debt
agentmind skill run tech-debt --input severity=warning
```

### Fallback: Read Files Directly

If `agentmind` CLI is unavailable, read these files in order:

1. (Required) `.agentmind/mind/project.yaml` — global context
2. (Required) `.agentmind/mind/handoff.md` — latest handoff summary
3. (Required) `.agentmind/mind/modules/<target>.yaml` — module context
4. (Recommended) `.agentmind/mind/thoughts/` — recent thought chains
5. (Recommended) `docs/adr/` — architecture decisions

If a module YAML does not exist:
- For read-only tasks: use `project.yaml` as fallback context
- For modification tasks: run `agentmind module add <name>` first

## Hard Rules

- `.agentmind/mind/*` is the source of truth. If code comments conflict with YAML, the YAML takes precedence.
- `frozen_elements` listed in any YAML must NOT be deleted, rewritten, or relocated.
- After any code modification, you must:
  - Update the corresponding module YAML if structural changes occurred, OR
  - Generate a thought distillation file under `.agentmind/mind/thoughts/<task_id>.md`
  - Update `.agentmind/mind/handoff.md` to reflect the new state
- Consult `.agentmindignore` for files excluded from agent context.

## Skill Quick Reference

| Skill | Command Example |
|-------|----------------|
| Project overview | `agentmind skill run handoff --input format=full` |
| Module constraints | `agentmind skill run module-context --input module=huffman section=frozen_elements` |
| Architecture decisions | `agentmind skill run decision-lookup --input query=header` |
| Tech debt audit | `agentmind skill run tech-debt --input severity=warning` |
| Task history | `agentmind skill run thought-chain --input task_id=feat-v1-core-20260729` |

## Directory Map

| Path | Purpose | Visibility |
|------|---------|------------|
| `.agentmind/mind/project.yaml` | Project-level briefing | Agent-facing |
| `.agentmind/mind/handoff.md` | Handoff summary (read this first!) | Agent-facing |
| `.agentmind/mind/modules/` | Module-level context | Agent-facing |
| `.agentmind/mind/thoughts/` | Task thought distillation | Agent-facing |
| `.agentmind/skills/` | Skill registry + definitions | Agent-facing |
| `docs/adr/` | Architecture Decision Records | Human-visible |
