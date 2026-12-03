
from memoize import memoize
from functools import cache

#@memoize
@cache
def comb(n,k):

    if k==0 or n==k:
        return 1
    else:
        return comb(n-1,k-1)+comb(n-1,k)

# comb=memoize(comb) toto robi dekorator vyssie

remember={}

def comb_fast(n,k):

    if (n,k) in remember:
        return remember[(n,k)]
    if k==0 or n==k:
        ret=1
    else:
        ret=comb_fast(n-1,k-1)+comb_fast(n-1,k)
    remember[(n,k)]=ret
    return ret 





