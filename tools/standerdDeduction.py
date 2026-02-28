def getStanderdDeduction(fillingStatus: str) -> int:
    table = {
        "single": 14600,
        "mfj": 29200,
        "hoh": 21900
    }

    return table.get(fillingStatus.lower(), 0)