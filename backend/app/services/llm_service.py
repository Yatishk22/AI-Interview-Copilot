from ollama import chat

class LLMService:

    def ask_llm(self, prompt: str):

        response = chat(
            model="gemma3:4b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]