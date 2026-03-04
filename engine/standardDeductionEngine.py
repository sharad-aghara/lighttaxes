import re

class StandardDeductionEngine:

    def __init__(self, pdf_navigator):
        self.raw_text = pdf_navigator.get_full_text()
        self.deductions = self.parse_standard_deductions()

    def parse_standard_deductions(self):

        deductions = {}

        lines = self.raw_text.split("\n")

        for line in lines:

            if "Standard deduction amount" in line:
                continue

            if "$14,600" in line:
                deductions["single"] = 14600
                deductions["married_separate"] = 14600

            if "$29,200" in line:
                deductions["married_joint"] = 29200
                deductions["qualifying_surviving_spouse"] = 29200

            if "$21,900" in line:
                deductions["head_of_household"] = 21900

        return deductions

    def get_deduction(self, filing_status):
        return self.deductions.get(filing_status, 0)
