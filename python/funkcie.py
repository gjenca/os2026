#!/usr/bin/env python3

def f(a,b):

    print('a=',a,'b=',b)


f(1,2)


def f(a,b=100):

    print('a=',a,'b=',b)

f(1,2)
f(1)

def my_sum(*zoz,start_at=0):

    ret=start_at
    for num in zoz:
        ret=ret+num
    return ret

print(my_sum(1,2,3))
print(my_sum(1,2,3,start_at=6))
print(my_sum("hlava","nohy",start_at=""))


