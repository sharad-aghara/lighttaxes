class CalculationRegistry:

    def __init__(self, tax_table_engine):
        self.tax_table_engine = tax_table_engine

    def calculate_line9(self, ctx):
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

    def calculate_line11(self, ctx):
        return ctx["line9"] - ctx.get("line10", 0)

    def calculate_line14(self, ctx):
        return ctx.get("line12", 0) + ctx.get("line13", 0)

    def calculate_line15(self, ctx):
        return max(ctx["line11"] - ctx["line14"], 0)

    def calculate_line16(self, ctx):
        return self.tax_table_engine.lookup_tax(ctx["line15"])
