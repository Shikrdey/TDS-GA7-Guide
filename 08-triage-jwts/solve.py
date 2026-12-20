"""Triage JWTs locally with only the standard library."""
import base64, hashlib, hmac, json

KEY = b"<hs256-key>"
NOW = 0  # the policy's fixed evaluation time (Unix seconds)
ISS = "https://login.example"
AUD = "api.example"

def b64(s): return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))

def triage(token):
    h, c, s = token.split(".")
    H, C = json.loads(b64(h)), json.loads(b64(c))
    if H.get("alg", "").lower() == "none":
        return "alg_none"
    if H.get("alg") != "HS256":
        return "bad_signature"
    sig = hmac.new(KEY, f"{h}.{c}".encode(), "sha256").digest()
    if not hmac.compare_digest(sig, b64(s)):
        return "bad_signature"
    if C.get("iss") != ISS:  return "wrong_issuer"
    if C.get("aud") != AUD:  return "wrong_audience"
    if "exp" not in C:       return "missing_exp"
    if C["exp"] <= NOW:      return "expired"
    if C.get("nbf", 0) > NOW: return "not_yet_valid"
    return "valid"

TOKENS = [
    # "eyJ...",  # paste your 8 tokens here
]
print(" ".join(triage(t) for t in TOKENS))
