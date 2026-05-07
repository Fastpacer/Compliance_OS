from groq import Groq

from app.core.config import settings


class RiskAgent:

    def __init__(self):

        self.client = Groq(
            api_key=settings.GROQ_API_KEY
        )

    def assess_risk(
        self,
        query: str,
        compliance_analysis: str
    ):

        prompt = f"""
You are a legal compliance risk assessment AI.

Assess the compliance risk severity
based on the analysis below.

Question:
{query}

Compliance Analysis:
{compliance_analysis}

Return:
1. Risk Level
2. Explanation
3. Recommended Action
"""

        response = self.client.chat.completions.create(
            model=settings.GROQ_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        return response.choices[0].message.content