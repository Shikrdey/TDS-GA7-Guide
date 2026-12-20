// Replace CODE and the operation with your assigned values.
const CODE = "<CODE>";
const CORS = { "Access-Control-Allow-Origin": "*" };

const OP = (nums) => Math.min(...nums); // your assigned op: min / max / sum / ...

export default {
  async fetch(request) {
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: CORS });
    const nums = (new URL(request.url).searchParams.get("nums") ?? "")
      .split(",").filter((s) => s.trim()).map(Number);
    if (!nums.length || nums.some((n) => !Number.isFinite(n)))
      return Response.json({ code: CODE, error: "use /?nums=4,9,15,2" }, { headers: CORS });
    return Response.json({ code: CODE, min: Math.floor(OP(nums)) }, { headers: CORS });
    // ^ rename "min" to match your operation's key
  },
};
