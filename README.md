# TDS 2026-09 GA7 — Study Guide

A clean, personal-info-free walkthrough of **Graded Assignment 7** of *Tools in Data Science*
(IIT Madras Online BSc). Week 7 is **"Security, from the Web up"** plus a few deployment
and debugging tasks.

This guide records **the approach, the reasoning and working code** for each of the 11
questions, so that anyone facing similar questions later has a reference and doesn't have to
start from scratch.

> **No secrets here.** Every per-student value (assigned word, code, CTF key, API tokens,
> email, roll number, deployed URLs) is replaced with a `<placeholder>`. Generate your own
> from your own GA page. Never commit real tokens, keys or flags.

## The 11 questions

| # | Folder | Topic | Type |
|---|--------|-------|------|
| 1 | [01-average-diamond-price](01-average-diamond-price) | Pandas filter + mean, unlock a DevTools lock | data + debugger |
| 2 | [02-cloudflare-worker-api](02-cloudflare-worker-api) | Serverless JSON API on Cloudflare Workers | deploy |
| 3 | [03-cloudflare-pages](03-cloudflare-pages) | Static page with a `<meta>` tag | deploy |
| 4 | [04-huggingface-spaces](04-huggingface-spaces) | Static Space + Gradio API Space | deploy |
| 5 | [05-telegram-bot](05-telegram-bot) | Create a bot via @BotFather | deploy |
| 6 | [06-juice-shop-flags](06-juice-shop-flags) | 3 OWASP Juice Shop CTF challenges | security |
| 7 | [07-fix-leaky-notes-api](07-fix-leaky-notes-api) | Fix IDOR / auth / SSRF in a Worker | security |
| 8 | [08-triage-jwts](08-triage-jwts) | Verify 8 JWTs against a policy | security |
| 9 | [09-cvss-score](09-cvss-score) | CVSS 3.1 vector, score, rating | security |
| 10 | [10-git-credential-triage](10-git-credential-triage) | Find a leaked secret in git history | security |
| 11 | [11-mcp-tool-fingerprint](11-mcp-tool-fingerprint) | SHA-256 fingerprint an MCP tool list | security |

## How the GA page grades
- **Check** validates one answer and tells you what's wrong (for security questions it lists
  every failing check at once, never the answer).
- **Save** re-checks everything; the most recent Save before the deadline is your official score.
- Deployed things (Workers, Spaces) must be **running** when you Save.

## General tips
- The whole GA is "all commands", so a coding agent can deploy/test/debug most of it.
- Keep per-student values out of any public code — the GA literally says *"Your code identifies you."*
- Read the **Rules of Engagement** before the security labs: only attack your own localhost targets.

## Contributors
- **Claude (Claude Code — Anthropic)** — researched, solved and verified every question, wrote all the code and these guides.
- Repository owner — ran the deployments, drove the browser steps, and reviewed the content.

## License
MIT — use it freely. Educational material; contains no credentials or personal data.
