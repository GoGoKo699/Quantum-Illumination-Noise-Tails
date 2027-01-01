"""The test evaluates finite two-burst linear programs on a grid and compares them with the three analytic envelope pieces."""
from math import exp

def risk(x):
    return exp(-1/x)/(2*x) if x else 0.

def grid(t):
    values = []
    for i in range(121):
        x = i/40
        if x > t:
            continue
        values.append(risk(x))
        for j in range(i+1,121):
            y = j/40
            if y >= t:
                values.append(((y-t)*risk(x)+(t-x)*risk(y))/(y-x))
    return max(values)

for t in (.25,.5,.7,1.,1.5):
    y = min(1,max(t,.5))
    value = grid(t)
    print(t,value)
    assert abs(value-min(1,t/y)*risk(y))<1e-13
assert grid(.25) > risk(.25)
print("OK")
