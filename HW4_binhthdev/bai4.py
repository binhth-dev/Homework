def choose_candidate(candidates):
    best = None
    for name, score, absences in candidates:
        if score >= 60:
            if best is None:
                best = (name, score, absences)
                continue
            if score > best[1]:
                best = (name, score, absences)
            elif score == best[1]:
                if absences < best[2]:
                    best = (name, score, absences)
                elif absences == best[2]:
                    if name < best[0]:
                        best = (name, score, absences)
    if best is None:
        return None
    return best[0]

assert choose_candidate([('An', 80, 1), ('Binh', 80, 1)]) == 'An'
assert choose_candidate([('Lan', 75, 4), ('Chi', 75, 1)]) == 'Chi'
assert choose_candidate([('A', 59, 0), ('B', 20, 0)]) is None