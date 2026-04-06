# Navya Nyaya — Hermes Agent Integration

System prompt and tool definitions for NousResearch Hermes models (Hermes 2 Pro, Hermes 3).

## What This Is

Hermes models use a `<tools>` / `<tool_call>` convention for structured tool use.
This integration provides:

1. **`system_prompt.md`** — Drop-in system prompt that teaches a Hermes agent
   to reason using Navya Nyaya's seven rules
2. **`tools.json`** — Tool definitions in Hermes/OpenAI function-calling format
   for structured Navya Nyaya operations (analyze claims, detect fallacies, build
   inference chains)

## Usage

### As a System Prompt

Prepend `system_prompt.md` to your Hermes agent's system message. The agent will
then structure all reasoning using Navya Nyaya triples, limitors, and inference chains.

### As Tool Definitions

Include `tools.json` in your `<tools>` block. The Hermes model will emit
`<tool_call>` blocks when it needs to formally analyze a claim, detect a fallacy,
or build an inference chain. Your application handles the tool execution and returns
structured results.

### Combined (Recommended)

Use both: the system prompt for general reasoning style, and the tools for
explicit formal operations that produce structured output.

## Example

```python
import json

with open("hermes/system_prompt.md") as f:
    system_prompt = f.read()

with open("hermes/tools.json") as f:
    tools = json.load(f)

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": "Is this function safe? def query(uid): return db.execute(f'SELECT * FROM users WHERE id={uid}')"}
]

# Pass tools in Hermes format within <tools> tags
# Model will respond with structured Navya Nyaya analysis
```
