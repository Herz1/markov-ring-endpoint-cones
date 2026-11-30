"""Explicit families for endpoint cones of finite Markov rings.

Index convention: row i jumps clockwise to (i+1)%n.
The algebraic constructors accept Fraction, float, or mpmath numbers.
No universal mathematical claim is inferred from this module.
"""
from __future__ import annotations
import math

def require(condition, message):
    if not condition:
        raise AssertionError(message)

def matrix_from_rates(forward, backward, diagonal=None, generator=False):
    n=len(forward)
    zero=forward[0]*0
    out=[[zero for _ in range(n)] for _ in range(n)]
    for i in range(n):
        out[i][(i+1)%n]+=forward[i]
        out[i][(i-1)%n]+=backward[i]
        out[i][i]=-(forward[i]+backward[i]) if generator else diagonal[i]
    return out

def left_rates(n, w, epsilon, holding=0):
    """Exact affinity exp(F)=w**(2*floor(n/2)).
    Left dimer family; holding=t adds tI to the effective displacement.
    """
    require(n>=3,"n must be at least 3")
    m=n//2
    one=w*0+1
    zero=one*0
    a=[];b=[];d=[]
    for j in range(m):
        ca=2 if n%2 and j==0 else 1
        cb=2 if n%2 and j==m-1 else 1
        z=ca*epsilon/w
        a.append(one/(one+z));b.append(z/(one+z));d.append(zero)
        z=cb*epsilon*w
        hold=holding*epsilon
        a.append((one-hold)*z/(one+z))
        b.append((one-hold)/(one+z));d.append(hold)
    if n%2:
        a.append(one/2);b.append(one/2);d.append(zero)
    return a,b,d

def left_matrix(n,w,epsilon,holding=0):
    return matrix_from_rates(*left_rates(n,w,epsilon,holding))

def left_effective(n,w,holding=0):
    m=n//2;zero=w*0;one=zero+1
    u=[[zero for _ in range(m)] for _ in range(m)]
    for i in range(m-1):u[i][i+1]=one
    u[m-1][0]=-one if n%2 else one
    return [[((w+one/w)/2+holding if i==j else zero)
             -w*u[i][j]/2-u[j][i]/(2*w)
             for j in range(m)] for i in range(m)]

def left_embedding(n,one=1):
    m=n//2;zero=one*0
    e=[[zero for _ in range(m)] for _ in range(n)]
    l=[[zero for _ in range(n)] for _ in range(m)]
    for j in range(m):
        e[2*j][j]=one;e[2*j+1][j]=-one
        l[j][2*j]=one/2;l[j][2*j+1]=-one/2
    if n%2:
        e[-1][0]-=one/2;e[-1][-1]+=one/2
    return e,l

def left_derivative(n,w,holding=0):
    m=n//2;zero=w*0;one=zero+1
    a=[];b=[];d=[]
    for j in range(m):
        ca=2 if n%2 and j==0 else 1
        cb=2 if n%2 and j==m-1 else 1
        a.extend([-ca/w,cb*w])
        b.extend([ca/w,-cb*w-holding])
        d.extend([zero,holding])
    if n%2:
        a.append(zero);b.append(zero);d.append(zero)
    return matrix_from_rates(a,b,d)

def right_rates(n,w,epsilon,row_slowdown=1):
    """Embed an (n-1)-ring by splitting its closing edge with a fast state.
    Affinity exp(F)=w**(2*(n-1)) exactly; fast escape rate is one.
    row_slowdown changes the first slow row and preserves affinity.
    """
    require(n>=3,"n must be at least 3")
    s=n-1;one=w*0+1;zero=one*0
    a=[];b=[];d=[]
    for i in range(s):
        forward=epsilon*w*(2 if i==s-1 else 1)
        backward=epsilon/w*(2 if i==0 else 1)
        if i==0:
            forward*=row_slowdown;backward*=row_slowdown
        a.append(forward);b.append(backward)
        d.append(one-forward-backward)
    a.append(one/2);b.append(one/2);d.append(zero)
    return a,b,d

def right_matrix(n,w,epsilon,row_slowdown=1):
    return matrix_from_rates(*right_rates(n,w,epsilon,row_slowdown))

def right_effective(n,w,row_slowdown=1):
    s=n-1;one=w*0+1
    a=[w for _ in range(s)];b=[one/w for _ in range(s)]
    a[0]*=row_slowdown;b[0]*=row_slowdown
    return matrix_from_rates(a,b,generator=True)

def left_constant(n,F):
    if n<5 or (n%2==0 and n<6):
        raise ValueError("No nonreal left-endpoint sequences in these dimensions.")
    m=n//2
    angle=math.pi/(2*m) if n%2 else math.pi/m
    return math.tanh(F/(2*m))/math.tan(angle)

def right_constant(n,F):
    if n<4:raise ValueError("No nonreal right-endpoint sequences for n=3.")
    s=n-1
    return math.tanh(F/(2*s))/math.tan(math.pi/s)

def hierarchical_generator(epsilon,power=3,w=2):
    """Twelve-state example with slow eigenvalues far below the first trace scale.
    Six strong dimers; the six-state trace has three further pairs.
    Affinity is 6*log(w), independent of epsilon and power.
    """
    one=epsilon*0+1;zero=one*0
    s=6;n=2*s
    r=[[zero for _ in range(n)] for _ in range(n)]
    for j in range(s):
        r[2*j][2*j+1]=one;r[2*j+1][2*j]=one
        if j%2==0:
            f=epsilon;back=epsilon**(1+power)
        else:
            f=epsilon**(3+power)*w;back=epsilon**3/w
        r[2*j+1][(2*j+2)%n]=f
        r[(2*j+2)%n][2*j+1]=back
    for i in range(n):r[i][i]=-sum(r[i])
    return r

def affinity_log(forward,backward):
    return sum(math.log(float(x)) for x in forward)-sum(math.log(float(x)) for x in backward)
