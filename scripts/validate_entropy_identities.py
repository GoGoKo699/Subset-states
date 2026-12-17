"""Checks of new entropy analysis independent of stored Monte Carlo samples.
Requires NumPy, SciPy and SymPy. The purity reference is arXiv:2505.06158v3,
supplementary Eq. (SD.15). Checks are finite and complement analytic bounds.
"""
import os
import sys
from pathlib import Path
if not __debug__:
    raise SystemExit("Run with assertions enabled (omit -O and -OO).")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
from math import log,sqrt,pi,cos
from itertools import product
import numpy as np
import sympy as sp
from subset_states.core import fixed_cardinality_average_purity
from scipy.integrate import quad
from scipy.special import xlogy

# Rational arithmetic. Keep Gram matrices rational using the unscaled centered row.
def schur_grid():
    count=0
    for d in [2,3]:
        for p in map(sp.Rational,['1/4','1/2','2/3']):
            k=d*p*(1-p)
            for u in map(sp.Rational,['1/8','1','4']):
                moments=sp.zeros(7,1)
                for bits in product((0,1), repeat=d*d):
                    prob=p**sum(bits)*(1-p)**(d*d-sum(bits))
                    V=sp.Matrix(d,d,bits)-p*sp.ones(d,d)
                    z=V.row(0).T
                    HH=u*(u*sp.eye(d)+V.T*V/k).inv()
                    Hi=u*(u*sp.eye(d)+V[1:,:].T*V[1:,:]/k).inv()
                    R=sp.trace(HH)/d
                    mu=sp.trace(Hi)/d
                    xi=(z.T*Hi*z)[0]/k
                    G=u*(u*sp.eye(d)+V*V.T/k).inv()
                    s=G[0,0]
                    assert s==u/(u+xi)
                    assert mu-R==(z.T*Hi*Hi*z)[0]/(k*d*(u+xi))
                    delta=u*(xi-mu)**2/((u+mu)*(u+xi))
                    A=sum(Hi[j,j]*(z[j]**2/k-sp.Rational(1,d)) for j in range(d))
                    diag=sum(Hi[j,j]**2 for j in range(d))
                    moments+=prob*sp.Matrix([R,R**2,delta,s*(mu-R),
                         k*A*A-(1-4*p*(1-p))*diag/d,
                         (xi-mu-A)**2-2*(sp.trace(Hi**2)-diag)/d**2,A*(xi-mu-A)])
                    count+=1
                m,m2,dlt,rank,dg,off,mix=moments
                assert m*m+u*m-u == dlt-(m2-m*m)-rank
                assert dg==off==mix==0
    print('Rational binary-array/parameter combinations tested:',count)

def exchange_test():
    d=4
    N=d*d
    ids=np.arange(1<<N)
    X=((ids[:,None] >> np.arange(N))&1).reshape(-1,d,d).astype(float)
    count=X.sum((1,2)).astype(int)
    def ent(A):
        e=np.maximum(np.linalg.eigvalsh(A@A.transpose(0,2,1)),0.)
        return -xlogy(e,e).sum(1)
    def h(t):
        return -xlogy(t,t)-xlogy(1-t,1-t)
    S=ent(X/np.sqrt(np.maximum(1,count[:,None,None])))
    totals=np.zeros(len(ids))
    for i in range(N):
        for j in range(i+1,N):
            mask=((ids>>i)^(ids>>j))&1
            other=ids^(1<<i)^(1<<j)
            totals+=mask*(S-S[other])**2
    ratios=[]
    for M in range(1,N):
        J=count==M
        A=X[J]
        p=M/N
        Y=(A-p)/sqrt(M*(1-p))
        e=np.ones(d)/sqrt(d)
        for Z in [Y,Y.transpose(0,2,1)]:
            assert abs(np.mean(((Z@e)**2).sum(1))-1/(d+1))<1e-12
        # Orthogonal block truncations and a simultaneous reflection on both sides.
        P=np.outer(e,e)
        Q=np.eye(d)-P
        reflection=Q-P
        Y0=Q@Y@Q
        off=Y-Y0
        C=A/sqrt(M)
        C0=sqrt(p)*P+sqrt(1-p)*Y0
        assert np.max(abs(P@Y@P))<1e-12
        off_norm2=(off*off).sum((1,2))
        assert abs(off_norm2.mean()-2/(d+1))<1e-12
        assert np.max(abs(reflection@Y@reflection-(Y0-off)))<1e-12
        assert np.max(abs(reflection@C@reflection-(C0-sqrt(1-p)*off)))<1e-12
        # F must be evaluated without renormalising the truncated matrices.
        def F(V):
            return log(d)*(V*V).sum((1,2))-ent(V)
        block=p*log(d*p)+(1-p)*F(Y0)+(1-p)*(Y0*Y0).sum((1,2))*log(1-p)
        assert np.max(abs(F(C0)-block))<2e-12
        # On the unit ball |g''| <= 4 ln d + 6. Each of the two regularized
        # Taylor comparisons has error at most d^(-2)+(2 ln d+3)||Z||^2.
        sep=h(p)+(1-p)*ent(Y)-S[J]
        limit=2/d**2+(1-p)*(6*log(d)+6)*off_norm2
        assert np.all(np.abs(sep)<=limit+1e-12)
        # Direct ensemble check of the mean purity in the discussion.
        rho=C@C.transpose(0,2,1)
        b=(d-1)**2/((N-1)*(N-2)*(N-3))
        expected=2/(d+1)+b*(M**2-6*M+11+N*(N-5)/M)
        assert abs(np.mean((rho*rho).sum((1,2)))-expected)<2e-12
        assert abs(fixed_cardinality_average_purity(4,M)-expected)<2e-12
        rhs=.5*min(M,N-M)*totals[J].mean()/(M*(N-M))
        assert S[J].var()<=rhs+1e-13
        if rhs>1e-13:ratios.append(S[J].var()/rhs)
    print('Block reflection, entropy separation and mean purity checks passed.')
    print('Exhaustive d=4 patterns:',len(ids),'directed swaps:',N*(N-1)*2**(N-2))
    print('Largest variance / slice bound (nondegenerate):',max(ratios))
    # Explicit d=4 label pair, differing in the least significant bit
    # Choose a balanced cut containing all differences on one side.
    assert abs(S[3])<1e-12 and abs(S[count==2].mean()-3*log(2)/5)<1e-12

def spectral():
    # Noiry (2018) eq 1.1, alpha=1. Check against the Stieltjes response
    # of the entropy calculation over a range of positive u.
    check=lambda fun:quad(lambda t:cos(2*t)*fun(2+2*cos(t))/pi,0,pi,epsabs=3.e-13,epsrel=3.e-13)[0]
    assert abs(check(lambda x:1))<1e-12 and abs(check(lambda x:x))<1e-12
    assert abs(check(lambda x:x*x)-1)<1e-12
    val=check(lambda x:xlogy(x,x))
    err=0.
    for u in np.logspace(-6,6,31):
        r=2/(1+sqrt(1+4/u))
        f=r*r*(1-r)/(2*r+u)
        err=max(err,abs(check(lambda x:u/(x+u))-f))
    print('Signed-density x ln x integral:',val,'max absolute transform error:',err)
    assert abs(val-1/3)<1e-12 and err<1.e-11


def purity_identity():
    """Compare the count with the real-amplitude permutation formula (SD.15)."""
    import sympy as s
    d,M=s.symbols('d M',positive=True)
    N=d**2
    p=M/N
    base=((1-4/N)*(2/d)-2/N*(1-5/N))/((1-3/N)*(1-2/N))
    coef=(1-1/d)**2/((1-1/N)*(1-2/N)*(1-3/N))
    def perm(I,z2,wx):
        # real amplitudes, y=1 and wx=(sum ai**3)*(sum ai)
        return base+coef*((1-5/N)*I+1/N**2+8*wx/N**2-6*z2/N+z2**2)
    original=1/M+2*(d-1)*(M-1)/(M*(N-1))+(d-1)**2*(M-1)*(M-2)*(M-3)/(M*(N-1)*(N-2)*(N-3))
    assert s.factor(perm(1/M,p,1)-original)==0
    b = (d-1)**2/((N-1)*(N-2)*(N-3))
    simplified = 2/(d+1) + b*(M**2-6*M+11+N*(N-5)/M)
    assert s.factor(original-simplified)==0
    assert s.factor(M**2*s.diff(original,M)/b - (2*M**3-6*M**2-N*(N-5)))==0
    print('Mean purity identity and stationary equation verified.')

if __name__=="__main__":
    spectral()
    exchange_test()
    purity_identity()
    schur_grid()
    print("All entropy identity checks passed.")
