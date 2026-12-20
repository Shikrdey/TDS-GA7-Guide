# Q5 — Create a Telegram bot

## Task
Create a bot via **@BotFather** whose username contains an assigned `<tag>` and ends in `bot`.
Submit `https://t.me/<username>`; its page must show a **Start Bot** button.

## Steps
1. In Telegram, open [@BotFather](https://t.me/BotFather), send `/newbot`.
2. Give any **display name**.
3. Choose a **username**: 5–32 chars, letters/digits/underscores, must **start with a letter**,
   **end in `bot`**, and **contain your `<tag>`** — e.g. `tds_<tag>_bot`.
   Usernames are public, so don't put your real name or roll number in it.
4. BotFather returns a **token** like `123456:ABC...`. **Keep it secret** — anyone with it
   controls your bot. This question does not need the token; never paste it anywhere public.
5. Submit `https://t.me/<username>`.

## Verify the public page
```bash
curl -s "https://t.me/<username>" | grep -oE '<meta property="og:title" content="[^"]*"|Start Bot'
```
You should see your username and a "Start Bot" affordance.

## Optional (not graded)
`/setdescription`, `/setabouttext`, `/setuserpic`, `/setcommands` in BotFather to give the bot
a profile. The Bot API is plain HTTPS (`https://api.telegram.org/bot<token>/getMe`), so any
agent can drive it.
