from google import genai
from config.settings import GEMINI_MODEL
from llm.baseLLM import BaseLLM
from config.apiKey import GEMINI_API_KEY
import os

class GeminiLLM(BaseLLM):

    def __init__(self):
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    def generate(self, prompt: str) -> str:
        res = self.client.models.generate_content(
            model=GEMINI_MODEL
            , contents=prompt
        )

        return res.text