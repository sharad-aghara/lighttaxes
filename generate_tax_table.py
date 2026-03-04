import json

# 2024 Single filer brackets (official IRS 2024)
brackets = [
    (0, 11000, 0.10),
    (11000, 44725, 0.12),
    (44725, 95375, 0.22),
    (95375, 182100, 0.24),
    (182100, 231250, 0.32),
    (231250, 578125, 0.35),
    (578125, float("inf"), 0.37),
]


def compute_tax(income):
    tax = 0
    for low, high, rate in brackets:
        if income > low:
            taxable = min(income, high) - low
            tax += taxable * rate
        else:
            break
    return round(tax)


table = []

for income in range(0, 100001, 50):
    table.append({"low": income, "high": income + 50, "tax": compute_tax(income)})

with open("data/2024_tax_table_single.json", "w") as f:
    json.dump(table, f, indent=2)

print("Tax table generated successfully.")
