import json
from decouple import config
from groq import Groq

client = Groq(api_key=config("GROQ_API_KEY"))


def analyze_with_groq(extracted_text: str) -> dict:
    prompt = f"""
    You are a resume evaluator. Analyze the provided resume for a Backend Developer role.
    1. Give a job fit score out of 100.
    2. Provide exactly 3 improvement tips.
    3. Suggest up to 3 alternative roles if this resume is better suited for other positions.

    Respond ONLY in valid JSON format:
    {{
      "score": number,
      "feedback": ["tip1", "tip2", "tip3"],
      "suggested_roles": ["role1", "role2", "role3"]
    }}

    Resume:
    {extracted_text}
    """

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",  # ✅ Free + instant mode
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )

        ai_output = response.choices[0].message.content.strip()
        return json.loads(ai_output)

    except Exception as e:
        return {"error": f"AI processing failed: {str(e)}"}
