"""Outward, integer replay of the five-point, two-coordinate comparison.
Only scalar sign tests are needed after evaluating the finite formulas."""
import sys,json
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'checks'))
from five import *
import middle as m

def controls(d):
    assert d['J']==8 and len(d['rows'])==3 and 0<=d['pad']<=200
    rows=[]
    for row in d['rows']:
        assert 0<=row['tau']<=d['tm'] and len(row['stars'])==2
        stars=[]
        for i,group in enumerate(row['stars']):
            for a in group:
                assert len(a)==9-i and all(type(x)==int for x in a)
                stars.append([(-1)**i*z for z in a[1-i:][::-1]]+([0]if i else [])+a)
        assert all(len(p)==17 for p in stars)
        assert sum(z*z for p in stars for z in p)<2*d['m']**2
        G=[[rat(sum(p[x]*p[y] for p in stars),d['m']**2)for y in range(17)]for x in range(17)]
        h=[ZERO]*4+[rat(d['pad'],10**6)]*28
        charge=[sum(2*h[i]for i in range(p,32,2)) for p in (0,1)]
        e={int(i):v for i,v in row['edges'].items()}
        for i,v in e.items():
            assert 4<=i<=27 and 0<=40*v<=d['price']
            a=rat(v,d['price'])
            h[i]+=a
            h[i+4]+=a
            charge[i%2]+=2*a
        rows.append((rat(row['tau'],d['tm']),G,h,charge))
    return rows

def sample(k,fields,chs,rows):
    t=(100*k-70)/25
    q=[(1-t)**2,2*t*(1-t),t**2]
    def mix(v):return sum(x*y for x,y in zip(q,v))
    tau=mix(a for a,G,h,r in rows)
    G=[[mix(Z[i][j]for a,Z,h,r in rows)for j in range(17)]for i in range(17)]
    h=[mix(d[i]for a,Z,d,r in rows)for i in range(32)]
    budgets=[]
    for p in (0,1):
        L=2*m.CONST*k**3*sum(((-k*k*u*u/2).exp()*(u*u)) for u in range(2-p,13,2))
        val=L*9999/10000-tau*sum(b*b for t,b,v in fields)-sum(G[i][i] for i in range(p,17,2))-mix(r[p] for a,Z,h,r in rows)
        budgets.append(val.approx(m.Q))
    result=[budgets]
    for T in (0,1):
        X=[x for x in range(-31,32) if (x+T)%3==0]
        C=m.correction(k,T,chs)
        gauss={x:(-k*k*x*x/12).exp() for x in X}
        E={x:[a*gauss[x]for a in m.hermites(x,k)]for x in X}
        F={x:[sum(C[i][j]*E[x][j]for j in m.ACTIVE)for i in m.ACTIVE] for x in X}
        l=sq(3)*m.CONST*k/2*tau
        M={}
        for i,x in enumerate(X):
            for y in X[:i+1]:
                u=(x+2*y)//3
                v=(2*x+y)//3
                r=-2*m.CONST*k**3*(u*v)*(-k*k*(u*u+v*v)/4).exp()
                if max(abs(u),abs(v))<=8:r+=G[u+8][v+8]
                if x==y:r+=h[abs(x)]
                M[x,y]=M[y,x]=r+l*sum(a*E[y][j] for a,j in zip(F[x],m.ACTIVE))
        for b in ((0,1) if T==0 else (2,)):
            V=columns(k,X,b)
            A=[{y:sum(z*M[x,y]for x,z in row.items())for y in X}for row in V]
            result.append([sum(z*f[y]for y,z in col.items()).approx(m.Q)
                for i,f in enumerate(A) for col in V[:i+1]])
    return result

def weights(spec,j,n):
    ix=spec['ix']
    rows=spec['rows']
    assert len(rows)==len(ix) and ix==sorted(set(ix)) and ix[0]==0 and ix[-1]==68
    r=next(i for i in range(1,len(ix)) if j<=ix[i])
    W=[(ix[r]-j)*a+(j-ix[r-1])*b for a,b in zip(rows[r-1],rows[r])]
    assert min(W)>0 and len(W)<=n
    return W+[W[-1]]*(n-len(W))

def cheb(rows,j,n):
    # T_l((j-34)/34). Clear one common denominator 34^degree.
    u=[1,j-34]
    for r in range(2,len(rows)):
        u.append(2*(j-34)*u[-1]-34**2*u[-2])
    w=[sum(a*z*34**(len(rows)-1-r) for r,(a,z) in enumerate(zip(col,u)))for col in zip(*rows)]
    assert len(w)<=n and min(w)>0
    return w+[w[-1]]*(n-len(w))

def check(d):
    fields,_=m.load()
    chs=m.channels(fields)
    rows=controls(d)
    N=68
    Y=list(zip(*(sample(rat(70*N+25*j,100*N),fields,chs,rows)for j in range(N+1))))
    assert len(Y)==4
    compact='weights' not in d
    rounds=[0]*3
    largest=[0]*3
    chebscores=[10**12]*3
    if compact:polys=json.loads((root/'weights.json').read_text())
    if not compact:assert len(d['weights'])==3
    minima=[m.Q]*2
    scores=[10**12]*3
    for j,(p,q) in enumerate(m.interpolation(N)):
        assert sum(p)==q and sum(map(abs,p))<q*10**49
        def bern(vals):
            return [sum(x*y for x,y in zip(p,row))//q for row in zip(*vals)]
        for i,v in enumerate(bern(Y[0])):minima[i]=min(minima[i],v)
        for b,n in enumerate((10,8,18)):
            a=[z//10**50 for z in bern(Y[b+1])]
            assert len(a)==n*(n+1)//2
            def entry(i,r):
                x,y=sorted([i,r])
                return a[y*(y+1)//2+x]
            if compact:
                w=[1]*n
                for t in range(256):
                    diag=[entry(i,i)-10**6-1 for i in range(n)]
                    assert min(diag)>0
                    rhs=[sum(abs(entry(i,l))*w[l]for l in range(n)if l!=i)for i in range(n)]
                    v=[max(z,(u+a-1)//a)for z,u,a in zip(w,rhs,diag)]
                    if w==v:break
                    w=v
                else:raise ArithmeticError((b,j))
                h=cheb(polys[b],j,n)
                for r in range(n):
                    margin=entry(r,r)-sum(abs(entry(r,l))*h[l] for l in range(n) if r!=l)//h[r]-1
                    assert margin>=10**6
                    chebscores[b]=min(chebscores[b],margin)
                largest[b]=max(largest[b],max(w))
                rounds[b]=max(rounds[b],t)
            else:w=weights(d['weights'][b],j,n)
            for i in range(n):
                score=entry(i,i)-sum(abs(entry(i,r))*w[r]for r in range(n)if r!=i)//w[i]
                assert score>10**6,(b,j,i,score)
                scores[b]=min(scores[b],score-1)
    print('price margins in millionths',*[z//10**56 for z in minima])
    print('row margins in trillionths',*scores)
    if compact:print("polynomial row margins in trillionths",*chebscores)
    if compact:print("maximum updates",*rounds,"maximum weights",*largest)
    assert min(minima)>20*10**56
if __name__=='__main__':
    check(json.loads((root/(sys.argv[1]if len(sys.argv)>1 else 'data.json')).read_text()))
