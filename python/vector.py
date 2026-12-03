
class Vector(list):

    def __add__(self,other):

        ret=Vector()

        for val1,val2 in zip(self,other):
            ret.append(val1+val2)

        return ret


    def __repr__(self):

        as_list=list.__repr__(self)
        return f'Vector({as_list})'



