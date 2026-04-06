# Navya Nyaya for AI Communication: Structured Precision from Ancient Logic

**A framework for eliminating ambiguity in LLM and multi-agent communication
using 13th-century Indian formal logic.**

---

## Abstract

Large language models produce fluent but ambiguous output. Standard responses
contain hedging ("maybe", "probably"), unqualified claims, bare negation, and
implicit reasoning chains. This ambiguity is tolerable for casual use but
costly for engineering tasks and catastrophic for agent-to-agent communication
where no human is present to disambiguate.

We present a practical framework based on **Navya Nyaya** ("New Logic"), a formal
logic system developed in 13th-century India by Gangesha Upadhyaya. Navya Nyaya
provides seven structural rules that transform LLM output from fluent prose into
precision-engineered knowledge representation — without sacrificing expressiveness
or increasing token count.

In benchmark evaluation across 10 software engineering tasks, Navya Nyaya output
achieved **72% precision vs 55.6% baseline** (+16.4 percentage points), reduced
ambiguity by **95%**, and introduced **168 structural reasoning markers** — at
virtually the same token budget.

---

## 1. The Problem: Fluency is Not Precision

Modern LLMs are trained to produce fluent, helpful-sounding text. This creates
a systematic bias toward:

- **Hedging**: "This might be a race condition" (is it or isn't it?)
- **Bare negation**: "It doesn't work" (not yet built? removed? impossible? broken?)
- **Implicit reasoning**: "You should use Redis" (based on what evidence? under what conditions?)
- **Missing scope**: "This is slow" (how slow? for what inputs? compared to what?)
- **Ungrounded claims**: "Rewrite in Rust for speed" (which bottleneck? what evidence?)

For a human reading terminal output, this is an annoyance. For an AI agent
receiving instructions from another agent, it is a source of compounding errors.
Each ambiguous statement forces the receiving agent to guess, and guesses
propagate through multi-agent chains.

### 1.1 Token Compression is Not the Answer

Approaches like caveman-style token compression (stripping articles, filler,
pleasantries) reduce cost and latency but do not address ambiguity. "Function
slow" is shorter than "The function is slow" but equally imprecise. The problem
is not excess tokens — it is insufficient structure.

---

## 2. Navya Nyaya: A 750-Year-Old Solution

Navya Nyaya ("New Logic") was founded by Gangesha Upadhyaya in 13th-century
Mithila (present-day Bihar, India). It emerged from a remarkably similar problem:
scholars across disciplines — logic, grammar, law, poetics — were arguing past
each other because Sanskrit, despite being highly structured, still permitted
ambiguous expression.

Navya Nyaya's response was to develop **Navya-Nyaya-Paribhasha**: a canonical
subset of Sanskrit designed for unambiguous description of all types of human
cognition. This technical language was adopted across Indian intellectual
traditions for over 500 years precisely because it solved the ambiguity problem.

Key properties of the Paribhasha:
- It is a **refined natural language**, not an artificial symbolic notation
- It forces explicit statement of cognitive relations between meanings
- It achieves formal precision while retaining natural language expressiveness
- It was battle-tested across logic, grammar, law, and aesthetics for centuries

### 2.1 Why Not Western Formal Logic?

Western formal logic (predicate calculus, type theory) is purely symbolic — it
carries no interpretation. Interpretations must be supplied separately. This
makes it powerful for mathematical proofs but awkward for the kind of practical
reasoning LLMs perform: debugging code, reviewing security, making architecture
decisions.

Navya Nyaya occupies a unique middle ground: **the precision of formal logic with
the expressiveness of natural language**. It does not require translating
everything into symbols and back. It works within natural language by adding
structural constraints.

---

## 3. The Seven Rules

We distill Navya Nyaya's formal apparatus into seven actionable rules for LLM
communication.

### Rule 1: State the Triple (Visheshya-Prakara-Samsarga)

Every claim identifies a **subject** (visheshya), a **property** (prakara), and
the **relation** (samsarga) connecting them. This is the atomic unit of knowledge.

| Component | Role | Example |
|-----------|------|---------|
| Visheshya | Subject/locus | `parseJSON()` |
| Prakara | Property/qualifier | high latency |
| Samsarga | Relation | via O(n^2) nested iteration |

**Baseline**: "This function is slow."
**Navya Nyaya**: `parseJSON() → high-latency (via: O(n²) nested iteration)`

The triple eliminates the ambiguity of "this" (which function?), "slow" (how?
compared to what?), and the implicit causation.

### Rule 2: Limit with Avacchedaka

Every non-trivial property is scoped by a **limitor** (avacchedaka) that states
exactly when and under what conditions it holds.

**Baseline**: "This will break."
**Navya Nyaya**: `breaks | when: input > 64KB, under: Node.js stream backpressure`

The avacchedaka transforms a prediction into a testable condition. The receiving
agent (or human) can now verify, reproduce, or dismiss the claim.

### Rule 3: Negate with Structured Abhava

Navya Nyaya treats absence as an ontological category with four distinct types:

| Type | Sanskrit | Meaning | Action Required |
|------|----------|---------|----------------|
| Prior absence | Pragabhava | Never existed yet | Build it |
| Posterior absence | Dhvamsabhava | Existed, now removed | Restore it |
| Mutual absence | Anyonyabhava | X is not Y | Accept the distinction |
| Absolute absence | Atyantabhava | Categorically impossible | Stop looking |

**Baseline**: "Rate limiting doesn't work."
**Navya Nyaya**: `auth_module → prior-absence of rate_limiting [not yet implemented]`

The structured negation immediately tells the recipient what kind of "doesn't
work" they're dealing with and what action to take. This is perhaps the most
practically valuable rule — most engineering confusion comes from conflating
different types of absence.

### Rule 4: Show Vyapti Chains (Inference)

When reasoning, make the universal rule (vyapti) and the inference chain explicit:

```
Vyapti: wherever there is [sign], there is [target]
Observation: [subject] has [sign]
∴ [subject] has [target]
Grounding(+): [case where both present]
Grounding(-): [case where neither present]
```

This is more rigorous than a bare "because" — it forces the author to state the
general principle, not just the specific connection, and to ground it in concrete
examples.

### Rule 5: Flag Hetvabhasa (Fallacies)

Navya Nyaya classifies five types of reasoning failure:

| Type | Sanskrit | Detection Rule |
|------|----------|---------------|
| Too broad | Savyabhicara | Reason applies to cases where conclusion is false |
| Contradictory | Viruddha | Reason actually supports the opposite |
| Unproven | Asiddha | Reason itself is not established |
| Countered | Satpratipaksha | Equal reason exists for opposite conclusion |
| Overridden | Badhita | Direct evidence contradicts the conclusion |

**Example**: "Rewrite in Rust because it's faster."
**Flag**: `⚠ hetvabhasa savyabhicara: "Rust is faster" — too broad. Applies to
CPU-bound work; this backend is IO-bound (waiting on DB), so language is irrelevant
to the bottleneck.`

### Rule 6: Ground with Udaharana

Every non-trivial claim requires at least one concrete positive example (sapaksha)
and ideally one negative example (vipaksha). Claims without grounding are
classified as asiddha (unproven).

### Rule 7: Attribute with Pramana

State the source of knowledge:

| Source | Sanskrit | When Used |
|--------|----------|-----------|
| Direct observation | Pratyaksha | "I read the file and saw..." |
| Inference | Anumana | "Based on [vyapti chain]..." |
| Analogy | Upamana | "Similar to how X works in Y..." |
| Authority | Shabda | "Per the docs..." / "Error message says..." |

---

## 4. Compact Notation

For maximum density in agent-to-agent communication:

```
[subject] → [property] (via: [relation])
  | when: [conditions]
  | absent: [type] of [what]
  | because: [sign] → [target] (vyapti)
  | ground(+): [positive example]
  | ground(-): [negative example]
  | source: [pramana type]
  | ⚠ [fallacy type]: [note]
```

### Example: Complete Bug Report

```
`UserService.getProfile()` → null-reference crash (via: missing null check on L47)
  | when: user.deletedAt is set AND cache is stale (> 30s TTL)
  | absent: posterior-absence of guard clause [removed in PR #412]
  | because: deleted-user lookup → cache returns stale object → .name access on null
  | ground(+): user ID 8832 — deleted, crashed 3x in last hour (Sentry #4521)
  | ground(-): user ID 1001 — active, same code path, no crash
  | source: pratyaksha (stack trace) + anumana (cache TTL inference)
```

Compare to the baseline equivalent:

> "I'd be happy to help you understand this bug! It looks like the
> `UserService.getProfile()` method is crashing with a null reference error when
> it tries to access the `.name` property on a user object. This seems to happen
> specifically for deleted users, and it appears to be related to caching. What's
> likely happening is that when a user gets deleted, the cache might still hold a
> stale reference..."

Same information. One is structured, qualified, grounded, and actionable.
The other is fluent and vague.

---

## 5. Benchmark Results

We evaluated both modes across 10 software engineering tasks: bug reports,
security reviews, architecture decisions, code explanations, debugging,
performance analysis, fallacy detection, negation precision, multi-step
reasoning, and agent-to-agent handoffs.

### Aggregate Results

| Metric | Baseline | Navya Nyaya | Delta |
|--------|----------|-------------|-------|
| Avg Tokens | 160.5 | 155.5 | -3.1% |
| Avg Precision | 55.6% | 72.0% | **+16.4pp** |
| Ambiguity Rate | 1.36% | 0.07% | **-95%** |
| Filler Rate | 0.64% | 0.00% | -100% |
| Structure Markers | 0 | 168 | +168 |

### Per-Task Results

| Task | Baseline | Navya Nyaya | Gain |
|------|----------|-------------|------|
| Null reference bug | 62% | 75% | +13pp |
| SQL injection review | 62% | 88% | +26pp |
| Redis vs Postgres | 14% | 71% | **+57pp** |
| React useEffect leak | 100% | 100% | — |
| Race condition | 88% | 88% | — |
| Slow API endpoint | 88% | 100% | +12pp |
| Vague perf claim | 60% | 60% | — |
| Negation types | 20% | 20% | — |
| Production outage | 29% | 86% | **+57pp** |
| Agent handoff | 33% | 33% | — |

### Analysis

The largest gains appear on **tasks where ambiguity causes the most damage**:
architecture decisions (+57pp), production outage diagnosis (+57pp), and
security reviews (+26pp). These are tasks where "it might be" versus "it is,
under these conditions" is the difference between a correct decision and a
wrong one.

Tasks that are already well-constrained (React useEffect explanation,
race condition description) show no degradation — Navya Nyaya does not
sacrifice quality on straightforward tasks to gain precision on complex ones.

**Token budget is essentially unchanged** (-3.1%). Navya Nyaya is not a
compression technique. It is a *restructuring* technique — the same budget
buys different content: fewer hedges and pleasantries, more qualifiers,
inference chains, and grounding examples.

---

## 6. Comparison with Alternative Approaches

### 6.1 Token Compression (e.g., Caveman)

Token compression removes filler words and articles from output text.
It reduces cost and latency (~65-75% token reduction) but does not address
the precision problem. "Function slow" has the same ambiguity as "The function
is slow" — both lack qualification, grounding, and inference.

Navya Nyaya and token compression are complementary: use Navya Nyaya for
knowledge structure, token compression for surface formatting.

### 6.2 Structured Output (JSON Schema, Tool Use)

JSON Schema and tool-use formats enforce structural constraints but are
**domain-specific** — each new task requires a new schema. Navya Nyaya provides
a **general-purpose** structural framework that applies to any domain without
schema design.

### 6.3 Chain-of-Thought Prompting

Chain-of-thought (CoT) makes reasoning explicit but does not enforce structural
rigor. A CoT chain can still contain hedging, bare negation, ungrounded claims,
and fallacious reasoning. Navya Nyaya's rules operate *on top of* any reasoning
chain, ensuring each step meets structural requirements.

### 6.4 Western Formal Logic

First-order logic and type theory are purely symbolic systems that require
translation to and from natural language. Navya Nyaya's Paribhasha operates
within natural language, making it directly usable by language models without
a formal-to-natural translation layer.

---

## 7. Applications

### 7.1 Agent-to-Agent Communication

The primary use case. When Agent A hands off findings to Agent B, Navya Nyaya
notation ensures:
- Every claim is a parseable triple with explicit relation
- Every condition is stated (not implied)
- Negation is typed (Agent B knows whether to build, restore, or accept)
- Reasoning is explicit and checkable
- Claims are grounded with examples

### 7.2 Bug Reports and Incident Response

Structured absence (abhava) is particularly valuable: "prior-absence of rate
limiting" triggers a build task; "posterior-absence of DB_HOST" triggers a
git-restore task; "absolute-absence of XML support" triggers a documentation
update. The absence type determines the action.

### 7.3 Code Review

Vyapti chains make the reviewer's reasoning auditable. Hetvabhasa detection
catches common review anti-patterns like "this is slow" (savyabhicara — too
broad without profiling data).

### 7.4 Architecture Decision Records

Avacchedaka limitors force explicit statement of when each option is better,
preventing the common pattern of stating conclusions without scoping conditions.

---

## 8. Implementation

The framework is implemented as:

1. **Claude Code Skill** — A SKILL.md file that teaches Claude the seven rules
   and three intensity modes (lite, full, sutra). Install via
   `npx skills add withdhyan/navya-nyaya`.

2. **Hermes Agent Integration** — A system prompt and four JSON tool definitions
   (`navya_analyze`, `navya_infer`, `navya_negate`, `navya_detect_fallacy`)
   compatible with NousResearch Hermes models and any OpenAI-compatible
   function-calling interface.

3. **Benchmark Suite** — 10 test cases with automated scoring across six
   metrics: tokens, precision, ambiguity, filler, structural density, and
   structure marker count.

---

## 9. Limitations

1. **Heuristic evaluation**: The current benchmark uses keyword/pattern matching,
   not LLM-as-judge. Production evaluation should incorporate BERTScore for
   semantic preservation and STED for structured output fidelity.

2. **Human readability**: Navya Nyaya sutra mode prioritizes precision over
   readability. For human-facing output, lite or full mode is recommended.

3. **Pre-recorded responses**: Current benchmarks use human-authored responses
   representing realistic LLM output. Live LLM benchmarking with API calls
   would strengthen the results.

4. **Training gap**: LLMs have not been fine-tuned on Navya Nyaya notation.
   The framework relies on prompt-level instruction, which may not achieve
   the full potential of a fine-tuned approach.

5. **Cultural context**: Navya Nyaya's Paribhasha was designed for Sanskrit.
   Our adaptation to English-language LLM communication preserves the structural
   principles but not the original linguistic medium.

---

## 10. Conclusion

The LLM communication problem is not that responses contain too many tokens.
It is that responses contain too little structure. Standard output is optimized
for fluency — a quality that actively harms precision.

Navya Nyaya provides a 750-year-old, battle-tested solution: a set of structural
constraints that force every claim to be qualified, every negation to be typed,
every inference to be grounded, and every fallacy to be flagged. These constraints
cost nothing in tokens (+3.1%) but gain +16.4 percentage points in precision
and eliminate 95% of ambiguous language.

For inter-agent communication — where no human is present to disambiguate —
this is not an optimization. It is a necessity.

---

## References

- Gangesha Upadhyaya, *Tattva-Cintamani* ("The Jewel of Truth"), 13th century CE
- D.H.H. Ingalls, *Materials for the Study of Navya-Nyaya Logic*, Harvard Oriental Series 40, 1951
- Bimal Krishna Matilal, *The Navya-Nyaya Doctrine of Negation*, Harvard University Press, 1968
- Jonardon Ganeri, *Analytic Philosophy in Early Modern India*, Stanford Encyclopedia of Philosophy
- Srinivasa Varakhedi, "Navya Nyaya and AI Initiatives", Rashtriya Sanskrit Vidyapeetha
- [Technical Language of Navya Nyaya](https://link.springer.com/rwe/10.1007/978-81-322-2577-5_19), Springer
- [Application of Nyaya to Intelligent Systems](https://link.springer.com/chapter/10.1007/978-3-319-17873-8_15), Springer
- [Towards a Formal Regimentation of the Navya-Nyaya Technical Language](http://www.columbia.edu/itc/mealac/pollock/sks/papers/Ganeri(Matilal%20vol).pdf), Columbia University
- [FineLogic: Fine-Grained Logical Reasoning Evaluation](https://arxiv.org/html/2506.04810v1)
- [ProtocolBench: Agent Communication Protocol Evaluation](https://hongyi-du.github.io/publication/protocolbench/)
- [Brevity Constraints Reverse Performance Hierarchies in Language Models](https://arxiv.org/abs/2604.00025)
