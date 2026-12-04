#W5A1
def Max_Of_Two(a, b):
    if a < b:
        return b
    else:
        return a

#W5A2
def Swap(a, b):
    return b, a

#W5A3
def isinterger(n):
    for i in range(1, (n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

#W5A4
def perfectnum(a:int):
    sum = 0
    for i in range(1, a+ 1):
        if a % i == 0:
            sum += i
    if sum == a:
        return True
    else:
        return False

#W5A5
def search(list1, k):
    for i, j in enumerate(list1):
        if j == k:
            return i
    return -1

#W5A6
def factorial(n):
    if n < 0:
        return None
    elif n == 0:
        return 1
    else:
        return n * factorial(n-1)

#W5A7
def calc(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        return a / b
    else:
        return "Không có toán tử này"

#W5A8
def hamming_dis(a, b):
    count = 0
    bit_a, bit_b = bin(a)[2:], bin(b)[2:]
    if len(bit_a) > len(bit_b):
        max_len = len(bit_a)
    else:
        max_len = len(bit_b)
    bit_a = bit_a.zfill(max_len)
    for a, b in zip(bit_a, bit_b):
        if a != b:
            count += 1
    return count

#W5A9
def sum_digit(n):
    summ = 0
    while n > 0:
        summ += n % 10
        n //= 10
    return summ

#W5A10
def are_isomorphic(a, b):
    ab = {}
    ba = {}
    for char_a, char_b in zip(a, b):
        if char_a in ab and ab[char_a] != char_b: #kiểm tra char_a tồn tại, nếu tồn tại thì ánh xạ char_b không
            return False #nếu không thì sai
        if char_b in ba and ba[char_b] != char_a: #tương tự
            return False
        ab[char_a] = char_b #ghi nhận ánh xạ char_a -> char_b
        ba[char_b] = char_a #ghi nhận ánh xạ char_b -> char_a
    return True

#W5A11
def is_product_divisible_by_10(a, b):
    return a*b % 10 == 0

#W5A12
def divide_with_remainder(dividend, divisor):
    q = dividend // divisor
    r = dividend - divisor * q
    return (q, r)

#W5A13 giống W5A1

#W5A14