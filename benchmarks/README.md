# Benchmarks

Compares standard LLM output (baseline) against Navya Nyaya structured output
across 10 test cases spanning bug reports, security reviews, architecture decisions,
code explanations, debugging, performance analysis, fallacy detection, negation
precision, multi-step reasoning, and agent-to-agent handoffs.

## Results

```
Metric                               Baseline     Navya Nyaya           Delta
----------------------------------------------------------------------
Tests                                      10              10              +0
Avg Tokens                              160.5           155.5            -5.0
Avg Precision                           55.6%           72.0%          +16.4%
Avg Ambiguity Count                       2.2             0.1            -2.1
Avg Filler Count                          1.0             0.0            -1.0
Avg Ambiguity Rate                      1.36%           0.07%          -1.29%
Avg Filler Rate                         0.64%           0.00%          -0.64%
Avg Structural Density                 0.0000          0.1098         +0.1098
Total Structure Markers                     0             168            +168

Token change vs baseline: +3.1%
Precision gain vs baseline: +16.4 percentage points
Ambiguity reduction: +2.1 vague phrases per response
Filler reduction: +1.0 filler phrases per response
Structure markers added: 168 (baseline: 0)
```

### Per-Test Breakdown

```
Test Case                             BL Prec  NN Prec   BL Tok   NN Tok
----------------------------------------------------------------------
Null reference in user service           62%      75%      161      161
SQL injection in query function          62%      88%      137      110
Redis vs Postgres for session storage    14%      71%      184      186
React useEffect cleanup                100%     100%      160      145
Race condition in concurrent writes      88%      88%      167      161
Slow API endpoint                        88%     100%      159      168
Vague performance claim                  60%      60%      159      125
Multiple types of 'not working'          20%      20%      142      141
Diagnosing a production outage           29%      86%      170      199
Structured handoff between agents        33%      33%      166      159
```

## What the Metrics Mean

| Metric | What It Measures |
|--------|-----------------|
| **Tokens** | Approximate word count |
| **Precision** | % of evaluation criteria met (higher = more complete/accurate) |
| **Ambiguity Count** | Vague phrases: "maybe", "probably", "sometimes" (lower = better) |
| **Filler Count** | Waste phrases: "I'd be happy to", "let me" (lower = better) |
| **Structural Density** | Formal reasoning markers per token (higher = more structured) |
| **Structure Markers** | Count of triples, limitors, negation types, inference chains, etc. |

## Key Takeaways

1. **Navya Nyaya achieves 72% precision vs 55.6% baseline** — a +16.4pp gain — at
   roughly the same token count. It doesn't save tokens; it makes each token carry
   more precise meaning.

2. **Near-zero ambiguity** — 0.07% ambiguity rate vs 1.36% baseline. Vague hedging
   phrases are replaced by explicit limitors (avacchedaka) that state exactly when
   and under what conditions a claim holds.

3. **168 structural reasoning markers** across 10 responses vs 0 for baseline.
   These are explicit triples, limitors, inference chains, fallacy flags, and
   grounding examples — formal apparatus completely absent from standard LLM output.

4. **Biggest gains on complex tasks** — architecture decisions (+57pp), production
   outage diagnosis (+57pp), and security reviews (+26pp) show the largest
   improvement. These are tasks where ambiguity causes the most damage.

## Running

```bash
python3 benchmarks/run_benchmark.py
```

## Methodology

- Responses are human-authored to represent realistic LLM output in each mode
- Evaluation uses heuristic keyword/pattern matching (not LLM-as-judge)
- Token count is approximate (whitespace-split words)
- 10 test cases across 7 categories with 5-8 evaluation criteria each
