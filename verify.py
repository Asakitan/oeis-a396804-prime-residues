from math import factorial,prod
def solve(p):
    one={(0,0):1};x={(1,0):1};e={(0,1):1}
    def add(a,b):
        c=dict(a)
        for i,v in b.items():c[i]=(v+c.get(i,0))%p
        return {i:v for i,v in c.items() if v}
    def scale(a,j):return {i:j*v%p for i,v in a.items() if j*v%p}
    def mul(a,b):
        c={}
        for (l,j),u in a.items():
            for (h,i),v in b.items():
                if l+h<p:
                    t=(l+h,(j+i)%p);c[t]=(c.get(t,0)+u*v)%p
        return {t:v for t,v in c.items() if v}
    def power(z,n):
        a=one
        for _ in range(n):a=mul(a,z)
        return a
    def trunc_exp(z):
        a={}
        for i in range(p):a=add(a,scale(power(z,i),pow(factorial(i),-1,p)))
        return a
    inv=trunc_exp(scale(x,-1))
    def exp0(h):return mul(mul(e,inv),trunc_exp(h))
    def comp(f,h):
        a={};y=exp0(h)
        for (r,j),v in f.items():a=add(a,scale(mul(power(h,r),power(y,j)),v))
        return a
    def step(f):
        h=x
        for _ in range(4):h=comp(f,h)
        return mul(x,exp0(h))
    f=x
    for i in range(50):
        g=step(f)
        if f==g:break
        f=g
    assert step(f)==f
    def val(n):
        return sum(c*prod(n-t for t in range(r))*pow(j,n-r,p)
                   for (r,j),c in f.items() if r<=n)%p
    vals=[val(n) for n in range(1,2*p*p+1)]
    print("p=",p,"coefficients",sorted(f.items()),"values",vals[:p*(p-1)+p])
    if p==3:assert all(a==[1,2,0,1,1,0][j%6] for j,a in enumerate(vals))
    if p==5:assert 3 not in vals
for p in [3,5]:solve(p)
