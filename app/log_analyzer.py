"""
Rule-Based Log Analyzer
Author: Amakoe

Baseline system using regex + keyword classification
"""

import re
from typing import Dict, Any, List

#--- Regex pattern for structured logs ---
LOG_RE = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2})\s+(?P<level>[A-Z]+)\s+(?P<message>.*)$",
    re.DOTALL,
)

#--- Keyword mapping for tagging ---
KEYWORDS = {
    "error": ["error", "fail", "exception", "traceback", "panic"],
    "memory": ["memory", "oom", "out of memory"],
    "network": ["timeout", "connection", "dns", "tcp", "udp", "refused"],
    "storage": ["disk", "io", "filesystem", "quota"],
    "auth": ["auth", "login", "token", "permission", "denied", "invalid"],
}


def parse_log(log: str) -> Dict[str, Any]:
    """Parse log using regex"""
    m = LOG_RE.match(log.strip())
    if not m:
        return {"raw": log, "parsed": False}

    data = m.groupdict()
    data["parsed"] = True
    return data


def categorize(parsed: Dict[str, Any]) -> str:
    """Categorize log level"""
    if parsed.get("parsed"):
        lvl = parsed.get("level", "").upper()
        if "ERROR" in lvl:
            return "Error"
        if "WARN" in lvl:
            return "Warning"
        return "Info"

    raw = (parsed.get("raw") or "").lower()
    if any(k in raw for k in KEYWORDS["error"]):
        return "Error"

    return "Info"


def extract_tags(log: str) -> List[str]:
    """Extract semantic tags"""
    lower = log.lower()
    tags = []

    for tag, words in KEYWORDS.items():
        if any(w in lower for w in words):
            tags.append(tag)

    return tags or ["unknown"]


def analyze_log_rule_based(log: str) -> dict:
    """Main rule-based analysis"""
    parsed = parse_log(log)
    category = categorize(parsed if parsed.get("parsed") else {"raw": log, **parsed})
    tags = extract_tags(log)

    return {
        "category": category,
        "tags": tags,
        "parsed": parsed,
    }