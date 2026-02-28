from agents.base import BaseAgent
import json

class ScheduleBAgent(BaseAgent):

    def run(self, context: dict) -> dict:
        interest_forms = context.get("1099_int", [])

        prompt = f"""
        You are a tax expert.
        Calculate total taxable interest income.

        1099-INT forms:
        {json.dumps(interest_forms)}

        Return JSON:
        {{
            "total_interest": number
        }}
        """

        response = self.llm.generate(prompt)
        
        return json.loads(response)