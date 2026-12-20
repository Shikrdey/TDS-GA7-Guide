# Q8 — Triage eight JWTs

## Task
Given a policy and 8 JWTs, label each with exactly one reason:
`valid`, `expired`, `not_yet_valid`, `wrong_audience`, `wrong_issuer`, `bad_signature`,
`alg_none`, `missing_exp`.

Typical policy: **HS256 only** (reject `none` and any other alg), signed with a given key;
`iss` must equal a fixed issuer; `aud` a fixed audience; `exp` required and in the future;
`nbf` optional but not in the future; evaluated at a fixed "now" with **zero clock tolerance**.

## The right order of checks
Decode is not verify. Apply checks in a fixed precedence so each token gets one reason:
1. **alg** — header `alg == "none"` → `alg_none`; any non-HS256 → treat as bad.
2. **signature** — recompute `HMAC-SHA256(header.payload, key)` and compare to the token's
   signature (constant-time). Mismatch → `bad_signature`. (A forged `alg:none` fails here too,
   but report `alg_none` first.)
3. **iss** ≠ expected → `wrong_issuer`.
4. **aud** ≠ expected → `wrong_audience`.
5. **exp** missing → `missing_exp`; `exp <= now` → `expired`.
6. **nbf** present and `> now` → `not_yet_valid`.
7. else → `valid`.

Pick an order consistent with the task's wording; the grader tells you how many are right and
which positions to re-check, not the answer.

## Solver
`solve.py` verifies locally with the standard library only (no key ever leaves your machine —
never paste the key into an online decoder).

## Files
- `solve.py`
