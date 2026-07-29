"""AgentMind Architecture Diagram Generator — outputs docs/diagrams/"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from pathlib import Path

OUT_DIR = Path("docs/diagrams")
OUT_DIR.mkdir(parents=True, exist_ok=True)

C = {"agent": "#4A90D9", "mind": "#50B86C", "skills": "#E8A838",
     "docs": "#9B59B6", "cli": "#E74C3C", "line": "#7F8C8D"}


def box(ax, x, y, w, h, text, color, fs=10, bold=False):
    b = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.12",
                       facecolor=color, edgecolor="white", lw=2, alpha=0.9)
    ax.add_patch(b)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fs, color="white", fontweight="bold" if bold else "normal")


def arrow(ax, x1, y1, x2, y2, color=C["line"]):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="->", color=color, lw=2))


def setup(ax, title):
    ax.set_facecolor("#1a1a2e")
    plt.gcf().patch.set_facecolor("#1a1a2e")
    ax.text(7, 7.5, title, ha="center", va="center",
            fontsize=18, color="white", fontweight="bold", fontfamily="monospace")


def generate_arch():
    fig, ax = plt.subplots(1, 1, figsize=(14, 8))
    ax.set_xlim(0, 14); ax.set_ylim(0, 8); ax.axis("off")
    setup(ax, "AgentMind v0.3 Architecture")

    box(ax, 4.5, 6.2, 5, 0.8, "AGENTS.md — Entry Point", C["agent"], 13, True)
    ax.text(7, 5.95, "Codex / Claude / Cursor / Kimi / Copilot",
            ha="center", fontsize=8, color="#aaa")

    arrow(ax, 7, 6.2, 3.5, 5.2); arrow(ax, 7, 6.2, 7, 5.2); arrow(ax, 7, 6.2, 10.5, 5.2)

    box(ax, 0.3, 4.0, 4.4, 1.2, ".agentmind/mind/", C["mind"], 11, True)
    box(ax, 5.3, 4.0, 3.4, 1.2, ".agentmind/skills/", C["skills"], 11, True)
    box(ax, 9.3, 4.0, 4.4, 1.2, "docs/adr/", C["docs"], 11, True)

    ax.text(2.5, 3.75, "Structured Context", ha="center", fontsize=7, color="#aaa")
    ax.text(7.0, 3.75, "Skill Registry", ha="center", fontsize=7, color="#aaa")
    ax.text(11.5, 3.75, "Architecture Decisions", ha="center", fontsize=7, color="#aaa")

    subs = [
        (0.3, 2.85, "project.yaml", C["mind"]),
        (1.5, 2.85, "handoff.md", C["mind"]),
        (2.7, 2.85, "modules/", C["mind"]),
        (3.9, 2.85, "thoughts/", C["mind"]),
    ]
    for x, y, t, c in subs:
        box(ax, x, y, 1.1, 0.6, t, c, 7)

    box(ax, 5.3, 2.85, 1.5, 0.6, "registry.yaml", C["skills"], 7)
    box(ax, 7.0, 2.85, 1.5, 0.6, "schema.json", C["skills"], 7)

    box(ax, 3.5, 1.2, 7, 0.9, "agentmind CLI", C["cli"], 14, True)
    ax.text(7, 0.95, "init | distill | verify | status | module add | skill list/info/run/add",
            ha="center", fontsize=7, color="#aaa")

    ax.text(0.3, 0.15, "Flow: External Agent -> AGENTS.md -> YAML Context -> Code -> Thought Distillation -> Git",
            fontsize=7, color="#888")

    fig.tight_layout()
    fig.savefig(OUT_DIR / "architecture.svg", dpi=150, facecolor="#1a1a2e",
                edgecolor="none", bbox_inches="tight", pad_inches=0.3)
    plt.close()
    print("ok: architecture.svg")


def generate_workflow():
    fig, ax = plt.subplots(1, 1, figsize=(14, 4.5))
    ax.set_xlim(0, 14); ax.set_ylim(0, 4.5); ax.axis("off")
    setup(ax, "AgentMind Workflow")

    steps = [
        ("1. Startup", "Read project.yaml\n+ modules/*.yaml\n+ handoff.md", C["mind"]),
        ("2. Code", "Respect frozen_elements\nDon't cross layers", C["agent"]),
        ("3. Commit", "git commit\ncode changes", C["cli"]),
        ("4. Distill", "Generate thoughts/*.md\nUpdate module YAML\nUpdate handoff.md", C["skills"]),
        ("5. Verify", "agentmind verify\nagentmind status", C["docs"]),
    ]
    for i, (title, desc, color) in enumerate(steps):
        x = 1 + i * 2.6
        box(ax, x, 2.0, 2.2, 1.0, title, color, 10, True)
        ax.text(x + 1.1, 1.8, desc, ha="center", fontsize=6.5, color="#aaa", linespacing=1.3)
        if i < 4:
            arrow(ax, x + 2.2, 2.5, x + 2.55, 2.5)

    ax.annotate("", xy=(1.1, 1.3), xytext=(11.7, 2.5),
                arrowprops=dict(arrowstyle="->", color="#E74C3C", lw=1.5,
                               connectionstyle="arc3,rad=-.48", linestyle="dashed"))
    ax.text(7, 0.4, "Iteration Loop: distill -> verify -> next agent reads handoff.md",
            ha="center", fontsize=8, color="#E74C3C")

    fig.tight_layout()
    fig.savefig(OUT_DIR / "workflow.svg", dpi=150, facecolor="#1a1a2e",
                edgecolor="none", bbox_inches="tight", pad_inches=0.3)
    plt.close()
    print("ok: workflow.svg")


def generate_skills():
    fig, ax = plt.subplots(1, 1, figsize=(12, 5))
    ax.set_xlim(0, 12); ax.set_ylim(0, 5); ax.axis("off")
    setup(ax, "6 Core Skills")

    skills = [
        ("project-brief", "Project-level\nbriefing", C["mind"], 0),
        ("module-context", "Module context\nwith constraints", C["mind"], 1),
        ("handoff", "Handoff summary\nfor next agent", C["skills"], 2),
        ("thought-chain", "Task distillation\nfor handover", C["skills"], 3),
        ("decision-lookup", "Search ADR\n& decisions", C["docs"], 4),
        ("tech-debt", "Tech debt list\nby severity", C["cli"], 5),
    ]
    for name, desc, color, i in skills:
        x = 1.2 + (i % 3) * 4
        y = 3.5 if i < 3 else 1.5
        box(ax, x, y, 3.2, 1.2, name, color, 9, True)
        ax.text(x + 1.6, y + 0.4, desc, ha="center", fontsize=7, color="#ddd")

    for cat, c, x in [("context", C["mind"], 3), ("history", C["skills"], 7), ("audit", C["docs"], 11)]:
        ax.text(x, 4.5, cat, fontsize=7, color=c)

    fig.tight_layout()
    fig.savefig(OUT_DIR / "skills.svg", dpi=150, facecolor="#1a1a2e",
                edgecolor="none", bbox_inches="tight", pad_inches=0.3)
    plt.close()
    print("ok: skills.svg")


if __name__ == "__main__":
    print("generating diagrams...")
    generate_arch()
    generate_workflow()
    generate_skills()
    print("done -> docs/diagrams/")
