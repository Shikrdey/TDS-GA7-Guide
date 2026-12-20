# Q10 — Triage a credential in git history

## Task
From a `git log -p` excerpt (newest first), give three things:
1. **Full hash** of the commit that **first added** the credential.
2. Its **type**: `api_token`, `database_password` or `signing_key`.
3. The immediate **containment action**: `revoke`, `delete` or `rewrite`.

## How to reason
- **First added** = the *oldest* commit that introduces the secret line, not where it was later
  removed or re-documented. Read bottom-up; the earliest `+SERVICE_TOKEN = "..."` is the answer,
  even if a later commit deletes it or replaces it with `YOUR_VALUE_HERE`.
- **Type** = read the variable name / value shape. `SERVICE_TOKEN`, `API_KEY`, `tok_...` →
  `api_token`. A DB URL / `PASSWORD` → `database_password`. A private/HMAC/JWT signing material
  → `signing_key`.
- **Containment** = if the repo was **public** and the credential was **live**, the first and
  only thing that actually helps is to **`revoke`** (invalidate / rotate) it. Deleting the line
  or rewriting history does **not** help once it has been exposed — assume it's compromised.
  `delete`/`rewrite` are clean-up, not containment.

> Key idea: once a secret hits a public repo, treat it as burned. Rotate first; scrub later.
