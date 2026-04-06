# Benchmarks

Compares three communication modes across 10 test cases spanning bug reports,
security reviews, architecture decisions, code explanations, debugging, performance
analysis, fallacy detection, negation precision, multi-step reasoning, and
agent-to-agent handoffs.

## Results

```
Metric                               Baseline         Caveman     Navya Nyaya
--------------------------------------------------------------------------------
Tests                                      10              10              10
Avg Tokens                              160.5            39.1           155.5
Avg Precision                           55.6%           42.0%           72.0%
Avg Ambiguity Count                       2.2             0.0             0.1
Avg Filler Count                          1.0             0.0             0.0
Avg Ambiguity Rate                      1.36%           0.00%           0.07%
Avg Filler Rate                         0.64%           0.00%           0.00%
Avg Structural Density                 0.0000          0.0000          0.1098
Total Structure Markers                     0               0             168
--------------------------------------------------------------------------------
Caveman token reduction vs baseline:     75.6%
Navya Nyaya token reduction vs baseline:  3.1%
Navya Nyaya precision gain vs caveman:  +30.0 percentage points
```

## What the Metrics Mean

| Metric | What It Measures |
|--------|-----------------|
| **Tokens** | Approximate word count (lower = more compressed) |
| **Precision** | % of evaluation criteria met (higher = more complete/accurate) |
| **Ambiguity Count** | Vague phrases like "maybe", "probably", "sometimes" (lower = better) |
| **Filler Count** | Waste phrases like "I'd be happy to", "let me" (lower = better) |
| **Structural Density** | Formal reasoning markers per token (higher = more structured) |
| **Structure Markers** | Count of triples, limitors, negation types, inference chains, etc. |

## Key Takeaways

1. **Caveman excels at token compression** — 75.6% reduction. But precision drops from 55.6% to 42.0% because stripping words also strips important qualifiers and context.

2. **Navya Nyaya excels at precision** — 72.0%, highest of all three modes. Similar token count to baseline, but near-zero ambiguity and the highest structural density.

3. **The tradeoff is clear**:
   - Need fewer tokens? → Caveman
   - Need precise, structured, actionable communication? → Navya Nyaya
   - Need both? → Navya Nyaya Sutra mode (compact notation)

4. **168 structural markers** across 10 Navya Nyaya responses vs 0 for both baseline and caveman. These are explicit triples, limitors, inference chains, fallacy flags, and grounding examples — all absent from conventional LLM output.

## Running

```bash
python3 benchmarks/run_benchmark.py
```

## Test Cases

See `test_cases.json` for the 10 test scenarios and their evaluation criteria.
See `responses/` for the pre-recorded responses in each mode.

## Methodology

- Responses are human-authored to represent realistic LLM output in each mode
- Evaluation uses heuristic keyword/pattern matching (not LLM-as-judge)
- Token count is approximate (whitespace-split words)
- For production benchmarking, replace with actual LLM-generated responses using
  `--generate` flag (requires `ANTHROPIC_API_KEY`)
