n = int(input())
def is_happy(n):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        s = 0
        temp = n
        while temp > 0:
            d = temp % 10
            s += d * d
            temp //= 10
        n = s
    return n == 1
print(is_happy(n))
