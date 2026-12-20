// Local checks without deploying: node test.mjs
import { readFileSync } from "fs";
import assert from "assert";
const load = async (f) => (await import("data:text/javascript;base64," + readFileSync(f).toString("base64"))).default;
const n = await load("worker.js");

let calls = 0;
globalThis.fetch = async (u) => { calls++; assert.equal(u, "https://example.com/"); return new Response("", { status: 200 }); };
const A = "<tokenA>", B = "<tokenB>";
const go = async (p, a) => {
  const r = await n.fetch(new Request("https://x" + p, { headers: a ? { Authorization: a } : {} }));
  return [r.status, await r.text()];
};
// owner ok; other/missing identical 404; auth failures; bad id; preview guard
assert.equal((await go("/notes/101", "Bearer " + A))[0], 200);
assert.deepEqual(await go("/notes/101", "Bearer " + B), await go("/notes/999", "Bearer " + B));
for (const a of [undefined, "Bearer nope", "Basic " + A, A]) assert.equal((await go("/notes/101", a))[0], 401);
assert.equal((await go("/notes/abc", "Bearer " + A))[0], 404);
for (const u of ["", "?url=http://127.0.0.1/", "?url=https://evil/"]) assert.equal((await go("/preview" + u, "Bearer " + A))[0], 400);
assert.equal(calls, 0);
assert.deepEqual(await go("/preview?url=https%3A%2F%2Fexample.com%2F", "Bearer " + A), [200, '{"status":200}']);
assert.equal(calls, 1);
console.log("all local tests pass");
