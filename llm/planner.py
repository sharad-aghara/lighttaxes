import json
import re

class TaxPlanner:

    SUPPORTED_LINES = [
        "line1z",
        "line2b",
        "line3b",
        "line8",
        "line9",
        "line10",
        "line11",
        "line12",
        "line13",
        "line14",
        "line15",
        "line16",
    ]

    def __init__(self, llm):
        self.llm = llm

    def _extract_json(self, text: str):
        """
        Safely extract JSON array from LLM response.
        """

        text = text.strip()

        # Remove markdown fences if present
        if text.startswith("```"):
            text = re.sub(r"```json", "", text)
            text = re.sub(r"```", "", text)
            text = text.strip()

        # Try parsing directly
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            pass

        # Extract JSON array or object
        match = re.search(r"(\[.*\]|\{.*\})", text, re.DOTALL)

        if not match:
            raise Exception("LLM did not return valid JSON.")

        return json.loads(match.group())

    def create_execution_plan(self, input_data: dict):

        prompt = f"""
            You are a tax execution planner.

            You may ONLY use the following line identifiers:

            {self.SUPPORTED_LINES}

            Given this input:
            {json.dumps(input_data, indent=2)}

            Return ONLY a JSON array of line identifiers
            from the allowed list above.

            Do not invent new identifiers.
            No markdown.
            No explanation.
            Only JSON.
        """

        response = self.llm.generate(prompt)

        print("\nRAW LLM RESPONSE:\n", response)

        execution_order = self._extract_json(response)

        # Validate output strictly
        if not isinstance(execution_order, list):
            raise Exception("Planner must return a JSON array.")

        for line in execution_order:
            if line not in self.SUPPORTED_LINES:
                raise Exception(f"Planner produced unsupported line: {line}")

        return execution_order
