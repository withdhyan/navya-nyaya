# navya-nyaya

Structured precision in AI communication using 13th-century Indian formal logic.

**+16.4pp precision, -95% ambiguity, same token budget.**

Navya-Nyāya ("New Logic") is a school of Indian logic founded by Gangeśa Upādhyāya
in the 13th century. It introduced highly technical, precise language for epistemology
and reasoning, establishing a "universal language" for scientific discourse.

This project packages Navya Nyaya's formal system as a **Claude Code skill** and
**Hermes agent integration** — not token compression, but **semantic compression**.
Every claim becomes a qualified triple, every inference a grounded chain, every
negation structured, every fallacy flagged.

## Benchmark Results

```
Metric                          Baseline     Navya Nyaya       Delta
-----------------------------------------------------------------
Avg Precision                    55.6%          72.0%        +16.4pp
Ambiguity Rate                   1.36%          0.07%          -95%
Filler Rate                      0.64%          0.00%         -100%
Structure Markers                    0            168          +168
Avg Tokens                       160.5          155.5         -3.1%
```

See [benchmarks/](./benchmarks/) for full results and methodology.

## Install

### Claude Code
```bash
npx skills add withdhyan/navya-nyaya
```

### Hermes / OpenAI-compatible agents
Copy `hermes/system_prompt.md` as your system prompt and `hermes/tools.json`
as your tool definitions. See [hermes/](./hermes/) for details.

### Manual
Copy `skills/navya-nyaya/SKILL.md` to `.claude/skills/navya-nyaya/SKILL.md`
in your project.

## Usage

```
/navya-nyaya          # activate (default: full mode)
/navya-nyaya lite     # triples + limitors only, natural English
/navya-nyaya full     # all seven rules, structured but readable
/navya-nyaya sutra    # maximum density, compact notation, agent-to-agent
```

Or say "think precisely" or "use formal logic" — the skill auto-activates.

## The Seven Rules

| # | Rule | Concept | What It Does |
|---|------|---------|--------------|
| 1 | **State the Triple** | Visheshya-Prakara-Samsarga | Every claim = subject + property + relation |
| 2 | **Limit Scope** | Avacchedaka | Always specify under what conditions |
| 3 | **Negate with Structure** | Abhava | Four types of absence, never bare "no" |
| 4 | **Show Inference Chains** | Vyapti | Explicit reasoning: sign → target, with grounding |
| 5 | **Flag Fallacies** | Hetvabhasa | Detect and classify flawed reasoning |
| 6 | **Ground with Examples** | Udaharana | Concrete positive + negative examples |
| 7 | **Attribute Sources** | Pramana | Observed, inferred, analogized, or documented |

## Example

**Standard LLM output:**
> "getProfile crashes sometimes for some users, probably a null thing."

**Navya Nyaya output:**
```
`UserService.getProfile()` → null-reference crash (via: missing null check on L47)
  | when: user.deletedAt is set AND cache is stale (> 30s TTL)
  | absent: posterior-absence of guard clause [removed in PR #412]
  | because: deleted-user lookup → cache returns stale object → .name access on null
  | ground(+): user ID 8832 — deleted, crashed 3x in last hour
  | ground(-): user ID 1001 — active, same code path, no crash
  | source: pratyaksha (stack trace) + anumana (cache TTL inference)
```

Same information. One is precise, grounded, and actionable. The other is fluent
and vague.

## Documentation

- [WHITEPAPER.md](./WHITEPAPER.md) — Full technical paper with motivation,
  framework, benchmark analysis, and comparison with alternative approaches
- [RESEARCH.md](./RESEARCH.md) — Deep background research on Navya Nyaya's
  pedagogy, formal system, and relevance to AI
- [benchmarks/](./benchmarks/) — Test cases, responses, and automated scoring
- [hermes/](./hermes/) — Hermes agent system prompt and tool definitions

## License

GPL-3.0
