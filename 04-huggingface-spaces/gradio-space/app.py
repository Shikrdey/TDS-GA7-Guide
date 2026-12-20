import math
from fractions import Fraction

import gradio as gr
import spaces  # provided on ZeroGPU Spaces


# Only here to satisfy ZeroGPU's "a @spaces.GPU function must exist" startup check.
# It is never called, so it never consumes GPU quota.
@spaces.GPU
def _unused_gpu():
    return "ok"


def calc(nums: str) -> dict:
    # Fraction handles both ints and decimals; floor at the end.
    values = [Fraction(x.strip()) for x in nums.split(",") if x.strip()]
    return {"code": "<CODE>", "sum": math.floor(sum(values))}  # rename "sum" to your op


demo = gr.Interface(fn=calc, inputs="text", outputs="json", api_name="calc")

if __name__ == "__main__":
    demo.launch(ssr_mode=False)
