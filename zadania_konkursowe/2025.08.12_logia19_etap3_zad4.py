import time

def pali(n):
    palindromy = []
    wynik = 0
    for i in range(1,n):
        if str(i) == str(i)[::- 1]:
            palindromy.append(i)

    dl = len(palindromy)
    for a in range(dl - 2):
        for b in range(a + 1,dl - 1):
            for c in range(b + 1,dl):
                if palindromy[a] + palindromy[b] + palindromy[c] == n:
                    wynik += 1

    print(wynik)



    
##start_time = time.time()
##pali(100_000)
##end_time = time.time()
##print(f"Execution time: {end_time - start_time:.6f} seconds")

##pali(27)



##def pali_fast(n: int) -> int:
##    # collect palindromes < n (cheap enough with str[::-1])
##    pals = [i for i in range(1, n) if str(i) == str(i)[::-1]]
##    L = len(pals)
##    wynik = 0
##
##    for a in range(L - 2):
##        # pruning
##        if pals[a] + pals[a+1] + pals[a+2] > n:
##            break
##        if pals[a] + pals[-2] + pals[-1] < n:
##            continue
##
##        target = n - pals[a]
##        b, c = a + 1, L - 1
##        while b < c:
##            s = pals[b] + pals[c]
##            if s == target:
##                wynik += 1
##                b += 1
##                c -= 1
##            elif s < target:
##                b += 1
##            else:
##                c -= 1
##    print (wynik)
##
##start_time = time.time()
##pali_fast(100_000)
##end_time = time.time()
##print(f"Execution time: {end_time - start_time:.6f} seconds")




