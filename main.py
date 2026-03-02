import json
from engine.pdfNavigator import PDFNavigator
from engine.taxTableEngine import TaxTableEngine
from engine.calculationRegistory import CalculationRegistry
from engine.dependencyGraph import DependencyGraph
from agents.form1040Agent import Form1040Agent
from agents.schedule1Agent import Schedule1Agent


def main():

    with open("data/input.json") as f:
        input_data = json.load(f)

    ctx = {}

    Form1040Agent().process(input_data, ctx)
    Schedule1Agent().process(input_data, ctx)

    pdf_nav = PDFNavigator()
    tax_table = TaxTableEngine(pdf_nav)

    registry = CalculationRegistry(tax_table)
    graph = DependencyGraph(registry)

    result = graph.compute(ctx)

    print("FINAL OUTPUT:")
    print(json.dumps(result, indent=4))


if __name__ == "__main__":
    main()
