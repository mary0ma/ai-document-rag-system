import requests

class OllamaClient:

    def __init__(self, model="llama3"):
        self.model = model
        self.url = "http://localhost:11434/api/generate"

    def generate(self, context, question):

        prompt = f"""
Answer based only on the context.

Context:
{context}

Question:
{question}

Answer:
"""

        response = requests.post(
            self.url,
            json={
                "model": self.model,
                "prompt": prompt,
                "stream": False
            }
        )

        return response.json()["response"]