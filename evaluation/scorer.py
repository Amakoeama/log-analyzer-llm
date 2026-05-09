"""
Evaluation Scorer
Author: Amakoe
"""

def score_rule_based(result: dict) -> float:
    score = 5.0  # baseline

    if result.get("category"):
        score += 1

    if result.get("tags"):
        score += 1

    return score


def score_llm(result: dict) -> float:
    score = 5.0

    if result.get("error_type"):
        score += 1

    if result.get("severity"):
        score += 1

    if result.get("summary"):
        score += 1

    if result.get("recommended_action"):
        score += 1

    return score
    