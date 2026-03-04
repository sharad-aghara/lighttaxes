class TaxExecutor:

    DERIVED_LINES = ["line9", "line11", "line14", "line15", "line16"]

    DEPENDENCIES = {
        "line9": [],
        "line11": ["line9"],
        "line14": ["line12", "line13"],
        "line15": ["line11", "line14"],
        "line16": ["line15"],
    }

    def __init__(self, registry):
        self.registry = registry

    def execute(self, execution_order, ctx):

        for line in execution_order:

            if line not in self.DERIVED_LINES:
                continue

            self._resolve(line, ctx)

        return ctx

    def _resolve(self, line, ctx):

        # Resolve dependencies first
        for dep in self.DEPENDENCIES.get(line, []):
            if dep in self.DERIVED_LINES and dep not in ctx:
                self._resolve(dep, ctx)

        if line not in ctx:
            ctx[line] = self.registry.calculate(line, ctx)
