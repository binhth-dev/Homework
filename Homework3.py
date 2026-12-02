import math

k = input("Bài số: ")

if k == "1":
    for i in range (1, 100):
        if i % 2 != 0:
            print(i)

elif k == "2":
    for i in range (1, 100):
        if i % 2 != 0 and i % 3 == 0:
            print(i)

elif k == "3":
    a = int(input())
    if 1 <= a <= 9:
        for i in range (1, 11):
            print(f"{a} x {i} = {a * i}")
    else:
        print("Không có bảng cửu chương cho số này")

elif k == "4":
    h = int(input())
    for i in range (1, h + 1):
        print(" " * (h - i), end = "")
        if i == 1:
            print("*")
        elif i == h:
            print("*" * (2 * h - 1))
        else:
            print("*" + " " * (2 * i - 3) + "*")

elif k == "5":
    n = int(input())
    sum = 0
    for i in range(1, n+1):
        sum += i
    print(sum)

elif k == "6":
    a = int(input())
    for i in range (1, a + 1):
        if a % i == 0:
            print(i, end = " ")

elif k == "7":
    a = int(input())
    count = 1
    for i in range (2, a + 1):
        if a % i == 0:
            count += 1
    print(count)

elif k == "8":
    def check(para, list1):
        for i in range (2, para + 1):
            if para % i == 0:
                list1.append(i)
    a, b = map(int, input().split())
    c, d = [1], [1]
    check(a, c)
    check(b, d)
    print(list(set(c) & set(d)))

elif k == "9":
    a = int(input())
    for i in range(1, int(a ** 0.5) + 1):
        if i * i == a:
            print(f"{a} là số chính phương")
            break
    else:
        print(f"{a} không phải là số chính phương")

elif k == "10":
    a = int(input())
    sum = 0
    for i in range (1, a + 1):
        if a % i == 0:
            sum += i
    if a == sum:
        print(f"{a} là số hoàn hảo")
    else:
        print(f"{a} không là số hoàn hảo")

elif k == "11":
    while True:
        try:
            a = int(input())
            if a % 2 != 0:
                raise ValueError
            else:
                print("Bạn đã nhập đúng quy tắc")
                break
        except ValueError:
            print("Vui lòng nhập lại")

elif k == "12":
    n = int(input())
    sum = 0
    for k in range(1, n):
        if sum + k >= n:
            break
        sum += k
    print(k)

elif k == "13":
    A = int(input())
    n = 1
    sum = 0
    while sum <= A:
        sum += 1/n
        n += 1
    print(n)

elif k == "14":
    n = ""
    h = ""
    while n != "-1":
        n = input()
        h += n + " "

    h = h.removesuffix("-1 ")

    if h == "":
        print("Chưa có số nào được nhập")
    else:
        a = 0
        dau_cach = h.find(" ")
        Min = int(h[:dau_cach])
        Max = Min

        for i in range (len(h)):
            if h.isdigit():
                a = a * 10 + int(h)
                print(a)
                continue
            if Max < a:
                Max = a
            if Min > a:
                Min = a
            a = 0
        
        print(Max, Min)

elif k == "15":
    n = int(input())
    k = n
    count = 0
    print(f"Đếm bằng chuỗi: {len(str(n))}")
    if k == 0:
        count += 1
    else:
        while k > 0:
            k //= 10
            count += 1
    print(f"Đếm bằng cách tách số: {count}")
    def recursion(n):
        if n < 10:
            return 1
        return 1 + recursion(n // 10)
    print(f"Đếm bằng đệ quy: {recursion(n)}")
    if k == 0:
        a = 1
    else:
        a = int(math.log10(n)) + 1
    print(f"Đếm bằng Logarit cơ số 10: {a}")

elif k == "16":
    n = int(input())
    dau_vao = n
    a = 0
    b = 0
    while n > 0:
        l = n % 10
        if l % 2 == 0:
            a += 1
        else:
            b += 1
        n //= 10
    print(f"{dau_vao} có {a} số chẵn và {b} số lẻ")

elif k == "17":
    n = int(input())
    sum = 0
    while n > 0:
        sum += n % 10
        n //= 10
    print(sum)
elif k == "18":
    n = int(input())
    sum = 0
    while n > 0:
        sum += n % 10
        n //= 10
    if sum % 3 == 0:
        print(f"{n} là số dạng 3^k")
    else:
        print(f"{n} không là số dạng 3^k")
elif k == "19":
    A = int(input())
    a, b,c = 1,1,1
    while c < A:
        c = a + b
        a = b
        b = c
    print(a)
elif k == "20":
    n = int(input())
    count = 0
    for i in range(2, n+ 1):
        for j in range(2,int(i**0.5) + 1):
            if i % j == 0:
                break
        else:
            count += 1
    print(count)


else:
    print("Chưa có bài này")