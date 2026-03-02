class DependencyGraph:

    def __init__(self, registry):
        self.registry = registry

    def compute(self, ctx):

        ctx["line9"] = self.registry.calculate_line9(ctx)
        ctx["line11"] = self.registry.calculate_line11(ctx)
        ctx["line14"] = self.registry.calculate_line14(ctx)
        ctx["line15"] = self.registry.calculate_line15(ctx)
        ctx["line16"] = self.registry.calculate_line16(ctx)

        return ctx
