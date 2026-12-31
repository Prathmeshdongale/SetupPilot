
import json
import requests

from app.config import OLLAMA_URL, LLM_MODEL

def extract_parameters(requirement, retrieved_docs):

    knowledge = "\n".join(
        [
            doc["content"]
            for doc in retrieved_docs
        ]
    )

    prompt = f"""
You are an engineering configuration assistant.

Your task is to extract road configuration
parameters from the user's requirements.

ENGINEERING KNOWLEDGE:
{knowledge}

USER REQUIREMENT:
{requirement}

REQUIRED JSON STRUCTURE:

{{
    "project_name": null,
    "road_type": null,
    "number_of_lanes": null,
    "carriageway_width": null,
    "shoulder_left": null,
    "shoulder_right": null
}}

RULES:

1. Return only valid JSON.
2. Do not invent missing values.
3. Missing values must remain null.
4. Number of lanes must be an integer.
5. Widths must be numbers in metres.
6. road_type must be Flexible or Rigid.
7. Do not calculate engineering dimensions.
8. Use only information explicitly provided by the user.
9. Do not treat retrieved documents as permission
   to fill missing project-specific dimensions.
"""

    response = requests.post(
        f"{OLLAMA_URL}/api/generate",
        json={
            "model": LLM_MODEL,
            "prompt": prompt,
            "stream": False,
            "format": "json",
            "options": {
                "temperature": 0
            }
        },
        timeout=180
    )

    response.raise_for_status()

    result = response.json()

    generated_text = result["response"]

    return json.loads(generated_text)