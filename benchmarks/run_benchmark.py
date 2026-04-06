#!/usr/bin/env python3
"""
Navya Nyaya Benchmark Runner

Compares two communication modes:
  1. Baseline (standard LLM output)
  2. Navya Nyaya (structured formal logic)

Metrics:
  - Token count (output length)
  - Precision score (evaluation criteria met / total criteria)
  - Ambiguity count (vague words/phrases detected)
  - Filler count (wasted pleasantry phrases)
  - Structural density (formal reasoning markers per token)

Usage:
  python benchmarks/run_benchmark.py                    # Score pre-recorded responses
  python benchmarks/run_benchmark.py --results-only     # Print results from last run
"""

import json
import re
import sys
from pathlib import Path

BENCHMARKS_DIR = Path(__file__).parent
TEST_CASES_FILE = BENCHMARKS_DIR / "test_cases.json"
RESPONSES_DIR = BENCHMARKS_DIR / "responses"
RESULTS_FILE = BENCHMARKS_DIR / "results.json"

# Vague/ambiguous phrases that reduce precision
AMBIGUITY_MARKERS = [
    r"\bmaybe\b", r"\bperhaps\b", r"\bmight\b", r"\bcould be\b",
    r"\bpossibly\b", r"\bsomehow\b", r"\bsomething\b", r"\bsometimes\b",
    r"\bprobably\b", r"\bgenerally\b", r"\busually\b", r"\btypically\b",
    r"\bit depends\b", r"\bit seems\b", r"\bi think\b", r"\bi believe\b",
    r"\bin some cases\b", r"\bmore or less\b", r"\bkind of\b", r"\bsort of\b",
    r"\ba bit\b", r"\bsome issues\b", r"\bsome problems\b",
]

# Filler phrases that waste tokens
FILLER_MARKERS = [
    r"\bi'd be happy to\b", r"\blet me\b", r"\bgreat question\b",
    r"\bthat's a great\b", r"\bi understand\b", r"\bof course\b",
    r"\bsure thing\b", r"\babsolutely\b", r"\bdefinitely\b",
    r"\blet's dive\b", r"\blet's explore\b", r"\blet's take a look\b",
    r"\bin conclusion\b", r"\bto summarize\b", r"\bhope this helps\b",
]

# Structural markers showing formal reasoning
STRUCTURE_MARKERS = {
    "triple":       [r"→.*\(via:", r"visheshya|prakara|samsarga", r"\[subject\].*\[property\]"],
    "limitor":      [r"\| when:", r"avacchedaka", r"\bcondition[s]?:"],
    "negation":     [r"prior-absence|posterior-absence|mutual-absence|absolute-absence",
                     r"pragabhava|dhvamsabhava|anyonyabhava|atyantabhava",
                     r"\| absent:"],
    "inference":    [r"vyapti|vyāpti", r"\| because:", r"∴", r"therefore.*because"],
    "grounding":    [r"ground\(\+\)|ground\(-\)|sapaksha|vipaksha",
                     r"\| ground", r"positive example|negative example"],
    "fallacy":      [r"hetvabhasa|hetvābhāsa", r"savyabhicara|viruddha|asiddha|satpratipaksha|badhita",
                     r"⚠.*fallacy|⚠.*too.broad|⚠.*contradictory|⚠.*unproven"],
    "attribution":  [r"pratyaksha|anumana|upamana|shabda", r"\| source:", r"pramana|pramāṇa"],
}


def count_tokens_approx(text: str) -> int:
    """Approximate token count (words + punctuation clusters)."""
    return len(re.findall(r"\S+", text))


def count_ambiguities(text: str) -> int:
    """Count vague/ambiguous phrases."""
    text_lower = text.lower()
    return sum(len(re.findall(p, text_lower)) for p in AMBIGUITY_MARKERS)


def count_filler(text: str) -> int:
    """Count filler phrases."""
    text_lower = text.lower()
    return sum(len(re.findall(p, text_lower)) for p in FILLER_MARKERS)


def count_structure(text: str) -> dict:
    """Count structural reasoning markers by category."""
    text_lower = text.lower()
    result = {}
    for category, patterns in STRUCTURE_MARKERS.items():
        count = sum(len(re.findall(p, text_lower)) for p in patterns)
        result[category] = count
    return result


def score_criteria(text: str, criteria: dict) -> dict:
    """
    Score how well a response meets evaluation criteria.
    Returns per-criterion scores (0 or 1) based on keyword/pattern matching.
    This is a heuristic — production evaluation should use an LLM judge.
    """
    text_lower = text.lower()
    scores = {}

    for criterion_key, criterion_desc in criteria.items():
        desc_lower = criterion_desc.lower()
        score = 0

        if "must identify" in desc_lower or "must note" in desc_lower:
            key_terms = re.findall(r"must (?:identify|note) (.+?)(?:\s+as\b|\s*$)", desc_lower)
            if key_terms:
                for term in key_terms:
                    words = [w for w in re.findall(r"\w+", term) if len(w) > 3]
                    if words and sum(1 for w in words if w in text_lower) >= len(words) * 0.4:
                        score = 1
                        break

        elif "must specify" in desc_lower or "must state" in desc_lower:
            key_terms = re.findall(r"must (?:specify|state) (.+?)(?:\s*$)", desc_lower)
            if key_terms:
                for term in key_terms:
                    words = [w for w in re.findall(r"\w+", term) if len(w) > 3]
                    if words and sum(1 for w in words if w in text_lower) >= len(words) * 0.3:
                        score = 1
                        break

        elif "must explain" in desc_lower:
            key_terms = re.findall(r"must explain (.+?)(?:\s*$)", desc_lower)
            if key_terms:
                for term in key_terms:
                    words = [w for w in re.findall(r"\w+", term) if len(w) > 3]
                    if words and sum(1 for w in words if w in text_lower) >= len(words) * 0.3:
                        score = 1
                        break

        elif "should" in desc_lower:
            key_terms = re.findall(r"should (.+?)(?:\s*$)", desc_lower)
            if key_terms:
                for term in key_terms:
                    words = [w for w in re.findall(r"\w+", term) if len(w) > 3]
                    if words and sum(1 for w in words if w in text_lower) >= len(words) * 0.3:
                        score = 1
                        break

        elif "must show" in desc_lower or "must build" in desc_lower or "must chain" in desc_lower:
            score = 1 if any(m in text_lower for m in ["→", "because", "therefore", "chain", "leads to"]) else 0

        elif "must treat" in desc_lower or "must distinguish" in desc_lower:
            score = 1 if text_lower.count("\n") > 3 else 0

        elif "must use" in desc_lower:
            if "structured" in desc_lower:
                score = 1 if any(m in text_lower for m in ["→", "| when:", "| because:", "via:"]) else 0

        elif "should not" in desc_lower or "must not" in desc_lower:
            bad_terms = re.findall(r"(?:should not|must not) (.+?)(?:\s*$)", desc_lower)
            if bad_terms:
                words = [w for w in re.findall(r"\w+", bad_terms[0]) if len(w) > 3]
                score = 1 if not any(w in text_lower for w in words) else 0
            else:
                score = 1

        scores[criterion_key] = score

    return scores


def evaluate_response(response_text: str, test_case: dict) -> dict:
    """Evaluate a single response against its test case."""
    tokens = count_tokens_approx(response_text)
    ambiguities = count_ambiguities(response_text)
    filler = count_filler(response_text)
    structure = count_structure(response_text)
    criteria_scores = score_criteria(response_text, test_case["evaluation_criteria"])

    total_criteria = len(criteria_scores)
    met_criteria = sum(criteria_scores.values())
    precision_score = met_criteria / total_criteria if total_criteria > 0 else 0

    total_structure = sum(structure.values())
    density = total_structure / tokens if tokens > 0 else 0

    return {
        "tokens": tokens,
        "ambiguity_count": ambiguities,
        "filler_count": filler,
        "structure_counts": structure,
        "total_structure_markers": total_structure,
        "criteria_scores": criteria_scores,
        "precision_score": round(precision_score, 3),
        "structural_density": round(density, 4),
        "ambiguity_rate": round(ambiguities / tokens, 4) if tokens > 0 else 0,
        "filler_rate": round(filler / tokens, 4) if tokens > 0 else 0,
    }


def load_test_cases() -> list:
    with open(TEST_CASES_FILE) as f:
        return json.load(f)


def load_responses(mode: str) -> dict:
    """Load pre-recorded responses for a mode."""
    response_file = RESPONSES_DIR / f"{mode}.json"
    if response_file.exists():
        with open(response_file) as f:
            return json.load(f)
    return {}


def run_benchmark():
    """Score all pre-recorded responses and produce results."""
    test_cases = load_test_cases()
    modes = ["baseline", "navya_nyaya"]
    all_results = {}

    for mode in modes:
        responses = load_responses(mode)
        if not responses:
            print(f"  Warning: No responses found for {mode} (create benchmarks/responses/{mode}.json)")
            continue

        mode_results = []
        for tc in test_cases:
            if tc["id"] in responses:
                result = evaluate_response(responses[tc["id"]], tc)
                result["test_id"] = tc["id"]
                result["test_name"] = tc["name"]
                mode_results.append(result)

        if mode_results:
            all_results[mode] = {
                "individual": mode_results,
                "summary": summarize_results(mode_results),
            }

    with open(RESULTS_FILE, "w") as f:
        json.dump(all_results, f, indent=2)

    print_comparison(all_results)
    return all_results


def summarize_results(results: list) -> dict:
    """Compute aggregate metrics."""
    n = len(results)
    if n == 0:
        return {}

    return {
        "test_count": n,
        "avg_tokens": round(sum(r["tokens"] for r in results) / n, 1),
        "avg_precision": round(sum(r["precision_score"] for r in results) / n, 3),
        "avg_ambiguity_count": round(sum(r["ambiguity_count"] for r in results) / n, 1),
        "avg_filler_count": round(sum(r["filler_count"] for r in results) / n, 1),
        "avg_structural_density": round(sum(r["structural_density"] for r in results) / n, 4),
        "avg_ambiguity_rate": round(sum(r["ambiguity_rate"] for r in results) / n, 4),
        "avg_filler_rate": round(sum(r["filler_rate"] for r in results) / n, 4),
        "total_structure_markers": sum(r["total_structure_markers"] for r in results),
    }


def print_comparison(all_results: dict):
    """Print a formatted comparison table."""
    print("\n" + "=" * 70)
    print("NAVYA NYAYA BENCHMARK RESULTS")
    print("=" * 70)

    modes = ["baseline", "navya_nyaya"]

    summaries = {}
    for mode in modes:
        if mode in all_results:
            summaries[mode] = all_results[mode]["summary"]

    if not summaries:
        print("No results to display. Add response files to benchmarks/responses/")
        return

    metrics = [
        ("Tests", "test_count", "d"),
        ("Avg Tokens", "avg_tokens", ".1f"),
        ("Avg Precision", "avg_precision", ".1%"),
        ("Avg Ambiguity Count", "avg_ambiguity_count", ".1f"),
        ("Avg Filler Count", "avg_filler_count", ".1f"),
        ("Avg Ambiguity Rate", "avg_ambiguity_rate", ".2%"),
        ("Avg Filler Rate", "avg_filler_rate", ".2%"),
        ("Avg Structural Density", "avg_structural_density", ".4f"),
        ("Total Structure Markers", "total_structure_markers", "d"),
    ]

    print(f"\n{'Metric':<28} ", end="")
    for mode in modes:
        label = mode.replace("_", " ").title()
        print(f"{label:>16}", end="")
    print(f"{'Delta':>16}")
    print("-" * 70)

    for label, key, fmt in metrics:
        print(f"{label:<28} ", end="")
        vals = []
        for mode in modes:
            if mode in summaries and key in summaries[mode]:
                val = summaries[mode][key]
                print(f"{val:>16{fmt}}", end="")
                vals.append(val)
            else:
                print(f"{'—':>16}", end="")
                vals.append(None)

        # Print delta
        if len(vals) == 2 and vals[0] is not None and vals[1] is not None:
            delta = vals[1] - vals[0]
            if "%" in fmt:
                print(f"{delta:>+16{fmt}}", end="")
            elif fmt == "d":
                print(f"{delta:>+16d}", end="")
            else:
                print(f"{delta:>+16{fmt}}", end="")
        print()

    print("-" * 70)

    # Summary comparisons
    if "baseline" in summaries and "navya_nyaya" in summaries:
        bl = summaries["baseline"]
        nn = summaries["navya_nyaya"]

        if bl["avg_tokens"] > 0:
            token_delta = (1 - nn["avg_tokens"] / bl["avg_tokens"]) * 100
            print(f"\nToken change vs baseline: {token_delta:+.1f}%")

        prec_gain = (nn["avg_precision"] - bl["avg_precision"]) * 100
        print(f"Precision gain vs baseline: {prec_gain:+.1f} percentage points")

        amb_reduction = bl["avg_ambiguity_count"] - nn["avg_ambiguity_count"]
        print(f"Ambiguity reduction: {amb_reduction:+.1f} vague phrases per response")

        filler_reduction = bl["avg_filler_count"] - nn["avg_filler_count"]
        print(f"Filler reduction: {filler_reduction:+.1f} filler phrases per response")

        print(f"Structure markers added: {nn['total_structure_markers']} (baseline: {bl['total_structure_markers']})")

    # Per-test breakdown
    if "baseline" in all_results and "navya_nyaya" in all_results:
        print(f"\n{'Test Case':<36} {'BL Prec':>8} {'NN Prec':>8} {'BL Tok':>8} {'NN Tok':>8}")
        print("-" * 70)
        bl_tests = {r["test_id"]: r for r in all_results["baseline"]["individual"]}
        nn_tests = {r["test_id"]: r for r in all_results["navya_nyaya"]["individual"]}
        for test_id in bl_tests:
            if test_id in nn_tests:
                bl = bl_tests[test_id]
                nn = nn_tests[test_id]
                print(f"{bl['test_name']:<36} {bl['precision_score']:>7.0%} {nn['precision_score']:>8.0%} {bl['tokens']:>8} {nn['tokens']:>8}")

    print()


if __name__ == "__main__":
    if "--help" in sys.argv or "-h" in sys.argv:
        print(__doc__)
        sys.exit(0)

    if "--results-only" in sys.argv:
        if RESULTS_FILE.exists():
            with open(RESULTS_FILE) as f:
                all_results = json.load(f)
            print_comparison(all_results)
        else:
            print("No results file found. Run without --results-only first.")
        sys.exit(0)

    print("Running Navya Nyaya Benchmark...")
    run_benchmark()
