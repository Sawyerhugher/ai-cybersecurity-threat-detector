import re
import random

def analyze_log(log):
    suspicious_patterns = ["unauthorized", "failed login", "malware", "root access"]
    matches = [p for p in suspicious_patterns if p in log.lower()]
    if matches:
        return {"status": "threat", "matches": matches}
    score = random.randint(0, 100)
    return {"status": "ok" if score < 70 else "potential threat", "score": score}
