
def memoize(f):

    rem={}

    def f_ret(x,y):
        
        if (x,y) in rem:
            return rem[(x,y)]
        else:
            ret=f(x,y)
            rem[(x,y)]=ret
            return ret

    return f_ret


