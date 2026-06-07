"""
Mark a prediction as resolved and trigger the post-mortem loop.

Usage:
    python scripts/resolve_prediction.py \\
        --id P-2026-06-07-1 \\
        --outcome hit \\
        --evidence https://fred.stlouisfed.org/... \\
        [--notes "Rate held as predicted; jobs print was the key signal"]

Outcomes:
    hit   — prediction was correct (outcome_int = 1)
    miss  — prediction was wrong   (outcome_int = 0)
    void  — kill_criteria triggered before horizon (excluded from Brier)

After resolving, the script:
  1. Updates scorecard/predictions.json
  2. Computes Brier contribution (hit/miss only)
  3. Calls the post-mortem skill prompt (prints instructions for Claude to run)
  4. Recomputes scorecard/calibration_summary.md from improvement_log.json
"""
import argparse
import json
import math
import sys
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREDICTIONS_FILE = ROOT / "scorecard" / "predictions.json"
IMPROVEMENT_LOG  = ROOT / "scorecard" / "improvement_log.json"
CALIBRATION_FILE = ROOT / "scorecard" / "calibration_summary.md"


# ── helpers ──────────────────────────────────────────────────────────────────
def load_json(path: Path) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_json(path: Path, data: dict) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    print(f"  Updated: {path.relative_to(ROOT)}")


def brier(confidence: float, outcome_int: int) -> float:
    return round((confidence - outcome_int) ** 2, 4)


# ── resolve ───────────────────────────────────────────────────────────────────
def resolve(pred_id: str, outcome: str, evidence: str, notes: str) -> dict:
    data = load_json(PREDICTIONS_FILE)
    preds = data.get("predictions", [])

    match = next((p for p in preds if p.get("id") == pred_id), None)
    if match is None:
        sys.exit(f"ERROR: prediction '{pred_id}' not found in predictions.json")
    if match.get("resolution", "pending") != "pending":
        sys.exit(f"ERROR: '{pred_id}' already resolved as '{match['resolution']}'")

    outcome_int = {"hit": 1, "miss": 0, "void": None}[outcome]
    confidence  = float(match["confidence"])
    bc = brier(confidence, outcome_int) if outcome_int is not None else None

    match["resolution"]       = outcome
    match["resolved_date"]    = date.today().isoformat()
    match["resolved_evidence"] = evidence
    match["resolved_notes"]   = notes
    match["brier_contribution"] = bc

    save_json(PREDICTIONS_FILE, data)
    print(f"  Marked {pred_id} as {outcome.upper()}  |  Brier: {bc}")
    return match


# ── lesson scaffold ───────────────────────────────────────────────────────────
def scaffold_lesson(pred: dict) -> dict:
    """
    Build a lesson object stub. The post-mortem skill fills in the qualitative
    fields (what_worked, what_failed, signal_missed, adjustment_rule).
    The numeric fields are computed here deterministically.
    """
    log = load_json(IMPROVEMENT_LOG)
    n   = len(log["lessons"]) + 1
    lid = f"L-{pred['resolved_date']}-{n:03d}"

    # horizon_days
    try:
        h_days = (
            datetime.fromisoformat(pred["horizon"]) -
            datetime.fromisoformat(pred.get("post", pred["resolved_date"]).split("/")[-1] or pred["resolved_date"])
        ).days
    except Exception:
        h_days = None

    # tag from domain (base tags; post-mortem skill adds more)
    domain = pred.get("domain", "public")
    tags   = [domain]

    lesson = {
        "lesson_id":          lid,
        "date_resolved":      pred["resolved_date"],
        "prediction_id":      pred["id"],
        "outcome":            pred["resolution"],
        "stated_confidence":  float(pred["confidence"]),
        "brier_contribution": pred["brier_contribution"],
        "domain":             domain,
        "tags":               tags,
        "horizon_days":       h_days,
        "what_worked":        "[POST-MORTEM: fill in]",
        "what_failed":        "[POST-MORTEM: fill in]",
        "signal_missed":      None,
        "confidence_bias":    "[POST-MORTEM: over | under | calibrated]",
        "adjustment_rule":    "[POST-MORTEM: one-sentence rule]",
        "superseded_by":      None,
        "_notes":             pred.get("resolved_notes", ""),
    }
    log["lessons"].append(lesson)
    save_json(IMPROVEMENT_LOG, log)
    return lesson


# ── calibration recompute ─────────────────────────────────────────────────────
def recompute_calibration() -> None:
    log   = load_json(IMPROVEMENT_LOG)
    preds = load_json(PREDICTIONS_FILE)["predictions"]

    resolved = [l for l in log["lessons"] if l["outcome"] in ("hit", "miss")]
    n_total  = len(resolved)
    n_hits   = sum(1 for l in resolved if l["outcome"] == "hit")
    briers   = [l["brier_contribution"] for l in resolved if l["brier_contribution"] is not None]
    mean_b   = round(sum(briers) / len(briers), 4) if briers else None
    hit_rate = round(n_hits / n_total, 3) if n_total else None

    # per-domain
    domains = {}
    for l in resolved:
        d = l["domain"]
        domains.setdefault(d, []).append(l["brier_contribution"] or 0)

    # per-tag (n>=3 only for display)
    tag_map = {}
    for l in resolved:
        for t in l.get("tags", []):
            tag_map.setdefault(t, []).append(l["brier_contribution"] or 0)
    tag_rows = {t: bs for t, bs in tag_map.items() if len(bs) >= 3}

    # horizon buckets
    buckets = {"≤30": [], "31–90": [], "91–180": [], ">180": []}
    for l in resolved:
        hd = l.get("horizon_days")
        if hd is None:
            continue
        if   hd <= 30:  buckets["≤30"].append(l["brier_contribution"] or 0)
        elif hd <= 90:  buckets["31–90"].append(l["brier_contribution"] or 0)
        elif hd <= 180: buckets["91–180"].append(l["brier_contribution"] or 0)
        else:           buckets[">180"].append(l["brier_contribution"] or 0)

    # adjustment rules in effect
    rules = [
        l["adjustment_rule"] for l in log["lessons"]
        if l["adjustment_rule"] not in (None, "[POST-MORTEM: one-sentence rule]")
        and l["superseded_by"] is None
    ]

    # signals missed (non-null)
    missed = [
        l["signal_missed"] for l in log["lessons"]
        if l["signal_missed"] and l["outcome"] == "miss"
    ]

    def mb(lst):
        return f"{round(sum(lst)/len(lst), 3):.3f}" if lst else "—"

    def bias_label(bs, confs):
        if not bs:
            return "unknown"
        mean_b_  = sum(bs) / len(bs)
        if   mean_b_ > 0.20:  return "over-confident"
        elif mean_b_ < 0.05:  return "under-confident"
        else:                  return "calibrated"

    domain_rows = ""
    for d, bs in domains.items():
        confs = [l["stated_confidence"] for l in resolved if l["domain"] == d]
        domain_rows += f"| {d:<7} | {len(bs)} | {mb(bs):<9} | {bias_label(bs, confs):<9} | — |\n"
    if not domain_rows:
        domain_rows = "| —       | 0 | —         | unknown   | — |\n"

    tag_section = ""
    if tag_rows:
        tag_section = "| Tag | n | Mean Brier | Note |\n|-----|---|-----------|------|\n"
        for t, bs in sorted(tag_rows.items(), key=lambda x: -len(x[1])):
            tag_section += f"| {t} | {len(bs)} | {mb(bs)} | — |\n"
    else:
        tag_section = "No tags with n ≥ 3 yet.\n"

    rules_section = "\n".join(f"- {r}" for r in rules) if rules else "None yet."
    missed_section = "\n".join(f"- {m}" for m in set(missed)) if missed else "None identified yet."

    horizon_rows = ""
    for label, bs in buckets.items():
        horizon_rows += f"| {label:<12} | {len(bs)} | {mb(bs):<9} | — |\n"

    calibration_status = "no data yet" if not briers else (
        "well-calibrated" if mean_b < 0.10 else
        "over-confident" if mean_b > 0.20 else
        "acceptable"
    )

    md = f"""# Calibration Summary — Auto-generated by post-mortem skill

*Updated every time a prediction resolves. Injected into ideate, draft, and council
prompts. Read this before forming any confidence estimate.*

---

## Overall stats
- Predictions resolved: {n_total}
- Mean Brier score: {f"{mean_b:.4f}" if mean_b is not None else "n/a"}  (0 = perfect, 0.25 = random, 1 = maximally wrong)
- Hit rate: {f"{hit_rate:.1%}" if hit_rate is not None else "n/a"}
- Calibration status: **{calibration_status}**

---

## Calibration by domain
| Domain  | n | Mean Brier | Bias      | Note |
|---------|---|-----------|-----------|------|
{domain_rows}
---

## Calibration by tag
*Only tags with n ≥ 3 are shown — smaller samples are noise.*

{tag_section}
---

## Known confidence biases
*Auto-populated as patterns emerge. Apply these as prior adjustments.*

No patterns yet. Check back after 10+ resolved predictions.

---

## Adjustment rules in effect
*One-sentence rules extracted from post-mortems. Apply at draft time.*

{rules_section}

---

## Systematic signals missed
*Recurring signals that were present in research but not weighted correctly.*

{missed_section}

---

## Horizon accuracy
| Horizon     | n | Mean Brier | Note |
|-------------|---|-----------|------|
{horizon_rows}
---

*Generated by `scripts/resolve_prediction.py` + post-mortem skill.
Source data: `scorecard/improvement_log.json`.*
"""

    CALIBRATION_FILE.write_text(md, encoding="utf-8")
    print(f"  Recomputed: {CALIBRATION_FILE.relative_to(ROOT)}")


# ── post-mortem prompt ────────────────────────────────────────────────────────
def print_postmortem_prompt(lesson: dict) -> None:
    print("\n" + "="*70)
    print("NEXT STEP: run the post-mortem skill to fill in the qualitative fields.")
    print("="*70)
    print(f"""
Invoke the post-mortem skill for lesson {lesson['lesson_id']}:

  Prediction : {lesson['prediction_id']}
  Outcome    : {lesson['outcome'].upper()}
  Brier      : {lesson['brier_contribution']}
  Domain     : {lesson['domain']}

The skill should:
  1. Read drafts/<post-date>/draft.md and research/<post-date>/notes.md
  2. Fill in: what_worked, what_failed, signal_missed, confidence_bias,
     adjustment_rule, and add domain-specific tags
  3. Update scorecard/improvement_log.json with the completed lesson
  4. Recompute scorecard/calibration_summary.md

Run:  /post-mortem {lesson['lesson_id']}
""")


# ── main ──────────────────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="Resolve a prediction and trigger post-mortem.")
    parser.add_argument("--id",       required=True,  help="Prediction ID, e.g. P-2026-06-07-1")
    parser.add_argument("--outcome",  required=True,  choices=["hit", "miss", "void"])
    parser.add_argument("--evidence", required=True,  help="URL confirming the resolution")
    parser.add_argument("--notes",    default="",     help="Brief human note on what happened")
    args = parser.parse_args()

    print(f"\nResolving {args.id} as {args.outcome.upper()}...")
    pred   = resolve(args.id, args.outcome, args.evidence, args.notes)
    lesson = scaffold_lesson(pred)
    recompute_calibration()
    print_postmortem_prompt(lesson)
    print("\nDone. Calibration summary updated.\n")


if __name__ == "__main__":
    main()
