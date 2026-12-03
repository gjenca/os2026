#!/usr/bin/env python3


def primes(to,fromm=2):

    ret=[]
    for n in range(fromm,to):
        for d in range(2,n//2+1):
            if (n % d) == 0:
                break
        else:
            ret.append(n)
    return ret

def primes_print(to):

    for prime in primes(to):
        print(prime)

#print(primes(50))
#print(primes(50,25))
#print(primes(50,fromm=25))
#print(primes(50,fromm=25))

