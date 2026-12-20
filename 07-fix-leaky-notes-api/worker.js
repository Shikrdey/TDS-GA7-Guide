// Fixed notes API. Values below are EXAMPLES from the exercise; yours differ.
const USERS = {
  "<tokenA>": "alice",
  "<tokenB>": "bob",
};
const NOTES = {
  "101": { "owner": "alice", "text": "NOTE example" },
  "102": { "owner": "bob",   "text": "NOTE example" },
};

const json = (body, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } });

const userFor = (request) => {
  const m = /^Bearer ([^\s]+)$/i.exec(request.headers.get("Authorization") ?? "");
  return m && Object.hasOwn(USERS, m[1]) ? USERS[m[1]] : null;
};

const PREVIEW_URL = "https://example.com/"; // the single approved URL

export default {
  async fetch(request) {
    const url = new URL(request.url);
    const user = userFor(request);
    if (!user) return json({ error: "unauthorised" }, 401);   // fail closed
    if (request.method !== "GET") return json({ error: "method not allowed" }, 405);

    const match = url.pathname.match(/^\/notes\/(\d+)$/);      // numeric ids only
    if (match) {
      const note = Object.hasOwn(NOTES, match[1]) ? NOTES[match[1]] : null;
      // identical answer for "not yours" and "does not exist"
      if (!note || note.owner !== user) return json({ error: "not found" }, 404);
      return json({ id: Number(match[1]), owner: note.owner, text: note.text });
    }

    if (url.pathname === "/preview") {
      const targets = url.searchParams.getAll("url");
      if (targets.length !== 1 || targets[0] !== PREVIEW_URL)
        return json({ error: "url not allowed" }, 400);       // reject BEFORE fetching
      try {
        const res = await fetch(PREVIEW_URL, { redirect: "manual" }); // never the caller's string
        return json({ status: res.status });
      } catch {
        return json({ error: "preview failed" }, 502);
      }
    }
    return json({ error: "not found" }, 404);
  },
};
