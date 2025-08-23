# interview.py
# Core interview logic + placeholders for AI integration.
# Replace 'call_llm' with your provider-specific implementation.

from typing import List, Dict
import os
import json

QUESTIONS_DB = 'questions_db.json'

def ingest_questions(lines: List[str]) -> int:
    """Save questions to a simple JSON DB (append)."""
    data = []
    if os.path.exists(QUESTIONS_DB):
        with open(QUESTIONS_DB, 'r', encoding='utf-8') as f:
            data = json.load(f)
    for l in lines:
        l = l.strip()
        if not l: 
            continue
        data.append({'id': len(data)+1, 'text': l})
    with open(QUESTIONS_DB, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)
    return len(lines)

def start_interview(role: str, level: str='junior') -> str:
    """Select a question heuristically from DB."""
    import random
    if not os.path.exists(QUESTIONS_DB):
        return "Tell me about yourself."
    with open(QUESTIONS_DB, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return random.choice(data)['text']

def call_llm(prompt: str) -> str:
    """Placeholder for LLM call (OpenAI or other)."""
    # Example: use openai.ChatCompletion.create(...) or httpx to your provider
    # For now return a canned response for offline demo.
    return "This is a mock LLM response. Replace call_llm with your API call."

def score_answer(question: str, answer: str) -> Dict:
    """Produce a mock scoring object; in production, call LLM + rubric.
    Returns: {score: 0-100, breakdown: {clarity, relevance, confidence}, suggestions: str}
    """
    # Simple heuristics for demo:
    clarity = min(100, max(10, int(len(answer.split()) * 2)))
    relevance = 80 if any(w.lower() in answer.lower() for w in question.split()[:3]) else 60
    confidence = 70 if answer.endswith('.') else 60
    suggestions = call_llm(f"Suggest improvements for: {answer}")
    return {
        'score': int((clarity + relevance + confidence)/3),
        'breakdown': {'clarity': clarity, 'relevance': relevance, 'confidence': confidence},
        'suggestions': suggestions
    }
