"""
LLM Log Analyzer
Author: Amakoe

Uses Ollama (Gemma) to convert logs into structured JSON output.
"""

from langchain_ollama import ChatOllama
import json
import re

#--- Initialize model ---
llm = ChatOllama(model="gemma:2b")


def extract_json(text: str):
    """
    Extract clean JSON from LLM response (handles LangChain + markdown)
    """
    try:
        # Remove markdown fences if any
        text = re.sub(r"```json|```", "", text)

        # Extract JSON block
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            return json.loads(match.group())

    except Exception:
        pass

    return {
        "error_type": "Unknown",
        "severity": "Unknown",
        "summary": text[:100],
        "recommended_action": "Manual review required"
    }


def analyze_log_with_llm(log: str) -> dict:
    """
    Analyze log using LLM and return structured JSON
    """

    prompt = f"""
You are a DevOps log analysis expert.

Analyze the following log and return ONLY VALID JSON.

STRICT RULES:
- Do NOT include explanations
- Do NOT include markdown
- Do NOT include backticks
- Return ONLY JSON

JSON format:
{{
  "error_type": "...",
  "severity": "Choose exactly ONE value: Low, Medium, or High. Do NOT return multiple values.",
  "summary": "...",
  "recommended_action": "..."
}}

Log:
{log}
"""

    response = llm.invoke(prompt)

    #--- Correct way to extract content ---
    text = response.content

    #--- Use our cleaner JSON extractor ---
    return extract_json(text)