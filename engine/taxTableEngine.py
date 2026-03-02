import re

class TaxTableEngine:

    def __init__(self, pdf_navigator):
        self.raw_text = pdf_navigator.extract_tax_table_section()
        self.table = self.parse_table()

    def parse_table(self):
        lines = self.raw_text.split("\n")
        table = []

        for line in lines:
            match = re.findall(r"\d[\d,]*", line)
            if len(match) >= 2:
                table.append(match)

        return table

    def lookup_tax(self, taxable_income):
        for row in self.table:
            low = int(row[0].replace(",", ""))
            high = int(row[1].replace(",", ""))

            if low <= taxable_income <= high:
                return int(row[-1].replace(",", ""))

        return 0
