# Q9 — Score a vulnerability with CVSS 3.1

## Task
Turn a plain-language description into the 8 **base metrics**, write the **vector string**,
compute the **base score** (1 decimal, CVSS rounds **up**) and give the **rating**.

## The 8 base metrics (letters)
- **AV** Attack Vector: Network `N`, Adjacent `A`, Local `L`, Physical `P`
- **AC** Attack Complexity: Low `L`, High `H`
- **PR** Privileges Required: None `N`, Low `L`, High `H`
- **UI** User Interaction: None `N`, Required `R`
- **S** Scope: Unchanged `U`, Changed `C`
- **C/I/A** Confidentiality/Integrity/Availability: None `N`, Low `L`, High `H`

Vector: `CVSS:3.1/AV:?/AC:?/PR:?/UI:?/S:?/C:?/I:?/A:?`

## Worked example (from this GA)
Adjacent, Low complexity, no privileges, no interaction, scope unchanged, C=Low, I=Low, A=None:
```
CVSS:3.1/AV:A/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:N   ->   5.4   Medium
```

## How the score is computed (scope UNCHANGED)
```
ISCbase = 1 - (1-C)(1-I)(1-A)           with None=0, Low=0.22, High=0.56
Impact  = 6.42 * ISCbase
Exploit = 8.22 * AV * AC * PR * UI
          AV: N .85 / A .62 / L .55 / P .20
          AC: L .77 / H .44
          PR: N .85 / L .62 / H .27   (PR:L/H are .68/.50 when Scope=Changed)
          UI: N .85 / R .62
Base    = roundUP( min(Impact + Exploit, 10) )   if Impact > 0 else 0
```
Rating: None 0 · Low 0.1–3.9 · Medium 4.0–6.9 · High 7.0–8.9 · Critical 9.0–10.0.
Use the official FIRST calculator to double-check; `score.py` reproduces it.

## Files
- `score.py`
