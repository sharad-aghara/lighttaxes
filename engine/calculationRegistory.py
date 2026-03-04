class CalculationRegistry:

    def __init__(self, tax_table_engine):
        self.tax_table_engine = tax_table_engine

    def calculate(self, line, ctx):

        if line == "line9":
            return sum(
                [
                    ctx.get("line1z", 0),
                    ctx.get("line2b", 0),
                    ctx.get("line3b", 0),
                    ctx.get("line4b", 0),
                    ctx.get("line5b", 0),
                    ctx.get("line6b", 0),
                    ctx.get("line7", 0),
                    ctx.get("line8", 0),
                ]
            )

        if line == "line11":
            return ctx["line9"] - ctx.get("line10", 0)

        if line == "line14":
            return ctx.get("line12", 0) + ctx.get("line13", 0)

        if line == "line15":
            return max(ctx["line11"] - ctx["line14"], 0)

        if line == "line16":
            # return self.tax_table_engine.lookup(ctx["line15"])
            return self.tax_table_engine.lookup(
                ctx["line15"], ctx.get("filing_status", "single")
            )

        raise Exception(f"No calculation rule for {line}")
