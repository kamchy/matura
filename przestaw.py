n = 123456

def swap(n):
    if (n > 99):
        raise Error(f'n is {n}, should be less than 99')
    if n < 10:
        return n
    d, m = divmod(n, 10)
    return m * 10 + d

def nonrec(n):
    res = 0
    mult = 1
    d, m = divmod(n, 100)
    while (d > 0):
        res = mult * swap(m) + res
        d, m = divmod(d, 100)
        mult *= 100
    res = mult * swap(m) + res
    return res

def rec(n):
    n, r = divmod(n, 100)
    a, b = divmod(r, 10)
    if (n > 0):
        w = a + 10 * b + 100 * rec(n)
    else:
        if (a > 0):
            w = a + 10 * b
        else:
            w = b
    return w

def test(n):
    r = rec(n)
    nr = nonrec(n)
    
    print(f'[{" OK" if r == nr else "NOK"}] n={n}, rec={r}, nonrec={nr}')

if __name__ == "__main__":
    test(5)
    test(13)
    test(234)
    test(1000)
    test(12345)
    test(123456)
