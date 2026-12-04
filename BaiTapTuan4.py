k = input("Bài số: ")
if k == "1":
    n = int(input())
    sum = 0
    for i in range(1, n + 1):
        sum += i
    print(sum)
elif k == "2":
    while True:
        try:
            n = int(input("Nhập vào 1 số: "))
            if n > 0:
                for i in range(2, int(n ** 0.5) + 1):
                    if n % i == 0:
                        print("Không phải số nguyên tố")
                        break
                print("Là số nguyên tố")
            else:
                raise ValueError
            break
        except ValueError:
            print("Vui lòng nhập lại")
elif k == "3":
    n = int(input())
    fac = 1
    for i in range(2, n + 1):
        fac *= i
    print(fac)
elif k == "4":
    n = int(input())
    count = 0
    while n > 0:
        count += 1
        n //= 10
    print(count)
elif k == "5":
    n = int(input().strip())
    num = []
    while len(num) < n:
        a = input().strip().split()
        for i in a:
            num.append(i)
            if len(num) == n:
                break
    if "42" in num:
        print("I've found the meaning of life!")
    else:
        print("It's a joke")
elif k == "6":
    while True:
        try:
            a, b = map(int, input().split())
            if a < 0 or b < 0 or a > b:
                raise ValueError
            sum = 0
            for i in range(a, b + 1):
                if i >= 2:
                    for j in range(2, int(i**0.5) + 1):
                        if i % j == 0:
                            break
                    else:
                        sum += i
            print(sum)
        except ValueError:
            print("Sai dữ liệu đầu vào")
            break
elif k == "7":
    n = int(input())
    best = -1
    for i in range(2, n+1):
        for j in range(2, int(i ** 0.5) + 1):
            if i % j == 0:
                break
        else:
            if best < i:
                best = i
    print(best)
elif k == "8":
    def rev(a):
        k = 0
        while a > 0:
            k = k*10 + a % 10
            a //= 10
        return k
    
    n = int(input())
    step = 0
    while n != rev(n):
        n += rev(n)
        step += 1
    print(step, n)
elif k == "9":
    n = int(input())
    scp = []
    for i in range(1, n+1):
        for j in range(1, int(i ** 0.5) + 1):
            if j**j == i:
                scp.append(i)
    print(*scp)
elif k == "10":
    def collatz(h):
        step = 0
        while h != 1:
            if h % 2 == 0:
                h /= 2
            else:
                h = h*3 + 1
            step += 1
        return step, h
    
    n = int(input())
    (max_step, max_val) = (-1, -1)
    for i in range(1,n+1):
        (step, val) = collatz(i)
        if (max_step, -max_val) < (step, -val):
            max_step = step
            max_val = i
    print(i, max_step)
elif k == "11":
    n = int(input())
    if n % 2 == 0:
        n /= 2
    else:
        n = (n - 1) / 2
    print(int(n))
elif k == "12":
    X = int(input())
    N = int(input())
    X = X * 1.0007 ** N
    print(f"{X:.0f}")
elif k == "13":
    def check(n, m):
        divisor1, divisor2 = 0, 0
        for i in range(1, n):
            if n % i == 0:
                divisor1 += i
        for k in range(1, m):
            if m % k == 0:
                divisor2 += k
        return (divisor1 == m and divisor2 == n)

    n, m = map(int, input().split())
    if check(n, m):
        print("true")
    else:
        print("false")
elif k == "14":
    m, n = map(int, input().split())
    best = -1
    if m > n:
        m, n = n, m
    for i in range(1, m + 1):
        if n % i == 0 and m % i == 0:
            if best < i:
                best = i
    print(best)
elif k == "15":
    n , m = map(int, input().split())
    # a + b = n
    # 2a + 4b = m
    # b = n - a
    for i in range(1, m):
        if 2 * i + 4 * (n - i) == m:
            break
    print(n - i, i)

else:
    print("Chưa có bài này")