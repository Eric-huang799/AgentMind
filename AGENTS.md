# AgentMind Project Entry

This project uses AgentMind v0.3 for AI context management. All agents (Codex, Claude, Cursor, etc.) should follow this protocol.

## Startup Protocol

1. (Required) Read `.agentmind/mind/project.yaml` for global context
2. (Required) Read `.agentmind/mind/modules/<target>.yaml` for module context
3. (Required) Read `.agentmind/mind/handoff.md` for the latest handoff summary
4. (Recommended) Read the latest files in `.agentmind/mind/thoughts/` for recent thought chains
5. (Recommended) Read `docs/adr/` for historical architecture decisions

If a module YAML does not exist:
- For read-only tasks: use `project.yaml` as fallback context
- For modification tasks: prompt the user to run `agentmind module add <name>` first, or proceed with reduced context awareness at your own risk

## Hard Rules

- `.agentmind/mind/*` is the source of truth. If code comments conflict with YAML, the YAML takes precedence.
- `frozen_elements` listed in any YAML must NOT be deleted, rewritten, or relocated.
- After any code modification, you must:
  - Update the corresponding module YAML if structural changes occurred, OR
  - Generate a thought distillation file under `.agentmind/mind/thoughts/<task_id>.md`
- Consult `.agentmindignore` for files excluded from agent context.

## Directory Map

| Path | Purpose | Visibility |
|------|---------|------------|
| `.agentmind/mind/project.yaml` | Project-level briefing | Agent-facing |
| `.agentmind/mind/modules/` | Module-level context | Agent-facing |
| `.agentmind/mind/thoughts/` | Task thought distillation | Agent-facing |
| `docs/adr/` | Architecture Decision Records | Human-visible |
