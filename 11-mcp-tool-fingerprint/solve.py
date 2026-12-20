"""Flag the MCP tool whose fingerprint changed, and show its new required param."""
import hashlib, json

APPROVED = {
    # "tool_name": "approved_sha256_hex",
}

def fingerprint(tool):
    data = json.dumps(tool, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(data.encode()).hexdigest()

tools_list = {"tools": []}   # paste the current tools/list result here

for tool in tools_list["tools"]:
    name = tool["name"]
    fp = fingerprint(tool)
    if APPROVED.get(name) != fp:
        req = tool.get("inputSchema", {}).get("required", [])
        print("CHANGED:", name)
        print("  required now:", req)
        print("  fingerprint :", fp)
