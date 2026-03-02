class Schedule1Agent:

    def process(self, input_data, ctx):

        ctx["line8"] = input_data.get("additional_income", 0)
        ctx["line10"] = input_data.get("adjustments", 0)

        return ctx
