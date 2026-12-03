
b=20

def f():

    global b

    a=10
    print(a,b)
    b=-20

f()
print(b)

