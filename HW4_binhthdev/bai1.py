def checkout(cart):
    a = 0
    for i in range (len(cart)):
        a += cart[i][0] * cart[i][1]
    if a < 300:
        i = 1
    else:
        i = 0
    if 200 <= a < 500:
        a += 30 * i - int(a * 0.05)
    elif 500 <= a:
        a += 30 * i - int(a * 0.1)
    else:
        a += 30 * i
    return a

assert checkout([(50, 2)]) == 130
assert checkout([(100, 2)]) == 220
assert checkout([(80, 2), (170, 1)]) == 314
assert checkout([(250, 2)]) == 450
print(checkout([]))