class Form1040Agent:

    def process(self, input_data, ctx):

        ctx["line1z"] = input_data.get("wages", 0)
        ctx["line2b"] = input_data.get("taxable_interest", 0)
        ctx["line3b"] = input_data.get("ordinary_dividends", 0)

        ctx["line12"] = input_data.get("standard_deduction", 14600)
        ctx["line13"] = input_data.get("qbi_deduction", 0)

        return ctx
