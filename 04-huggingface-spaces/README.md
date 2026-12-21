# Q4 — A static Space + a Gradio API Space on Hugging Face

## Task
Create **two public Spaces** whose names contain an assigned `<word>`:
1. **Static Space** — `index.html` with exactly one `<meta name="tds-code" content="<CODE>">`.
2. **Gradio Space** — an API endpoint named `calc` that takes text like `4,9,15,2` and returns
   JSON with your `<CODE>` and an assigned operation (e.g. `sum`), as a whole number.
Both must be running when you Check/Save (free Spaces sleep — open them first).

## The catch (Dec 2026): free Gradio needs PRO, or use ZeroGPU
Hugging Face now returns **402 Payment Required** for Gradio/Docker Spaces on free `cpu-basic`:
*"Static Spaces are free for everyone, but hosting Gradio and Docker Spaces on free cpu-basic
requires a PRO subscription."* Non-PRO accounts also can't downgrade a Space to cpu-basic.

**Exception — accounts older than 30 days:** this 402 only hits brand-new accounts. If your
Hugging Face account is **more than ~30 days old**, free Gradio on `cpu-basic` works as before —
no PRO needed and no ZeroGPU workaround. So the simplest fix is to deploy from an older account
(or wait until yours ages past 30 days). The ZeroGPU route below is only needed on a fresh account.

**Free workaround — ZeroGPU** (for brand-new accounts, free for everyone):
- Set the Space hardware to **ZeroGPU**.
- ZeroGPU refuses to start unless at least one function is decorated `@spaces.GPU`
  (error: *"No @spaces.GPU function detected during startup"*).
- But ZeroGPU gives anonymous callers a tiny quota (*"exceeded your ZeroGPU runs limit"*),
  which breaks a grader that calls the API several times.
- **Fix:** add a dummy `@spaces.GPU` function only to satisfy startup, and keep `calc` a plain
  (undecorated) function — plain functions run on the ZeroGPU box's CPU with no quota.
- Also `launch(ssr_mode=False)` to avoid the SSR Node-proxy crash (*"Stopping Node.js server..."*).

## Deploy (hf CLI or HfApi)
```bash
hf auth login
hf repos create <word>-site --type space --sdk static
hf upload <user>/<word>-site index.html --repo-type space
hf repos create <word>-app  --type space --sdk gradio
hf upload <user>/<word>-app app.py requirements.txt --repo-type space
```
The `hf` CLI ships with `huggingface_hub` but may not be on PATH — use the full path to
`Scripts/hf.exe`, or drive it from Python with `HfApi()`.

## Verify the Gradio API
```python
import json, urllib.request, re
BASE = "https://<user>-<word>-app.hf.space"
def calc(nums):
    r = urllib.request.urlopen(urllib.request.Request(
        BASE + "/gradio_api/call/calc",
        data=json.dumps({"data": [nums]}).encode(),
        headers={"Content-Type": "application/json"}))
    eid = json.load(r)["event_id"]
    s = urllib.request.urlopen(BASE + "/gradio_api/call/calc/" + eid).read().decode()
    out = json.loads(re.findall(r"data: (.*)", s)[-1])
    return out[0] if isinstance(out, list) else out   # gradio wraps single output in a list
print(calc("4,9,15,2"))
```
Call it 5+ times in a row to confirm no quota error.

## Files
- `static-space/index.html`
- `gradio-space/app.py` (ZeroGPU-safe), `gradio-space/requirements.txt`
