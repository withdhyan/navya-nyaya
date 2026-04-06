# navya-nyaya

Improving inter-agent communication with ancient Indian knowledge.

Navya-Nyāya ("New Logic" / "New Method") is a school of Indian logic and philosophy founded in the 13th century by Gangeśa Upādhyāya, originating in Bengal. It refined classical Nyāya by introducing highly technical, precise language for epistemology and reasoning, focusing on analyzing knowable objects (padārtha) and establishing a "universal language" for scientific discourse.

This project packages Navya Nyaya's formal logic system as a **Claude Code skill** — not token compression, but **semantic compression**. Every claim becomes a qualified triple, every inference a grounded chain, every negation structured, every fallacy flagged.

## Install

```bash
npx skills add withdhyan/navya-nyaya
```

Or manually copy `skills/navya-nyaya/SKILL.md` to `.claude/skills/navya-nyaya/SKILL.md` in your project.

## Usage

```
/navya-nyaya          # activate (default: full mode)
/navya-nyaya lite     # triples + limitors only, natural English
/navya-nyaya full     # all seven rules, structured but readable
/navya-nyaya sutra    # maximum density, compact notation, agent-to-agent
```

Or just say "think precisely" or "use formal logic" — the skill auto-activates.

## The Seven Rules

| # | Rule | Navya Nyaya Concept | What It Does |
|---|------|-------------------|--------------|
| 1 | **State the Triple** | Visheshya-Prakara-Samsarga | Every claim = subject + property + relation |
| 2 | **Limit with Avacchedaka** | Avacchedaka (limitor) | Always specify under what conditions |
| 3 | **Negate with Structure** | Abhava (absence) | Four types of negation, never bare "no" |
| 4 | **Show Inference Chains** | Vyapti (pervasion) | Explicit reasoning with sign → target |
| 5 | **Flag Fallacies** | Hetvabhasa | Detect and call out flawed reasoning |
| 6 | **Ground with Examples** | Udaharana | Concrete positive + negative examples |
| 7 | **Attribute Sources** | Pramana | State how you know (observed, inferred, analogized, documented) |

## Example: Bug Report in Navya Nyaya Notation

```
`UserService.getProfile()` → null-reference crash (via: missing null check on L47)
  | when: user.deletedAt is set AND cache is stale (> 30s TTL)
  | absent: posterior-absence of guard clause [removed in PR #412]
  | because: deleted-user lookup → cache returns stale object → .name access on null
  | ground(+): user ID 8832 — deleted, crashed 3x in last hour (Sentry #4521)
  | ground(-): user ID 1001 — active, same code path, no crash
  | source: pratyaksha (stack trace) + anumana (cache TTL inference)
```

Compare this to: *"getProfile crashes sometimes for some users, probably a null thing."*

Same information. One is precise, grounded, actionable. The other wastes everyone's time.

## Why Not Just Use Caveman?

[Caveman](https://github.com/JuliusBrussee/caveman) is great for reducing token cost in human-readable output (~65% reduction). But it's surface compression — same ambiguity in fewer words.

Navya Nyaya operates at the **knowledge representation layer**:

| | Caveman | Navya Nyaya |
|---|---------|-------------|
| Layer | Output text | Knowledge structure |
| Method | Strip filler tokens | Restructure meaning encoding |
| Precision | Lossy | Additive (removes ambiguity) |
| Inference | None | Built-in (vyapti chains) |
| Fallacy detection | None | Built-in (hetvabhasa) |
| Best for | Human terminal output | Agent-to-agent communication |

Use both: Navya Nyaya between agents, caveman for human-facing output.

## Background

See [RESEARCH.md](./RESEARCH.md) for the deep research comparing these approaches, covering the full pedagogy and formal system of Navya Nyaya.

## License

GPL-3.0
