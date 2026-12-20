# Q7 — Fix a leaky notes API (IDOR + auth + SSRF)

## Task
A Cloudflare Worker notes API "works with one user and leaks with two". Fix it so, from the
outside, it obeys this table, then deploy and submit the URL (hostname contains `<word>`):

| Request | Result |
|---|---|
| `GET /notes/<id>` with the **owner's** token | 200 `{"id","owner","text"}` |
| same, **other** token, or a **missing** id | **404 with an identical body** (don't reveal which ids exist) |
| no `Authorization`, unknown token, non-`Bearer` scheme | 401, no note content |
| id that isn't a number (`/notes/abc`) | 400 or 404, never a 500 |
| `GET /preview?url=...` without a valid Bearer token | 401 |
| `/preview` with the **approved** URL only | 200 `{"status": <fetched status>}` |
| `/preview` with any other / missing / malformed url | 400 or 403 **before any fetch** |

## The bugs in the starter (and the fixes)
1. **Broken auth** — it only checks that an `Authorization` header *exists*, then splits on space.
   → Require the `Bearer ` scheme and a **known** token; otherwise 401. Fail closed.
2. **IDOR / enumeration** — it returns any note by id with no ownership check, and 500s on a
   missing id (`note.owner` on `undefined`). → Check `note.owner === user`; return the **same
   404 body** for "not yours" and "doesn't exist".
3. **Non-numeric id** → a thrown error. → Match `^/notes/(\d+)$` only; else 404.
4. **SSRF** — `/preview` is reachable without auth and (in the general shape of this bug)
   fetches a caller-controlled URL. → Require auth; only ever fetch the single hard-coded
   approved URL; reject anything else **before** fetching.
5. **Redirects** — keep them disabled. On Cloudflare, `redirect: "error"` needs a compat flag,
   so use **`redirect: "manual"`** (it also doesn't follow redirects).

## Deploy & verify
```bash
npx wrangler deploy
```
Test every row of the table with curl, and confirm rejected `/preview` requests cause **no**
outbound fetch (e.g. assert your fetch counter stays 0 in a local test harness).

## Files
- `worker.js` (fixed), `wrangler.jsonc`, `test.mjs` (local checks)
