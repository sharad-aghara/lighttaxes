def calculateTax(taxableIncome: float) -> float:
    if taxableIncome <= 11000:
        return taxableIncome * 0.10
    elif taxableIncome <= 44725:
        return 1100 + (taxableIncome - 11000) * 0.12
    else:
        return 5154 + (taxableIncome - 44725) * 0.22