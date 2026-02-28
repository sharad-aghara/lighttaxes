from llm.genaiClient import GenaiClient

class BaseAgent:

    def __init__(self):
        self.llm = GenaiClient()

    def run(self, context: dict) -> dict:
        raise NotImplementedError