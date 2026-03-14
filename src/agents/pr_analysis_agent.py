import json
from src.utils.json_parser import extract_json
from src.prompts.pr_analysis_prompt import PR_ANALYSIS_PROMPT

def run_pr_analysis_agent(client, requirements: dict, pr_data: dict) -> dict:
    print("\n--- Running PR Analysis Agent ---")
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=f"Requirements: {json.dumps(requirements, indent=2)}\nPR Data: {json.dumps(pr_data, indent=2)}",
        config={
            "system_instruction": PR_ANALYSIS_PROMPT,
            "temperature": 0.0,
        }
    )
    
    return extract_json(response.text)
