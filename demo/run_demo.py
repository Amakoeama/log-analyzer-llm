"""
Demo Runner for Log Analyzer
Author: Amakoe
"""

from app.log_analyzer import analyze_log_rule_based
from app.llm_analyzer import analyze_log_with_llm
from evaluation.scorer import score_rule_based, score_llm


def run_demo():
    logs = [
        "2026-04-01 ERROR Failed to connect to database",
        "2026-04-01 WARNING Memory usage exceeded threshold"
    ]

    for i, log in enumerate(logs):
        print("\n==============================")
        print("INPUT LOG:")
        print(log)

        # ------------------------------
        print("\n------------------------------")
        print("RULE-BASED ANALYZER:")
        rule_result = analyze_log_rule_based(log)

        print(f"Category: {rule_result['category']}")
        print(f"Tags: {', '.join(rule_result['tags'])}")
        print(f"Message: {rule_result['parsed'].get('message')}")

        # ------------------------------
        print("\n------------------------------")
        print("LLM ANALYZER:")
        print("Running LLM analysis... please wait")

        llm_result = analyze_log_with_llm(log)

        print(f"Error Type: {str(llm_result.get('error_type')).upper()}")
        print(f"Severity: {llm_result.get('severity')}")
        print(f"Summary: {llm_result.get('summary')}")
        print(f"Recommended Action: {llm_result.get('recommended_action')}")

        # ------------------------------
        print("\n------------------------------")
        print("EVALUATION:")

        rule_score = score_rule_based(rule_result)
        llm_score = score_llm(llm_result)

        print(f"Rule-Based Score: {rule_score}/10")
        print(f"LLM Score: {llm_score}/10")

        improvement = llm_score - rule_score
        print(f"Improvement: +{improvement}")

        if llm_score > rule_score:
            print("Conclusion: LLM provides deeper and more actionable insights.")
        else:
            print("Conclusion: No significant improvement observed.")

        print("\n==============================")

        #--- Only print between logs ---
        if i < len(logs) - 1:
            print("\n=== NEXT LOG ===\n")


if __name__ == "__main__":
    run_demo()