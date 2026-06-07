"""
Post-2 visuals — clean redesign.
Key changes from v1:
  - No overlapping text / labels
  - Muted professional palette (no harsh yellow)
  - More whitespace and breathing room
  - Simplified labels — architecture overview, not a spec sheet
  - Clear visual hierarchy: title > stage label > description > annotation
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import numpy as np

OUT = Path("drafts/2026-06-08")
OUT.mkdir(parents=True, exist_ok=True)

# ── palette ─────────────────────────────────────────────────────────────────
BG        = "#0E1117"   # near-black background
AUTO_FILL = "#1C2B3A"   # autonomous stages
AUTO_BDR  = "#3A5470"
RSCH_FILL = "#142035"   # research / council (slightly different hue)
RSCH_BDR  = "#2A4A6A"
GATE_FILL = "#1E1600"   # human gate — dark amber (no harsh yellow)
GATE_BDR  = "#8A6C20"
GATE_TXT  = "#C8A830"
PUB_FILL  = "#0A1A0E"   # publish path
PUB_BDR   = "#2D7040"
PUB_TXT   = "#4CAF72"
KILL_CLR  = "#CC4444"   # kill path — arrows + text only
TEXT_PRI  = "#E2E8F0"   # primary text
TEXT_SEC  = "#7A8FA6"   # secondary / descriptions
TEXT_ANN  = "#4A6070"   # annotations / file labels
ARROW_CLR = "#3A5060"


# ════════════════════════════════════════════════════════════════════════════
# HELPERS
# ════════════════════════════════════════════════════════════════════════════
def stage_box(ax, x, y, w, h,
              label, desc="",
              fill=AUTO_FILL, border=AUTO_BDR,
              label_color=TEXT_PRI, desc_color=TEXT_SEC,
              label_size=11, desc_size=8.5, border_lw=1.5):
    rect = FancyBboxPatch((x, y), w, h,
                          boxstyle="round,pad=0.12",
                          facecolor=fill, edgecolor=border, linewidth=border_lw)
    ax.add_patch(rect)
    label_y = y + h/2 + (0.14 if desc else 0)
    ax.text(x + w/2, label_y, label,
            ha="center", va="center",
            fontsize=label_size, fontweight="bold", color=label_color)
    if desc:
        ax.text(x + w/2, y + h/2 - 0.20, desc,
                ha="center", va="center",
                fontsize=desc_size, color=desc_color)


def arr(ax, x1, y1, x2, y2, color=ARROW_CLR, lw=1.5):
    ax.annotate("",
                xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(
                    arrowstyle="-|>",
                    color=color, lw=lw,
                    mutation_scale=12,
                ))


def ann(ax, x, y, text, color=TEXT_ANN, ha="left", fontsize=8):
    ax.text(x, y, text, ha=ha, va="center",
            fontsize=fontsize, color=color, style="italic")


# ════════════════════════════════════════════════════════════════════════════
# 1. PIPELINE DIAGRAM
# ════════════════════════════════════════════════════════════════════════════
def make_pipeline():
    W, H = 18, 12
    fig, ax = plt.subplots(figsize=(W, H))
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")

    # ── Title ────────────────────────────────────────────────────────────────
    ax.text(W/2, 11.5, "Open Source Capitalist — Pipeline Architecture",
            ha="center", va="center",
            fontsize=15, fontweight="bold", color=TEXT_PRI)

    # ── Row 1: TRIGGER → IDEATE → RESEARCH → CLAIMS LEDGER ──────────────────
    BW, BH = 3.2, 1.0   # box width, box height
    row1_y = 9.5
    xs = [0.4, 3.9, 7.4, 10.9]

    stage_box(ax, xs[0], row1_y, BW, BH,
              "TRIGGER", "Task Scheduler  06:30",
              fill=RSCH_FILL, border=RSCH_BDR)

    arr(ax, xs[0]+BW, row1_y+BH/2, xs[1], row1_y+BH/2)

    stage_box(ax, xs[1], row1_y, BW, BH,
              "IDEATE", "anti-repeat · what moved · kill switch")

    arr(ax, xs[1]+BW, row1_y+BH/2, xs[2], row1_y+BH/2)

    stage_box(ax, xs[2], row1_y, BW, BH,
              "RESEARCH", "FRED · EDGAR · stooq · RSS",
              fill=RSCH_FILL, border=RSCH_BDR)

    arr(ax, xs[2]+BW, row1_y+BH/2, xs[3], row1_y+BH/2)

    stage_box(ax, xs[3], row1_y, BW, BH,
              "CLAIMS LEDGER", "cite-or-cut · bind every number",
              fill=RSCH_FILL, border=RSCH_BDR)

    # ── Connector: CLAIMS LEDGER down to DRAFT ───────────────────────────────
    cx = xs[3] + BW/2
    arr(ax, cx, row1_y, cx, 8.1)
    ann(ax, cx + 0.1, 8.55, "claims-ledger.json", fontsize=7.5)

    # ── Row 2: DRAFT ← COUNCIL ← REVISE (right-to-left) ─────────────────────
    row2_y = 7.0
    xs2 = [10.9, 7.4, 3.9]   # DRAFT, COUNCIL, REVISE

    stage_box(ax, xs2[0], row2_y, BW, BH,
              "DRAFT", "voice skill · runs last")

    arr(ax, xs2[0], row2_y+BH/2, xs2[1]+BW, row2_y+BH/2)

    stage_box(ax, xs2[1], row2_y, BW, BH,
              "COUNCIL", "5 agents · argument QA only",
              fill=RSCH_FILL, border=RSCH_BDR)

    arr(ax, xs2[1], row2_y+BH/2, xs2[2]+BW, row2_y+BH/2)

    stage_box(ax, xs2[2], row2_y, BW, BH,
              "REVISE", "voice runs last again")

    # ── Connector: REVISE down to QUEUE ─────────────────────────────────────
    rev_cx = xs2[2] + BW/2
    arr(ax, rev_cx, row2_y, rev_cx, 5.85)

    # ── QUEUE ────────────────────────────────────────────────────────────────
    row3_y = 4.75
    stage_box(ax, xs2[2], row3_y, BW, BH,
              "QUEUE", "pending.json · owner notified")

    # ── Connector: QUEUE down to HUMAN GATE ─────────────────────────────────
    arr(ax, rev_cx, row3_y, rev_cx, 3.6)

    # ── HUMAN GATE ───────────────────────────────────────────────────────────
    gate_x, gate_y, gate_w = 2.8, 2.4, 4.2
    rect = FancyBboxPatch((gate_x, gate_y), gate_w, BH,
                          boxstyle="round,pad=0.12",
                          facecolor=GATE_FILL, edgecolor=GATE_BDR, linewidth=2.5)
    ax.add_patch(rect)
    ax.text(gate_x + gate_w/2, gate_y + BH/2 + 0.14,
            "HUMAN GATE", ha="center", va="center",
            fontsize=11, fontweight="bold", color=GATE_TXT)
    ax.text(gate_x + gate_w/2, gate_y + BH/2 - 0.20,
            "Shaurya reads, edits, approves or kills",
            ha="center", va="center", fontsize=8.5, color=TEXT_SEC)

    # ── APPROVE path: HUMAN GATE → send_post.py → SCORECARD ─────────────────
    arr(ax, gate_x+gate_w, gate_y+BH/2, 8.0, gate_y+BH/2, color=PUB_BDR, lw=2.0)
    ann(ax, 7.15, gate_y+BH/2+0.28, "APPROVED.token", color=PUB_TXT, fontsize=8)

    stage_box(ax, 8.0, gate_y, 3.0, BH,
              "send_post.py --live", "email → Substack",
              fill=PUB_FILL, border=PUB_BDR,
              label_color=PUB_TXT, desc_color=PUB_TXT,
              label_size=10, border_lw=2.0)

    arr(ax, 11.0, gate_y+BH/2, 12.3, gate_y+BH/2, color=PUB_BDR, lw=2.0)

    stage_box(ax, 12.3, gate_y, 3.0, BH,
              "SCORECARD", "hit/miss logged · Brier updated",
              fill=PUB_FILL, border=PUB_BDR,
              label_color=PUB_TXT, desc_color=PUB_TXT,
              border_lw=2.0)

    # ── KILL path: down from HUMAN GATE ──────────────────────────────────────
    arr(ax, gate_x+gate_w/2, gate_y, gate_x+gate_w/2, 1.3, color=KILL_CLR, lw=1.8)
    ax.text(gate_x+gate_w/2 + 0.15, 1.75,
            "KILLED — no post today", ha="left",
            fontsize=9, color=KILL_CLR, style="italic")
    ax.text(gate_x+gate_w/2 + 0.15, 1.38,
            "\"no post today\" is a valid, expected outcome",
            ha="left", fontsize=8, color=TEXT_ANN, style="italic")

    # ── Section label: AUTONOMOUS ────────────────────────────────────────────
    ax.text(0.25, 10.7, "AUTONOMOUS", fontsize=8, color=TEXT_ANN,
            fontweight="bold", va="center")
    ax.plot([0.25, 15.0], [10.45, 10.45], color=TEXT_ANN, lw=0.6, alpha=0.4)

    ax.text(0.25, 4.3, "HUMAN-CONTROLLED", fontsize=8, color=GATE_TXT,
            fontweight="bold", va="center", alpha=0.8)
    ax.plot([0.25, 15.0], [4.05, 4.05], color=GATE_BDR, lw=0.6, alpha=0.4)

    # ── Legend ───────────────────────────────────────────────────────────────
    legend_y = 0.55
    items = [
        (AUTO_FILL, AUTO_BDR, TEXT_PRI,  "Autonomous stage"),
        (RSCH_FILL, RSCH_BDR, TEXT_PRI,  "Research / AI council"),
        (GATE_FILL, GATE_BDR, GATE_TXT,  "Human gate (required)"),
        (PUB_FILL,  PUB_BDR,  PUB_TXT,   "Publish path"),
        (BG,        KILL_CLR, KILL_CLR,  "Kill / no-post path"),
    ]
    step = 3.3
    for i, (fill, bdr, txt, label) in enumerate(items):
        lx = 0.5 + i * step
        rect = FancyBboxPatch((lx, legend_y), 0.35, 0.35,
                              boxstyle="round,pad=0.05",
                              facecolor=fill, edgecolor=bdr, linewidth=1.5)
        ax.add_patch(rect)
        ax.text(lx + 0.5, legend_y + 0.175, label,
                va="center", fontsize=8.5, color=TEXT_PRI)

    plt.tight_layout(pad=0.4)
    path = OUT / "diagram_pipeline.png"
    plt.savefig(path, dpi=160, bbox_inches="tight", facecolor=BG)
    plt.close()
    print(f"Saved: {path}")


# ════════════════════════════════════════════════════════════════════════════
# 2. PREDICTION ANATOMY
# ════════════════════════════════════════════════════════════════════════════
def make_prediction_anatomy():
    W, H = 16, 9
    fig, ax = plt.subplots(figsize=(W, H))
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")

    ax.text(W/2, 8.6, "Anatomy of a Prediction Object",
            ha="center", fontsize=14, fontweight="bold", color=TEXT_PRI)
    ax.text(W/2, 8.2,
            "Every flagship take ships exactly one of these. Six fields. All required.",
            ha="center", fontsize=9.5, color=TEXT_SEC)

    # ── Central prediction object ─────────────────────────────────────────────
    cx, cy, cw, ch = 5.0, 1.5, 6.0, 5.8
    rect = FancyBboxPatch((cx, cy), cw, ch,
                          boxstyle="round,pad=0.2",
                          facecolor="#111825", edgecolor=GATE_BDR, linewidth=2.0)
    ax.add_patch(rect)
    ax.text(cx + cw/2, cy + ch - 0.42,
            "PREDICTION OBJECT",
            ha="center", fontsize=11, fontweight="bold", color=GATE_TXT)

    # Divider line
    ax.plot([cx + 0.3, cx + cw - 0.3], [cy + ch - 0.72, cy + ch - 0.72],
            color=GATE_BDR, lw=0.8, alpha=0.6)

    fields = [
        ("claim",         "Named entity + direction"),
        ("prior",         "Stated consensus view"),
        ("prediction",    "Specific, falsifiable call"),
        ("horizon",       "Resolution date (hard deadline)"),
        ("confidence",    "Decimal probability  0.0 – 1.0"),
        ("kill_criteria", "What would prove this wrong early"),
    ]
    row_h = (ch - 1.0) / len(fields)
    for i, (key, desc) in enumerate(fields):
        fy = cy + ch - 1.05 - i * row_h
        # subtle row shading
        if i % 2 == 0:
            row_rect = FancyBboxPatch((cx + 0.1, fy - row_h*0.35),
                                     cw - 0.2, row_h * 0.75,
                                     boxstyle="square,pad=0",
                                     facecolor="#1A2535", edgecolor="none")
            ax.add_patch(row_rect)
        ax.text(cx + 0.35, fy, f"{key}",
                fontsize=9.5, color=GATE_TXT, fontweight="bold", va="center")
        ax.text(cx + 2.0, fy, desc,
                fontsize=9.5, color=TEXT_PRI, va="center")

    # ── Resolution states (left column) ──────────────────────────────────────
    states = [
        ("#1A4A1E", "#3CA060", "#5BCF82", "HIT",     "Resolved correctly\nby horizon date"),
        ("#4A1A1A", "#A03030", "#E06060", "MISS",    "Resolved incorrectly\nPermanently logged"),
        ("#2A2A2A", "#4A5060", "#9AAABB", "PENDING", "Horizon not yet\nreached"),
        ("#1A1E3A", "#2A4080", "#5080C0", "VOID",    "Kill criteria triggered\nbefore horizon"),
    ]
    state_x, state_w, state_h = 0.3, 2.6, 1.05
    for i, (fill, bdr, txt, label, desc) in enumerate(states):
        sy = 6.5 - i * 1.3
        rect = FancyBboxPatch((state_x, sy), state_w, state_h,
                              boxstyle="round,pad=0.1",
                              facecolor=fill, edgecolor=bdr, linewidth=1.5)
        ax.add_patch(rect)
        ax.text(state_x + 0.55, sy + state_h/2, label,
                ha="center", va="center",
                fontsize=10, fontweight="bold", color=txt)
        ax.text(state_x + 1.1, sy + state_h/2, desc,
                ha="left", va="center",
                fontsize=7.5, color=TEXT_SEC)
        # connecting arrow to prediction object
        ax.annotate("",
                    xy=(cx, cy + ch * (0.78 - i * 0.165)),
                    xytext=(state_x + state_w, sy + state_h/2),
                    arrowprops=dict(arrowstyle="-|>", color=bdr,
                                   lw=1.0, mutation_scale=9,
                                   connectionstyle="arc3,rad=0.08"))

    ax.text(state_x + state_w/2 - 0.2, 7.85, "Resolution States",
            ha="center", fontsize=9, fontweight="bold", color=TEXT_SEC)

    # ── Scoring outputs (right column) ───────────────────────────────────────
    outputs = [
        (GATE_FILL,  GATE_BDR,  GATE_TXT, "Hit Rate",      "Hits / (Hits + Misses)"),
        (RSCH_FILL,  "#3A6AAA",  "#6AAAD8", "Brier Score",  "Mean(f − o)²   lower = better"),
        (PUB_FILL,   PUB_BDR,   PUB_TXT,  "Calibration",   "Stated conf. vs actual rate"),
    ]
    out_x, out_w, out_h = 12.3, 3.4, 0.95
    ax.text(out_x + out_w/2, 7.85, "Scoring Outputs",
            ha="center", fontsize=9, fontweight="bold", color=TEXT_SEC)
    for i, (fill, bdr, txt, label, formula) in enumerate(outputs):
        oy = 6.65 - i * 1.35
        rect = FancyBboxPatch((out_x, oy), out_w, out_h,
                              boxstyle="round,pad=0.1",
                              facecolor=fill, edgecolor=bdr, linewidth=1.5)
        ax.add_patch(rect)
        ax.text(out_x + out_w/2, oy + out_h/2 + 0.12, label,
                ha="center", va="center",
                fontsize=10, fontweight="bold", color=txt)
        ax.text(out_x + out_w/2, oy + out_h/2 - 0.18, formula,
                ha="center", va="center",
                fontsize=7.5, color=TEXT_SEC)
        # connecting arrow from prediction object
        ax.annotate("",
                    xy=(out_x, oy + out_h/2),
                    xytext=(cx + cw, cy + ch * (0.75 - i * 0.25)),
                    arrowprops=dict(arrowstyle="-|>", color=bdr,
                                   lw=1.0, mutation_scale=9,
                                   connectionstyle="arc3,rad=-0.1"))

    # ── Bottom note ───────────────────────────────────────────────────────────
    ax.text(W/2, 0.5,
            "Prediction objects are immutable once created. Misses are never deleted from the scorecard.",
            ha="center", fontsize=8.5, color=KILL_CLR, style="italic", alpha=0.9)

    plt.tight_layout(pad=0.4)
    path = OUT / "diagram_prediction.png"
    plt.savefig(path, dpi=160, bbox_inches="tight", facecolor=BG)
    plt.close()
    print(f"Saved: {path}")


# ════════════════════════════════════════════════════════════════════════════
# 3. BRIER SCORE & CALIBRATION
# ════════════════════════════════════════════════════════════════════════════
def make_brier_chart():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6.5))
    fig.patch.set_facecolor(BG)
    fig.suptitle("Brier Score & Calibration — How Predictions Are Graded",
                 fontsize=13, fontweight="bold", color=TEXT_PRI, y=0.98)

    for ax in (ax1, ax2):
        ax.set_facecolor("#111825")
        for spine in ax.spines.values():
            spine.set_color(AUTO_BDR)
        ax.tick_params(colors=TEXT_SEC, labelsize=9)
        ax.xaxis.label.set_color(TEXT_SEC)
        ax.yaxis.label.set_color(TEXT_SEC)
        ax.title.set_color(TEXT_PRI)
        ax.grid(alpha=0.15, color=AUTO_BDR, linewidth=0.8)

    # ── Left: calibration curve ───────────────────────────────────────────────
    conf = np.linspace(0.4, 1.0, 200)

    # Perfect calibration
    ax1.plot(conf, conf, color=PUB_TXT, lw=2.0, label="Perfect calibration", zorder=3)
    ax1.fill_between(conf, conf - 0.08, conf + 0.08,
                     alpha=0.10, color=PUB_TXT)

    # Over-confident pundit
    pundit = np.clip(conf * 0.5 + 0.28, 0, 1)
    ax1.plot(conf, pundit, color=KILL_CLR, lw=1.8, linestyle="--",
             label="Over-confident pundit", zorder=2)

    # Under-confident hedger
    hedger = np.clip(conf * 0.6 + 0.18, 0, 1)
    ax1.plot(conf, hedger, color="#5080C0", lw=1.8, linestyle=":",
             label="Under-confident hedger", zorder=2)

    # Target OSC calibration — close to perfect
    rng = np.random.default_rng(42)
    osc_conf   = np.array([0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90])
    osc_actual = osc_conf + rng.uniform(-0.04, 0.04, len(osc_conf))
    osc_actual = np.clip(osc_actual, 0, 1)
    ax1.scatter(osc_conf, osc_actual, color=GATE_TXT, s=70, zorder=5,
                label="OSC target", marker="D", edgecolors="#8A6C20", linewidths=0.8)

    ax1.set_xlabel("Stated confidence", fontsize=10)
    ax1.set_ylabel("Actual hit rate", fontsize=10)
    ax1.set_title("Calibration Curve", fontsize=11, fontweight="bold", pad=12)
    ax1.set_xlim(0.42, 1.01)
    ax1.set_ylim(0.28, 1.01)
    legend = ax1.legend(fontsize=8.5, facecolor="#1C2B3A",
                        labelcolor=TEXT_PRI, edgecolor=AUTO_BDR,
                        loc="upper left", framealpha=0.9)
    ax1.text(0.44, 0.32,
             "A well-calibrated forecaster's diamonds hug the green line.",
             fontsize=8, color=TEXT_ANN, style="italic")

    # ── Right: Brier score bar chart ──────────────────────────────────────────
    scenarios = [
        ("Said 0.90,  was right",  (0.9 - 1)**2, PUB_TXT),
        ("Said 0.70,  was right",  (0.7 - 1)**2, PUB_TXT),
        ("Said 0.60,  was right",  (0.6 - 1)**2, "#5080C0"),
        ("Said 0.50,  coin flip",  (0.5 - 1)**2, TEXT_ANN),
        ("Said 0.70,  was WRONG",  (0.7 - 0)**2, KILL_CLR),
        ("Said 0.90,  was WRONG",  (0.9 - 0)**2, KILL_CLR),
    ]

    labels = [s[0] for s in scenarios]
    scores = [s[1] for s in scenarios]
    colors = [s[2] for s in scenarios]

    bars = ax2.barh(labels, scores, color=colors, edgecolor="#0E1117",
                    height=0.55, linewidth=0.8)
    for bar, score in zip(bars, scores):
        ax2.text(score + 0.012, bar.get_y() + bar.get_height()/2,
                 f"{score:.2f}",
                 va="center", fontsize=9.5, color=TEXT_PRI, fontweight="bold")

    ax2.axvline(0.25, color=TEXT_ANN, lw=1.0, linestyle="--", alpha=0.7)
    ax2.text(0.255, 5.6, "random\nguessing\n(0.25)",
             fontsize=7.5, color=TEXT_ANN, style="italic", va="top")

    ax2.set_xlabel("Brier Score  (lower = better,  0 = perfect)", fontsize=10)
    ax2.set_title("Brier Score = (probability − outcome)²",
                  fontsize=11, fontweight="bold", pad=12)
    ax2.set_xlim(0, 1.05)
    ax2.tick_params(axis="y", labelsize=9)

    ax2.text(0.02, -0.85,
             "outcome = 1 if correct, 0 if wrong.  Score aggregated across all calls over time.",
             fontsize=7.5, color=TEXT_ANN, style="italic",
             transform=ax2.transData)

    plt.tight_layout(rect=[0, 0, 1, 0.96], pad=1.5)
    path = OUT / "chart_brier.png"
    plt.savefig(path, dpi=160, bbox_inches="tight", facecolor=BG)
    plt.close()
    print(f"Saved: {path}")


if __name__ == "__main__":
    make_pipeline()
    make_prediction_anatomy()
    make_brier_chart()
    print("\nAll visuals ready in", OUT)
