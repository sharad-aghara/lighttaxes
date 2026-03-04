class Form1040Agent:

    def __init__(self, std_deduction_engine):
        self.std_engine = std_deduction_engine

    def process(self, input_data, ctx):

        ctx["line1z"] = input_data.get("wages", 0)
        ctx["line2b"] = input_data.get("taxable_interest", 0)
        ctx["line3b"] = input_data.get("ordinary_dividends", 0)

        filing_status = input_data.get("filing_status", "single")
        ctx["filing_status"] = filing_status

        ctx["line12"] = self.std_engine.get_deduction(filing_status)

        ctx["line13"] = input_data.get("qbi_deduction", 0)

        return ctx
