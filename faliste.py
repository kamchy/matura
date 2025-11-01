
def fal(n):
    b, m = divmod(n, 100)
    if (b == 0):
        return n
    else:
        d, j = divmod(m, 10)
        t = [d, j]
        idx = 1
        res = m
        base = 100
        while b > 0:
            res +=  t[idx] * base 
            idx = (idx + 1) % 2
            base = base * 10
            b, _ = divmod(b, 10)
    return res
        
        
    
    
def main():
    for n in [326, 414141, 7732, 21289]:
        test(n)
    
def test(n):
    print(f'{n} - bazowa\n{fal(n)} - falista')
if __name__ == "__main__":
    main()
