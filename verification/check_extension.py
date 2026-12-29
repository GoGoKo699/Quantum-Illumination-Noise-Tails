"""Rational enclosures of the unknown-phase coherent illumination constant."""
from math import exp
from fractions import Fraction
from functools import lru_cache

B = 10**8  # scale of x in exp(x)
D = 10**23  # scale for bounds on series terms

def ceildiv(a,b):
    return (a+b-1)//b

@lru_cache(maxsize=2)
def series(x,bessel=False):
    # For Bessel, x/B**2 is st. Otherwise x/B is the Poisson parameter.
    base = B**2 if bessel else B
    assert 0<=x<=24*base
    lo,hi=[D],[D]
    for j in range(1,122):
        den = base*(j*j if bessel else j)
        lo.append(lo[-1]*x//den)
        hi.append(ceildiv(hi[-1]*x,den))
    tail = 2*hi.pop()
    lo.pop()
    return lo,hi,tail

def bounds(x,bessel=False):
    lo,hi,tail = series(x,bessel)
    return sum(lo),sum(hi)+tail

def threshold(s):
    # Float selects a candidate test threshold only. All bounds are integer.
    x = s/B
    low,high=0.,24.
    for _ in range(43):
        t = (low+high)/2
        term=val=1.
        for j in range(1,72):
            term*=x*t/(j*j)
            val+=term
        if val>exp(x):
            high=t
        else:
            low=t
    return round(B*t)

def numerator(s,t,upper):
    a,b,tail_s = series(s)
    c,d,tail_t = series(t)
    if upper:
        e = sum(b)+tail_s
        total = e*(D+tail_t)
        left,right=b,d
    else:
        total = sum(a)*D
        left,right=a,c
    prefix=0
    for x,y in zip(left,right):
        total += prefix*y
        prefix += x
    return total

def risk_upper(s):
    t = threshold(s)
    return Fraction(numerator(s,t,True), 2*bounds(s)[0]*bounds(t)[0])

def risk_lower(s):
    t = threshold(s)
    lo,hi = t-3,t+3
    assert bounds(s*lo,True)[1] < bounds(s)[0]
    assert bounds(s*hi,True)[0] > bounds(s)[1]
    return Fraction(numerator(s,lo,False),2*bounds(s)[1]*bounds(hi)[1])

def certify():
    # s<=1 gives <=1/2. On s>=24 the radial midpoint rule gives <=24 exp(-6).
    assert bounds(6*B)[0]>48*D
    upper = Fraction(1,2)
    step = B//50
    last = risk_upper(B)
    for s in range(B+step,24*B+1,step):
        cur = risk_upper(s)
        endpoint = max(cur*s,last*(s-step))/B
        upper=max(upper,endpoint+max(0,last-cur)*Fraction(step,4*B))
        last=cur
    s = 34075*B//10000
    lower = risk_lower(s)*s/B
    assert Fraction(57265,100000)<lower<=upper<Fraction(57268,100000)
    e0,e1 = bounds(B)
    assert Fraction(3113,1000)<2*lower*e0/D<=2*upper*e1/D<Fraction(3114,1000)
    print("Certified 0.57265 < C < 0.57268, 3.113 < 2eC < 3.114")
    print("Approximate enclosure endpoints",float(lower),float(upper))

if __name__=="__main__":
    certify()
