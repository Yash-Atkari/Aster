# src/tools.py
from livekit.agents import function_tool

@function_tool
def reverse_text(text: str) -> str:
    return text[::-1]
