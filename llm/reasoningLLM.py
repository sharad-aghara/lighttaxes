class ReasoningEngine:

    def __init__(self, llm):
        self.llm = llm

    def determineRequiredSchedules(self, structuredInput: dict) -> list:
        prompt = f"""
            Given this tax input JSON:
            {structuredInput}

            Determine which IRS schedules are required.
            Only return a Python list like:
            ["Schedule1", "ScheduleB"]
        """

        res = self.llm.genetate(prompt)
        return eval(res)

    def determineLineDependencies(self, lineName: str) -> list:
        prompt = f"""
            For IRS Form 1040, determine which lines are required to compute {lineName}.
            Return Python list only.
        """

        res = self.llm.generate(prompt)
        return eval(res)
