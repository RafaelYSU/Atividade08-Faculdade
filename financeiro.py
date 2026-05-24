def simpleI(c:float, i:float, t:float):
    result = c*(1+i*t)
    return result

def compoundI(c:float, i:float, t:float):
    result = c*(1+i)**t
    return result

def discount(fv:float, d:float):
    finalV = fv* (1-d)
    return finalV

def pIncrease(fv:float, i:float):
    finalV = fv* (1+i)
    return finalV

def installment(v:float, n:int):
    p = v/n
    return p
