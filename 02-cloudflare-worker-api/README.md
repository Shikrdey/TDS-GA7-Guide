# Q2 — Deploy a JSON API on Cloudflare Workers

## Task
Deploy a Worker whose hostname contains an assigned `<word>`. `GET /?nums=4,9,15,2` must return
JSON with your assigned `<CODE>` and the result of an assigned **operation** (e.g. `min`, `sum`),
as a whole JSON number:
```json
{"code":"<CODE>","min":2}
```
Rules: send CORS `Access-Control-Allow-Origin: *`, answer `/` directly with HTTP 200 (no
redirects). Each check sends 10 fresh random lists, so you must actually compute the answer.

## Approach
A Worker is just `fetch(request) -> Response`. Parse `nums`, compute, return JSON with CORS.
`Math.floor(...)` to get a whole number; handle `OPTIONS` preflight; validate input.

## Deploy (Wrangler CLI)
```bash
npx wrangler login
npx wrangler deploy          # from a folder with worker.js + wrangler.jsonc
```
First deploy needs a **workers.dev subdomain** registered once in the Cloudflare dashboard
(Compute/Workers → pick a subdomain). After that your URL is
`https://<word>-api.<your-subdomain>.workers.dev`.

## Verify
```bash
curl "https://<word>-api.<your-subdomain>.workers.dev/?nums=4,9,15,2"
# {"code":"<CODE>","min":2}
curl -i ".../?nums=1,2,3" | grep -i access-control   # CORS present, HTTP 200
```

## Pitfalls
- Return a JSON **number**, not a string (`2`, not `"2"`).
- `/` must be 200 directly — no redirect to another path.
- `workers_dev: true` in config so the `*.workers.dev` URL is served.

## Files
- `worker.js`, `wrangler.jsonc`
