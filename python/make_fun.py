

def add_2(x):
    return x+2

def add_n(x,n):

    return x+n

def make_add_n(n):

    def ret_f(x):
        return x+n

    return ret_f
