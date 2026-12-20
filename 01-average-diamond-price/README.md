# Q1 — Average diamond price (debugger puzzle)

## Task
From the [diamonds dataset](https://raw.githubusercontent.com/mwaskom/seaborn-data/master/diamonds.csv)
(~54,000 rows), compute the **mean `price`** for a given `cut` and `color`, rounded **down**
to a whole number. The exact `cut`/`color` pair is assigned per student.

The twist: **"Checking is locked each time the page loads. Unlock it with the browser's
debugger, then Check."** The page deliberately refuses to grade until you flip a lock
variable in its own JavaScript.

## Approach
1. **Compute the number** (trivial pandas / plain Python) — see `solve.py`.
2. **Unlock the Check** using DevTools, because the answer function throws
   `"checking is still locked"` while an internal closure variable (call it `c`) is `true`.
   That variable lives in a module closure — you cannot reach it from the page console or
   from an injected script. The *only* way is a breakpoint inside the function.

## Unlocking — conditional breakpoint trick
1. DevTools → **Sources** → `Ctrl/Cmd+P` → open the quiz JS bundle (e.g. `exam-...-ga7.js`).
2. Click **`{ }`** (pretty-print).
3. `Ctrl/Cmd+F` inside the file → search `still locked`.
4. On the `if (c)` line just above that `throw`, **right-click the line number →
   Add conditional breakpoint** → enter exactly:
   ```
   c = false
   ```
5. The condition `c = false` runs as a side effect every time the line is reached, sets the
   lock to false, and evaluates to `false` so execution never even pauses. The check now runs.
6. Enter your computed number, click **Check** → green. **Save without reloading** (reloading
   re-locks it).

## Why not just set `c=false` in the console?
The console evaluates in the page's global scope, not inside the module closure where `c`
lives. Only a breakpoint *inside* the function has `c` in scope. That is the whole lesson:
client-side "locks" are not security — a determined user owns the client.

## Files
- `solve.py` — computes the mean for any cut/color.
