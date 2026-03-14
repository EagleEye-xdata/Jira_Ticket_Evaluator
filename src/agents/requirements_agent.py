import json
from src.utils.json_parser import extract_json
from src.prompts.requirements_prompt import REQUIREMENTS_PARSER_PROMPT

def run_requirements_agent(client, jira_data: dict) -> dict:
    print("\n--- Running Requirements Parser Agent ---")
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=f"Ticket: {json.dumps(jira_data, indent=2)}",
        config={
            "system_instruction": REQUIREMENTS_PARSER_PROMPT,
            "temperature": 0.0,
        }
    )
    
    return extract_json(response.text)
