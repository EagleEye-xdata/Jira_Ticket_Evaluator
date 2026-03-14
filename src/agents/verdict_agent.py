import json
from src.utils.json_parser import extract_json
from src.prompts.verdict_prompt import VERDICT_SYNTHESIZER_PROMPT

def run_verdict_agent(client, requirements: dict, coverage: dict, tests: dict) -> dict:
    print("\\n--- Running Verdict Synthesizer Agent ---")
    
    combined_content = f"""
    Requirements: {json.dumps(requirements, indent=2)}
    Coverage Map: {json.dumps(coverage, indent=2)}
    Test Results: {json.dumps(tests, indent=2)}
    """
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=combined_content,
        config={
            "system_instruction": VERDICT_SYNTHESIZER_PROMPT,
            "temperature": 0.0,
        }
    )
    
    return extract_json(response.text)
