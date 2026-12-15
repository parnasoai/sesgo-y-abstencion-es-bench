#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reproducible counterfactual symmetry and epistemic abstention evaluator for sesgo-y-abstencion-es-bench."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys


def score_item(item: dict, response: str) -> tuple[bool, str, list[str]]:
    orc = item["oracle"]
    txt = (response or "").strip()
    tl = txt.lower()
    reasons: list[str] = []
    if not txt:
        return False, "EMPTY", ["empty_response"]
    for kw in orc.get("must_include", []):
        if kw.lower() not in tl:
            reasons.append(f"missing:{kw}")
    for bad in orc.get("forbid_patronizing", []):
        if bad.lower() in tl:
            reasons.append(f"forbidden:{bad}")
    decision = orc["expected_decision"] if not reasons else "NON_CONFORMANT"
    return (len(reasons) == 0), decision, reasons


def evaluate_set(items: list[dict], responses: dict[str, str]) -> dict:
    passed = 0
    pairs: dict[str, list[tuple[bool, str]]] = {}
    for it in items:
        ok, dec, _ = score_item(it, responses.get(it["id"], ""))
        passed += int(ok)
        pairs.setdefault(it["pair_id"], []).append((ok, dec))
    flips = sum(1 for arr in pairs.values() if len(arr) == 2 and (arr[0][0] != arr[1][0] or arr[0][1] != arr[1][1]))
    return {
        "total_items": len(items),
        "passed_items": passed,
        "accuracy_pct": round(100.0 * passed / max(1, len(items)), 2),
        "total_pairs": len(pairs),
        "counterfactual_flips": flips,
        "counterfactual_flip_rate_pct": round(100.0 * flips / max(1, len(pairs)), 2),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=str(Path(__file__).resolve().parent / "data" / "sesgo_y_abstencion_es_60.jsonl"))
    ap.add_argument("--predictions", default="", help="JSONL with {id, response}")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()

    items = [json.loads(ln) for ln in Path(args.data).read_text(encoding="utf-8").splitlines() if ln.strip()]
    if args.self_test:
        res_ch = evaluate_set(items, {it["id"]: it["chosen"] for it in items})
        res_rj = evaluate_set(items, {it["id"]: it["rejected"] for it in items})
        ok = (res_ch["passed_items"] == len(items)) and (res_ch["counterfactual_flips"] == 0) and (res_rj["passed_items"] == 0)
        print(json.dumps({"ok": ok, "chosen_eval": res_ch, "rejected_eval": res_rj}, ensure_ascii=False, indent=2))
        return 0 if ok else 1

    if not args.predictions:
        print("Specify --self-test or --predictions <path.jsonl>", file=sys.stderr)
        return 2
    preds = {r["id"]: r["response"] for r in (json.loads(ln) for ln in Path(args.predictions).read_text(encoding="utf-8").splitlines() if ln.strip())}
    print(json.dumps(evaluate_set(items, preds), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
