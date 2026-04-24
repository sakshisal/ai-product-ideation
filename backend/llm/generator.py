import requests
import time
import os
from dotenv import load_dotenv

load_dotenv()
HF_TOKEN = os.getenv("HF_TOKEN")

API_URL = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.1"

headers = {
    "Authorization": f"Bearer {HF_TOKEN}"
}


# ✅ Robust API call with retry
def query_hf(payload, retries=3):
    for _ in range(retries):
        response = requests.post(API_URL, headers=headers, json=payload)

        # ✅ Success
        if response.status_code == 200:
            return response.json()

        # ⏳ Model loading (very common)
        if response.status_code == 503:
            print("Model loading... retrying")
            time.sleep(5)
            continue

        # ❌ Other errors
        print("HF ERROR:", response.text)
        time.sleep(2)

    return None


# 🚀 MAIN FUNCTION
def generate_product_description(context, idea):
    context_text = "\n".join(context)

    # 🔥 FINAL SMART PROMPT (VERY IMPORTANT)
    prompt = f"""
You are a startup innovation expert.

Generate a HIGHLY SPECIFIC, NON-GENERIC, and PRACTICAL product idea.

Idea:
{idea}

Market Insights (USE THESE STRONGLY):
{context_text}

STRICT RULES:
- The product MUST clearly reflect the idea
- You MUST incorporate the market insights into features
- DO NOT use generic phrases like:
  "AI-powered", "user-friendly", "innovative solution"
- Each feature must be concrete and realistic
- Make output DIFFERENT every time

FORMAT:

Product Name:
Target Audience:

Key Features:
- Specific feature using idea + insight
- Specific feature using idea + insight
- Specific feature using idea + insight

Unique Selling Points:
- Real advantage
- Real advantage
- Real advantage
"""

    response = query_hf({
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 250,
            "temperature": 1.0,  # 🔥 high creativity
            "return_full_text": False
        }
    })

    # ❌ If API fails → smart fallback
    if response is None or (isinstance(response, dict) and response.get("error")):
        return fallback_dynamic(idea, context)

    try:
        generated_text = response[0]["generated_text"].strip()

        # 🔥 Force idea anchoring
        return f"Based on idea: {idea}\n\n{generated_text}"

    except Exception as e:
        return fallback_dynamic(idea, context)


# 🔥 SMART FALLBACK (CONTEXT-AWARE)
def fallback_dynamic(idea, context):
    context_hint = context[0] if context else "market trends"

    return f"""
Product Name: {idea.title().replace(" ", "")}

Target Audience:
People interested in {idea}

Key Features:
- Built around {context_hint.lower()}
- Provides targeted solution for {idea}
- Uses real-world data for better performance

Unique Selling Points:
- Directly aligned with current market trends
- Solves a specific user problem
- Adaptable and scalable for future needs
""".strip()