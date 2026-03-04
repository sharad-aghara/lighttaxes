import os
import json
from llm.geminiLLM import GeminiLLM
from llm.planner import TaxPlanner
from engine.pdfNavigator import PDFNavigator
from engine.taxTableEngine import TaxTableEngine
from engine.calculationRegistory import CalculationRegistry
from engine.executor import TaxExecutor
from engine.standardDeductionEngine import StandardDeductionEngine
from agents.form1040Agent import Form1040Agent
from agents.schedule1Agent import Schedule1Agent
from agents.scheduleBAgent import ScheduleBAgent

def main():

    with open("data/input.json") as f:
        input_data = json.load(f)

    ctx = {}

    # Step 1: LLM Planning
    llm = GeminiLLM()
    planner = TaxPlanner(llm)
    plan = planner.create_execution_plan(input_data)

    # Step 2: IRS PDF Engines
    pdf_nav = PDFNavigator()
    std_engine = StandardDeductionEngine(pdf_nav)
    tax_table = TaxTableEngine()

    # Step 3: Agents (inject dependency properly)
    form_agent = Form1040Agent(std_engine)
    form_agent.process(input_data, ctx)
    ScheduleBAgent().process(input_data, ctx)

    if any(line.startswith("schedule1_") for line in plan):
        Schedule1Agent().process(input_data, ctx)

    # Step 4: Deterministic Execution
    registry = CalculationRegistry(tax_table)
    executor = TaxExecutor(registry)

    result = executor.execute(plan, ctx)

    os.makedirs("output", exist_ok=True)
    with open("output/result.json", "w") as f:
        json.dump(result, f, indent=4)

    print("Result saved to output/result.json")


if __name__ == "__main__":
    main()
