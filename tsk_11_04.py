import sys

sys.set_int_max_str_digits(400000)

def karatsuba(x, y):
    if x.bit_length() <= 2048 or y.bit_length() <= 2048:
        return x * y

    n = max(x.bit_length(), y.bit_length())
    m = (n + 1) // 2
    x1 = x >> m
    x0 = x & ((1 << m) - 1)
    
    y1 = y >> m
    y0 = y & ((1 << m) - 1)

    z2 = karatsuba(x1, y1)
    z0 = karatsuba(x0, y0)
    z1 = karatsuba(x1 + x0, y1 + y0) - z2 - z0
    return (z2 << (2 * m)) + (z1 << m) + z0

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    a = int(input_data[0])
    b = int(input_data[1])

    if a == 0 or b == 0:
        print(0)
        return

    result = karatsuba(a, b)
    print(result)

if __name__ == '__main__':
    solve()