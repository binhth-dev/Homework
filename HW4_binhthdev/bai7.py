def reward(x, n):
    history1 = [x]
    for _ in range(n):
        if x % 3 == 0:
            x += 4
        else:
            x += 2
        history1.append(x)
    return x, history1

def throttle(x, n):
    history2 = [x]
    for _ in range(n):
        x //= 2
        history2.append(x)
    return x, history2

def apply_n(operation, start, n):
    result, history = operation(start, n)
    return result, history

def simulate(point):
    res1, his1 = apply_n(reward, point, 3)
    res2, his2 = apply_n(throttle, res1, 2)
    his3 = (his1, his2)
    return his3

assert simulate(7) == ([7, 9, 13, 15], [15, 7, 3])
assert simulate(3) == ([3, 7, 9, 13], [13, 6, 3])