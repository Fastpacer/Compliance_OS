from groq import Groq

from app.core.config import settings


class ComplianceAgent:

    def __init__(self):

        self.client = Groq(
            api_key=settings.GROQ_API_KEY
        )

    def analyze(
        self,
        query: str,
        context: list[str]
    ):

        combined_context = "\n\n".join(context)

        prompt = f"""
You are an expert legal and compliance analysis AI.

Your task is to analyze compliance-related documents
using the retrieved context below.

Instructions:

1. Use the retrieved context as your primary evidence source.

2. You MAY synthesize information across multiple chunks.

3. If the answer is implied rather than explicitly stated,
perform reasonable analytical inference.

4. When appropriate:
   - critique the framework,
   - identify missing governance mechanisms,
   - evaluate compliance effectiveness,
   - discuss risks or limitations.

5. Do NOT hallucinate facts not grounded in the context.

6. If the context is partially relevant but incomplete,
clearly explain what can reasonably be inferred.

7. If the question requires evaluation or critique,
provide analytical commentary instead of refusing the answer.

Retrieved Context:
{combined_context}

User Question:
{query}

Provide:
- a detailed analytical answer,
- grounded in the retrieved evidence,
- with clear reasoning.
"""

        response = self.client.chat.completions.create(
            model=settings.GROQ_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a highly analytical legal and "
                        "compliance AI assistant specializing in "
                        "governance, regulatory interpretation, "
                        "risk analysis, and policy evaluation."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2
        )

        return response.choices[0].message.content