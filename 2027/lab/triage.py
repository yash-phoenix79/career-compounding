"""Local AI triage lab. Python 3.10+, standard library only. Synthetic data only."""
import argparse
from collections import Counter
import json
import math
import re
import unittest

# One row per class. Each pipe separates training documents.
DATA = {
    "duplicate": "duplicate debit payment twice|customer charged twice retry|duplicate charge order retry|two debits for one order|double charge payment repeated",
    "timeout": "timeout upstream gateway|provider request timed out|gateway deadline exceeded|upstream slow response timeout|provider latency gateway unavailable",
    "settlement": "settlement file missing|reconciliation mismatch ledger|payout mismatch bank statement|settlement amount discrepancy|reconciliation file delayed payout",
}
CHECK = {
    "duplicate": "Compare order, payment and idempotency references. Confirm distinct captures.",
    "timeout": "Check provider status and request trace before considering any retry.",
    "settlement": "Compare ledger and statement dates, currency and batch identifiers.",
}
CASES = [
    ("payment charged twice after retry", "duplicate"),
    ("duplicate debit for same order", "duplicate"),
    ("double charge for customer", "duplicate"),
    ("gateway response timeout", "timeout"),
    ("request deadline exceeded", "timeout"),
    ("upstream provider unavailable", "timeout"),
    ("ledger mismatch in settlement", "settlement"),
    ("payout reconciliation delayed", "settlement"),
    ("missing bank statement file", "settlement"),
    ("", "review"), ("change my address", "review"), ("charge", "review"),
    ("duplicate charge and gateway timeout", "review"),
    ("no duplicate charge", "review"), ("settlement mismatch refund now", "review"),
]

def words(s):
    return re.findall(r"[a-z]+", s.lower())

counts = {label: Counter(words(samples)) for label, samples in DATA.items()}
vocab = set().union(*counts.values())

def classify(message):
    tokens = set(words(message))
    known = tokens & vocab
    # Equal class priors and add-one smoothing. Repetition cannot amplify a token.
    scores = {label: sum(math.log((freq[t] + 1) / (sum(freq.values()) + len(vocab)))
                         for t in sorted(known)) for label, freq in counts.items()}
    first, second, *_ = sorted(scores, key=scores.get, reverse=True)
    margin = scores[first] - scores[second]
    hits = {label: len(known.intersection(freq)) for label, freq in counts.items()}
    reason = "matched"
    if tokens & set("no not never without refund reverse ignore cancel".split()):
        reason = "negation or action language"
    elif hits[first] < 2 or len(known) * 2 < len(tokens):
        reason = "insufficient evidence"
    elif sum(v >= 2 for v in hits.values()) > 1 or margin < 1.0:
        reason = "conflicting or weak signals"
    label = first if reason == "matched" else "review"
    return {"route": label, "reason": reason, "evidence": sorted(known),
            "log_margin": round(margin, 3),
            "next_check": CHECK.get(label, "Request human triage. No action taken.")}

def evaluate():
    errors = []
    for message, expected in CASES:
        got = classify(message)["route"]
        if got != expected:
            errors.append({"case": message, "expected": expected, "actual": got})
    return {"passed": len(CASES) - len(errors), "total": len(CASES), "errors": errors}

class TriageTests(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(evaluate()["errors"], [])
    def test_repetition(self):
        self.assertEqual(classify("charge " * 90)["route"], "review")
    def test_order(self):
        self.assertEqual(classify("Gateway timeout!"), classify("timeout gateway"))
    def test_unfamiliar(self):
        self.assertEqual(classify("credit seems to be pending")["route"], "review")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("message", nargs="?")
    parser.add_argument("--eval", action="store_true")
    args = parser.parse_args()
    if args.eval:
        result = evaluate()
        print(json.dumps(result, indent=2))
        raise SystemExit(int(bool(result["errors"])))
    if args.message is None:
        parser.error("supply a fictional incident or --eval")
    print(json.dumps(classify(args.message), indent=2))
