# Q3 — Publish a static page (Cloudflare Pages / Workers Static Assets)

## Task
Publish a page at a hostname containing an assigned `<word>`. The page at `/` must have
**exactly one** `<meta name="tds-code" content="<CODE>">` and no other `<CODE>` anywhere
(a tag inside a comment or `<script>` doesn't count). Serve `/` directly with HTTP 200.

## Approach — two easy routes
### A. Workers Static Assets (only needs `workers:write`)
```bash
# folder layout: ./public/index.html  + wrangler.jsonc
npx wrangler deploy
```
`wrangler.jsonc`:
```jsonc
{ "name": "<word>-site", "compatibility_date": "2026-12-01",
  "assets": { "directory": "./public" }, "workers_dev": true }
```
URL: `https://<word>-site.<your-subdomain>.workers.dev`

### B. Cloudflare Pages
```bash
npx wrangler pages deploy ./site --project-name <word>-site
```
URL: `https://<word>-site.pages.dev`

Route A is handy if your Cloudflare token lacks the Pages scope.

## Verify
```bash
curl -s -o /dev/null -w "%{http_code} redirects=%{num_redirects}\n" "https://<word>-site.<sub>.workers.dev/"
curl -s "https://.../" | grep -c 'meta name="tds-code"'   # exactly 1
```

## Files
- `public/index.html`, `wrangler.jsonc`
