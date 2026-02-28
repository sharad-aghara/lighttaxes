from agents.base import BaseAgent
from tools.standerdDeduction import getStanderdDeduction
from tools.taxTable import calculateTax
import json

class Form1040Agent(BaseAgent):

    def run(self, context: dict) -> dict:

        wages = context.get("w2_income", 0)
        interest = context.get("total_interest", 0)
        filing_status = context.get("filing_status")

        total_income = wages + interest

        standard_deduction = getStanderdDeduction(filing_status)

        taxable_income = max(total_income - standard_deduction, 0)

        tax = calculateTax(taxable_income)

        return {
            "total_income": total_income,
            "standard_deduction": standard_deduction,
            "taxable_income": taxable_income,
            "tax": tax
        }