class ScheduleBAgent:

    def process(self, input_data, ctx):

        # Interest income
        taxable_interest = input_data.get("taxable_interest", 0)

        # Ordinary dividends
        ordinary_dividends = input_data.get("ordinary_dividends", 0)

        # Schedule B feeds into 1040 lines
        ctx["line2b"] = taxable_interest
        ctx["line3b"] = ordinary_dividends

        return ctx
