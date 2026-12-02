def analyze(records):
    totals = {}
    cleaned = []
    for category, amount in records:
        if amount <= 0:
            continue
        cleaned.append((category, amount))
        if category not in totals:
            totals[category] = 0
        totals[category] += amount
    return totals, cleaned 


assert analyze([('food', 30), ('travel', -5), ('food', 20)]) == ({'food': 50}, [('food', 30), ('food', 20)])
assert analyze([('a', 0), ('b', -2)]) == ({}, [])