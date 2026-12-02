def spike_indices(readings, k, factor):
    list1 = []
    list2 = []
    for i, x in enumerate(readings):
        if x < 0:
            continue
        if list1:
            previous = list1[-k:]
            avg = sum(previous) / len(previous)
            if x > factor * avg:
                list2.append(i)
        list1.append(x)
    return list2

assert spike_indices([10, 12, -1, 30, 15, 40], 2, 1.5) == [3, 5]
assert spike_indices([5, 10], 1, 2) == []
assert spike_indices([-1, 0, 3], 1, 2) == [2]