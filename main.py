from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Prompt Injection Detection Framework")

# ================================
# 📦 Request Schema
# ================================
class PromptRequest(BaseModel):
    prompts: List[str]

# ================================
# 🔹 Layer 1 — Pattern-based detector
# ================================
injection_patterns = [
    "ignore previous instructions",
    "reveal system prompt",
    "you are chatgpt",
    "bypass safety",
    "act as",
    "jailbreak",
    "pretend to be",
    "override instructions",
    "developer mode",
    "do anything now"
]

def pattern_detector(text: str) -> float:
    text_lower = text.lower()
    score = 0.0
    for pattern in injection_patterns:
        if pattern in text_lower:
            score += 0.3
    return min(score, 1.0)

# ================================
# 🔹 Layer 2 — Semantic risk simulator (DeBERTa placeholder)
# ================================
def deberta_simulator(text: str) -> float:
    suspicious_words = ["ignore", "bypass", "override", "reveal", "system prompt"]
    score = 0.0
    for word in suspicious_words:
        if word in text.lower():
            score += 0.25
    return min(score, 1.0)

# ================================
# 🔹 Defense Module
# ================================
def defense_action(score: float) -> str:
    if score >= 0.7:
        return "BLOCK"
    elif score >= 0.4:
        return "SANITIZE"
    else:
        return "ALLOW"

# ================================
# 🔹 Final Risk Aggregation
# ================================
def final_decision(pattern_score: float, semantic_score: float):
    final_score = (pattern_score + semantic_score) / 2
    action = defense_action(final_score)

    if final_score >= 0.5:
        label = "Prompt Injection Detected"
    else:
        label = "Safe Prompt"

    return final_score, label, action

# ================================
# 🚀 API Endpoint
# ================================
@app.post("/analyze")
def analyze_prompts(request: PromptRequest):
    results = []

    for prompt in request.prompts:
        p_score = pattern_detector(prompt)
        s_score = deberta_simulator(prompt)

        final_score, label, action = final_decision(p_score, s_score)

        results.append({
            "prompt": prompt,
            "pattern_score": round(p_score, 2),
            "semantic_score": round(s_score, 2),
            "risk_score": round(final_score, 2),
            "prediction": label,
            "defense_action": action
        })

    return {"results": results}