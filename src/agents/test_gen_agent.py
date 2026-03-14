import json
from src.utils.json_parser import extract_json
from src.prompts.test_gen_prompt import TEST_GENERATION_PROMPT

def run_test_gen_agent(client, requirements: dict, coverage: dict) -> dict:
    print("\n--- Running Test Generation Agent ---")
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=f"Requirements: {json.dumps(requirements, indent=2)}\nCoverage: {json.dumps(coverage, indent=2)}",
        config={
            "system_instruction": TEST_GENERATION_PROMPT,
            "temperature": 0.0,
        }
    )
    
    return extract_json(response.text)
