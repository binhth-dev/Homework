def leader(lines):
    dict1 = {}
    best_key = None
    best_value = -1
    for i in lines:
        try:
            site, quantity = i.split(",")
            site, quantity = site.strip(), quantity.strip()
            if not site.isalpha() or int(quantity) < 0:
                raise ValueError
            dict1[site] = dict1.get(site, 0) + int(quantity)
        except ValueError:
            continue
    if dict1:
        for key, value in dict1.items():
            if best_value < value:
                best_value = value
                best_key = key
            elif best_value == value:
                best_value = value
                if best_key > key:
                    best_key = key
        return best_key
    else:
        return None

assert leader(['A,2', 'B,6', 'A,4', 'bad', 'C,-1']) == 'A'
assert leader(['bad', ',3', 'C,-1']) is None
assert leader([' A , 3 ', 'B,2']) == 'A'