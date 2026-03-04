import json


class TaxTableEngine:

    def __init__(self):
        with open("data/2024_tax_table_single.json") as f:
            self.rows = json.load(f)

    def lookup(self, taxable_income, filing_status="single"):

        for row in self.rows:
            if row["low"] <= taxable_income < row["high"]:
                return row["tax"]

        return 0
