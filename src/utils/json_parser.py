import json
import re

def extract_json(text: str) -> dict:
    """Extract JSON from a standard or markdown-wrapped string."""
    text = text.strip()
    # Try to find a JSON block if wrapped in markdown
    match = re.search(r"```(?:json)?\s*(\{.*\})\s*```", text, re.DOTALL)
    if match:
        text = match.group(1)
    
    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        print(f"Failed to parse JSON: {e}\\nText was:\\n{text}")
        raise
