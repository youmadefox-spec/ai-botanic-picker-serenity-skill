#!/usr/bin/env python3
"""Score an AI Botanic Picker candidate from a JSON scorecard."""

from __future__ import annotations

import json
import sys
from pathlib import Path


WEIGHTS = {
    "why_now": 20,
    "failure_cost_jump": 20,
    "mandatory_adoption": 15,
    "supplier_scarcity": 15,
    "financial_validation": 15,
    "recurring_revenue": 10,
    "mispricing_old_label": 5,
}


def classify(score: int) -> str:
    if score >= 85:
        return "Core Botanic Candidate"
    if score >= 75:
        return "High-priority research candidate"
    if score >= 65:
        return "Valid theme candidate, needs more evidence"
    if score >= 50:
        return "Weak or indirect exposure"
    return "Avoid / concept only"


def rerating_penalty(gain_percent: float) -> int:
    if gain_percent < 50:
        return 0
    if gain_percent < 150:
        return 8
    if gain_percent < 300:
        return 15
    if gain_percent < 800:
        return 28
    return 40


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: score_candidate.py <scorecard.json>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    data = json.loads(path.read_text(encoding="utf-8"))
    scores = data.get("scores", {})

    missing = [key for key in WEIGHTS if key not in scores]
    if missing:
        print(f"Missing score fields: {', '.join(missing)}", file=sys.stderr)
        return 1

    for key, max_score in WEIGHTS.items():
        value = scores[key]
        if not isinstance(value, int) or value < 0 or value > max_score:
            print(f"{key} must be an integer from 0 to {max_score}", file=sys.stderr)
            return 1

    industrial_score = sum(scores[key] for key in WEIGHTS)
    gain = float(data.get("twelve_month_gain_percent", 0))
    penalty = rerating_penalty(gain)
    entry_score = max(0, industrial_score - penalty)

    result = {
        "name": data.get("name", path.stem),
        "industrial_bottleneck_score": industrial_score,
        "industrial_classification": classify(industrial_score),
        "twelve_month_gain_percent": gain,
        "rerating_penalty": penalty,
        "current_entry_score": entry_score,
        "entry_classification": classify(entry_score),
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
