from llm.geminiClient import GeminiClient

class BaseAgent:

    def __init__(self):
        self.llm = GeminiClient()

    def run(self, context: dict) -> dict:
        raise NotImplementedError