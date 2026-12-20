# Q11 — Audit an MCP tool fingerprint

## Task
You have approved SHA-256 fingerprints for each tool in an MCP server. After an update, a new
`tools/list` arrives. Find the tool whose metadata changed (its fingerprint no longer matches),
and report its name, the **new required parameter**, and its **current fingerprint**.

## Fingerprinting rule
For a single tool object: **recursively sort every object's keys** ascending (keep **array**
order), serialize as **compact JSON** (no spaces outside strings, no trailing newline), and take
**SHA-256** of the UTF-8 bytes → 64 hex chars. Compare each tool's fingerprint to the approved one.

In Python this is one line: `json.dumps(tool, sort_keys=True, separators=(",", ":"))`
(`sort_keys=True` sorts keys at every depth; `separators` makes it compact). Use
`ensure_ascii=False` so non-ASCII bytes match.

## Why this matters
A tool's description or input schema is part of what an agent trusts. A silent change (e.g. a new
required `home_address` field, or reworded instructions) can be a **tool-poisoning / rug-pull**
attack. Pinning fingerprints and diffing on every update catches it.

## Solver
`solve.py` computes each tool's fingerprint and flags the one that doesn't match, and prints the
diff in `required` so you can name the new parameter.

## Files
- `solve.py`
