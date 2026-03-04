import os
from google import genai
from config.settings import GEMINI_MODEL
from llm.baseLLM import BaseLLM
from config.apiKey import GEMINI_API_KEY

class GeminiLLM(BaseLLM):

    def __init__(self):
        # print("GEMINI_API_KEY: " + GEMINI_API_KEY)
        self.client = genai.Client(api_key=GEMINI_API_KEY)
        # print("GEMINI_API_KEY: " + GEMINI_API_KEY)

    def generate(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model=GEMINI_MODEL, contents=prompt
        )
        return response.text
