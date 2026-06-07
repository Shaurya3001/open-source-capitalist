#!/usr/bin/env python3
"""Open Source Capitalist — pipeline driver (resumable state machine).

This is a SCAFFOLD/orchestration spine. The intelligent stages (ideate, research,
draft, council, revise) are performed by Claude Code invoking the project skills;
this file tracks state, enforces the held-by-default invariant, and wires the
deterministic steps. It NEVER sends — publishing is scripts/send_post.py, human-only.

Usage:
    python orchestrator.py --date today          # run ideate -> queue, stop at gate
    python orchestrator.py --date 2026-06-07 --status
    python orchestrator.py --resolve-scorecard   # grade matured predictions
"""
import argparse
import datetime as dt
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STAGES = ["ideate", "research", "claims-ledger", "draft", "council",
          "revise", "queue", "AWAITING_APPROVAL"]


def today() -> str:
    return dt.date.today().isoformat()


def state_path(date: str) -> Path:
    return ROOT / "state" / f"run-{date}.json"


def load_state(date: str) -> dict:
    p = state_path(date)
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {"date": date, "stage": None, "status": "new", "history": []}


def save_state(state: dict) -> None:
    state_path(state["date"]).write_text(
        json.dumps(state, indent=2), encoding="utf-8")


def advance(date: str) -> None:
    """Mark the run ready for Claude to execute the next stage.

    The orchestrator does not call the LLM itself; it records intent so a Claude
    Code session (or the scheduled agent) picks up the correct next stage. This keeps
    the state machine resumable and the autonomy bounded: it can never pass
    AWAITING_APPROVAL on its own.
    """
    state = load_state(date)
    cur = state.get("stage")
    nxt = STAGES[0] if cur is None else (
        STAGES[STAGES.index(cur) + 1] if STAGES.index(cur) + 1 < len(STAGES) else cur)
    state["stage"] = nxt
    state["status"] = ("held-awaiting-human" if nxt == "AWAITING_APPROVAL"
                       else "ready-for-claude")
    state["history"].append({"ts": dt.datetime.now().isoformat(), "stage": nxt})
    save_state(state)
    print(json.dumps({"date": date, "next_stage": nxt,
                      "status": state["status"]}, indent=2))
    if nxt == "AWAITING_APPROVAL":
        print("\nHELD BY DEFAULT. Nothing publishes without a human-created "
              f"drafts/{date}/APPROVED.token and `send_post.py --live`.")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=None)
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--resolve-scorecard", action="store_true")
    args = ap.parse_args()

    if args.resolve_scorecard:
        print("Invoke the `scorecard` skill to resolve + regrade predictions.")
        return

    date = today() if (args.date in (None, "today")) else args.date
    if args.status:
        print(json.dumps(load_state(date), indent=2))
        return
    advance(date)


if __name__ == "__main__":
    main()
