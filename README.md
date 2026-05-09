<<<<<<< HEAD
# NLP Log Analyzer (LLM & Rule-Based)

## Overview
This project demonstrates how large language models (LLMs) can enhance traditional log monitoring systems. It compares a rule-based log analyzer with an LLM-powered analyzer to highlight differences in insight generation and decision-making.

## Features
- Rule-based log parsing using regex and keyword matching
- LLM-based analysis using Ollama (Gemma model)
- Structured JSON output including severity, summary, and recommended actions
- Evaluation system comparing both approaches
- Multi-log demo covering different scenarios

## Key Insight
Rule-based systems provide fast and consistent classification, but are limited in depth. LLM-based analysis produces richer, context-aware insights and actionable recommendations. Outputs may vary slightly due to the probabilistic nature of LLMs.

## How to Run

```bash
python -m demo.run_demo


Example Output
INPUT LOG:
ERROR Failed to connect to database

RULE-BASED ANALYZER:
Category: Error
Tags: error

LLM ANALYZER:
Error Type: ERROR
Severity: High
Summary: Failed to connect to database
Recommended Action: Check database connection

EVALUATION:
Rule-Based Score: 7/10
LLM Score: 9/10
Tech Stack
Python
LangChain
Ollama (Gemma model)
FastAPI (from base project)
Future Improvements
Integration into CI/CD pipelines for automated monitoring
Real-time log streaming and alerting
Improved evaluation metrics for semantic correctness
Performance optimization using smaller or optimized models


Author:

Amakoe
