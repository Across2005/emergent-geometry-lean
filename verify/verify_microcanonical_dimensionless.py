# -*- coding: utf-8 -*-
# Dimensionless form of the microcanonical momentum-shell peak.
# Scope: emergence Lemmas B-C, FoP Sec. 3, coupling and complexity "self-contained microcanonical prerequisites".
# Q = 2mE has dimension [p]^2, so ln(pi Q) is undefined until a momentum unit is fixed. With the reference unit
#   p0 = h/lambda_0 = sqrt(2 pi m kB T0)   (inverse thermal wavelength at a fixed reference temperature T0),
#   Lambda := pi Q / p0^2 = E/(kB T0) = E/(2 eps0),   eps0 := kB T0 / 2,
# the dimensionless count is  g(f;Lambda) = ln[Omega_p / p0^f] = (f/2) ln Lambda - ln Gamma(f/2+1)
# and the peak equation is  psi(f/2+1) = ln Lambda.  f* is a function of Lambda only (not of Q alone).
# Style follows verify_emergence.py: symbolic asserts, then numeric slices, then 'ALL CHECKS PASSED'.
import sympy as sp, mpmath as mp
mp.mp.dps = 40
f = sp.symbols('f', positive=True); Lam = sp.symbols('Lambda', positive=True); al = sp.symbols('alpha', positive=True)
E, mass, kB, T0, h = sp.symbols('E m k_B T_0 h', positive=True)

# 0. Lambda is dimensionless; pi Q lambda0^2 / h^2 = pi Q / p0^2 = E/(kB T0) = E/(2 eps0)
Q = 2*mass*E; lam0 = h/sp.sqrt(2*sp.pi*mass*kB*T0); p0 = h/lam0
assert sp.simplify(sp.pi*Q*lam0**2/h**2 - E/(kB*T0)) == 0
assert sp.simplify(sp.pi*Q/p0**2 - E/(kB*T0)) == 0
# FoP/emergence convention (2m = 1, p0 = 1):  p0^2 = pi kB T0 = 1  <=>  kB T0 = 1/pi, eps0 = 1/(2 pi)
kT = sp.symbols('kBT', positive=True)
assert sp.solve(sp.Eq(sp.pi*kT, 1), kT) == [1/sp.pi]

# 1. dimensionless count and its derivatives (Lemma B)
g = (f/2)*sp.log(Lam) - sp.loggamma(f/2+1)
d1 = sp.diff(g, f); d2 = sp.diff(g, f, 2)
assert sp.simplify(d1 - sp.Rational(1, 2)*(sp.log(Lam) - sp.digamma(f/2+1))) == 0
assert sp.simplify(d2 + sp.Rational(1, 4)*sp.polygamma(1, f/2+1)) == 0
# strict concavity certificate: psi_1(x) = sum_{k>=0} (x+k)^-2 > 0; partial sums are lower bounds,
# and the tail is bounded by  sum_{k>=K} (x+k)^-2 <= int_{K-1}^inf (x+u)^-2 du = 1/(x+K-1)
def psi1_lower(xv, K=400): return sum((xv+j)**-2 for j in range(K))
for xv in (0.01, 0.5, 1.0, 3.5, 10.0, 100.0, 1000.0):
    assert psi1_lower(xv) > 0 and abs(float(sp.polygamma(1, xv)) - psi1_lower(xv)) < 1/(xv+399)

# 2. unit rescaling p0 -> alpha p0 at fixed physical Q: Lambda -> Lambda/alpha^2 and g -> g - f ln alpha (not invariant)
ga = (f/2)*sp.log(Lam/al**2) - sp.loggamma(f/2+1)
assert sp.simplify(sp.expand_log(ga - (g - f*sp.log(al)), force=True)) == 0

# 3. existence threshold: psi maps (1,oo) onto (-gamma, oo); critical point exists iff Lambda > e^-gamma
assert sp.simplify(sp.digamma(1) + sp.EulerGamma) == 0
assert sp.limit(sp.digamma(f/2+1), f, 0, dir='+') + sp.EulerGamma == 0
assert sp.limit(sp.digamma(f/2+1), f, sp.oo) == sp.oo
# first lattice step: Omega(2) > Omega(1) iff Lambda > L_1^+ = [Gamma(2)/Gamma(3/2)]^2 = 4/pi  (an average of psi over f in (1,2),
# not psi at f=1: the continuous slope g'(1) is positive already for Lambda > e^{psi(3/2)} = e^{2-gamma}/4)
assert sp.simplify(sp.digamma(sp.Rational(3, 2)) - (2 - sp.EulerGamma - 2*sp.log(2))) == 0
assert sp.simplify((sp.gamma(2)/sp.gamma(sp.Rational(3, 2)))**2 - 4/sp.pi) == 0

psi = mp.digamma; lg = mp.loggamma
def gval(fv, Lv): return (fv/2)*mp.log(Lv) - lg(fv/2 + 1)
def fstar(Lv):   # continuous critical point: psi(f/2+1) = ln Lambda
    y = mp.findroot(lambda y: psi(y) - mp.log(Lv), Lv + 1); return 2*y - 2
def step(mv, Lv): return gval(mv+1, Lv) - gval(mv, Lv)          # strictly decreasing in m
def Lminus(mv): return (mp.gamma(mv/2 + 1)/mp.gamma(mv/2 + mp.mpf(1)/2))**2
def Lplus(mv):  return (mp.gamma(mv/2 + mp.mpf(3)/2)/mp.gamma(mv/2 + 1))**2
def Mdisc(Lv, cap=200000):                                      # integer maximiser (bisection on the step function)
    if step(1, Lv) <= 0: return 1                               # invariant: step(lo) > 0 >= step(hi); lo = M-1
    lo, hi = 1, cap
    while hi - lo > 1:
        mid = int((lo + hi)//2)
        if step(mid, Lv) > 0: lo = mid
        else: hi = mid
    return lo + 1

thr = mp.exp(-mp.euler); thr_latt = 4/mp.pi
# below threshold: g strictly decreasing on f>0 and on the lattice, no critical point
grid = [10**(-6 + 0.05*i) for i in range(0, 161)]
for Lv in (0.1, 0.3, float(thr)*(1 - 1e-9)):
    assert all(float(d1.subs({f: a, Lam: Lv})) < 0 for a in grid) and step(1, Lv) < 0 and Mdisc(Lv) == 1
assert 0 < float(fstar(mp.mpf(float(thr))*(1 + 1e-6))) < 1          # just above: a critical point appears in (0,1)

# 4. quoted slices: old convention ln(pi Q), Q = 1, 4, 100  is Lambda = pi, 4 pi, 100 pi
rows = []
for Qv, Mexp in ((1, 5), (4, 24), (100, 627)):
    Lv = mp.mpf(Qv)*mp.pi; fs = fstar(Lv); M = Mdisc(Lv)
    assert M == Mexp and M-1 < fs < M+1 and Lminus(M) <= Lv <= Lplus(M) and step(M, Lv) <= 0 < step(M-1, Lv)
    rows.append((Qv, float(fs), M, float(Lminus(M)), float(Lplus(M))))
Lv = mp.pi
vals = {k: round(float(gval(k, Lv)), 3) for k in (4, 5, 6, 12)}
assert vals == {4: 1.596, 5: 1.661, 6: 1.642, 12: 0.289}             # FoP Sec. 3
Lv = 100*mp.pi
exp_below = float(gval(200, Lv) - gval(100, Lv)); col_above = float(gval(800, Lv) - gval(700, Lv))
assert round(exp_below, 2) == 72.23 and round(col_above, 2) == -8.88  # emergence Lemma C
assert abs(float(fstar(Lv)) - 627.32) < 5e-3

# 5. unit dependence: same physical Q, unit scaled by alpha -> Lambda/alpha^2 -> f* and the integer maximiser move
L0 = 100*mp.pi
for a in (2, mp.sqrt(10), 10):
    assert abs(float(fstar(L0/a**2)) - float(fstar(L0))) > 1 and Mdisc(L0/a**2) != Mdisc(L0)

# 6. lattice criterion and asymptotics
for mv in (1, 2, 3, 5, 24, 627, 1000):
    assert abs(Lplus(mv) - Lminus(mv+1)) < mp.mpf('1e-30')*Lplus(mv)   # contiguous intervals
    e = Lplus(mv)                                                     # at Lambda = L_m^+ = [Gamma(m/2+3/2)/Gamma(m/2+1)]^2: Omega(m+1) = Omega(m)
    assert abs(step(mv, e)) < mp.mpf('1e-25')*abs(gval(mv, e)) and step(mv, e*(1+mp.mpf('1e-12'))) > 0 > step(mv, e*(1-mp.mpf('1e-12')))
asym = []
for mv in (1000, 10000):
    dm = (Lminus(mv) - mv/2 - mp.mpf(1)/4)*16*mv; dp = (Lplus(mv) - mv/2 - mp.mpf(3)/4)*16*mv
    assert abs(dm - 1) < 3/mp.mpf(mv) and abs(dp - 1) < 4/mp.mpf(mv)   # L_m^- = m/2 + 1/4 + 1/(16m) + O(m^-2), L_m^+ = m/2 + 3/4 + 1/(16m) + O(m^-2)
    asym.append((mv, float(dm), float(dp)))
assert abs(Lplus(1000) - Lminus(1000) - mp.mpf(1)/2) < mp.mpf('1e-6')  # interval width -> 1/2

# 7. continuous asymptotics f* = 2 Lambda - 1 - 1/(12 Lambda) + O(Lambda^-3)
asym7 = []
for Lv in (mp.mpf(10), 100*mp.pi, mp.mpf(10)**3, mp.mpf(10)**5):
    err = float((fstar(Lv) - (2*Lv - 1 - 1/(12*Lv)))*Lv**3); assert abs(err) < 1; asym7.append((float(Lv), err))

# 8. f* within (M-1, M+1) on a log-spaced Lambda grid
for i in range(0, 90):
    Lv = mp.mpf('0.57')*mp.mpf('1.062')**i; fs = fstar(Lv); M = Mdisc(Lv)
    assert M-1 < fs < M+1

# 9. physically reachable lattice f = n N: the n-step g(m+n)-g(m) = (n/2) ln Lambda - ln[Gamma(m/2+n/2+1)/Gamma(m/2+1)] is strictly
#    decreasing in m, so the peak over the realized counts sits at f = nN iff Lambda in (Ln_-, Ln_+), with
#    Ln_- = [Gamma(Nn/2+1)/Gamma((N-1)n/2+1)]^{2/n},  Ln_+ = [Gamma((N+1)n/2+1)/Gamma(Nn/2+1)]^{2/n}   (n=1: L_m^-, L_m^+)
def Ln(Nv, n):
    a = mp.gamma((Nv-1)*n/2 + 1); b = mp.gamma(Nv*n/2 + 1); c = mp.gamma((Nv+1)*n/2 + 1)
    return (b/a)**(mp.mpf(2)/n), (c/b)**(mp.mpf(2)/n)
for mv in (1, 5, 24, 627):
    assert abs(Ln(mv, 1)[0] - Lminus(mv)) < mp.mpf('1e-30')*Lminus(mv) and abs(Ln(mv, 1)[1] - Lplus(mv)) < mp.mpf('1e-30')*Lplus(mv)
for n in (1, 2, 3, 4, 6):
    for Nv in (1, 2, 3, 5, 24, 209):
        lo, hi = Ln(Nv, n)
        for Lv in (lo*(1 + mp.mpf('1e-9')), mp.sqrt(lo*hi), hi*(1 - mp.mpf('1e-9'))):    # interior: unique maximiser = nN
            assert max(range(n, n*(Nv+3), n), key=lambda v: gval(v, Lv)) == n*Nv
        assert max(range(n, n*(Nv+3), n), key=lambda v: gval(v, hi)) in (n*Nv, n*(Nv+1))    # endpoints: tie with a neighbour
        if Nv > 1: assert max(range(n, n*(Nv+3), n), key=lambda v: gval(v, lo)) in (n*(Nv-1), n*Nv)
lattice_width = [(n, float(Ln(10**4, n)[1]/Ln(10**4, n)[0])**10000) for n in (1, 3)]      # (Ln_+/Ln_-)^N -> e
assert all(abs(v - mp.e) < mp.mpf('1e-3') for _, v in lattice_width)                      # relative width Lambda_+/Lambda_- ~ e^{1/N}

# 10. fixed-eps_f slice: Lambda = f eps_f/(2 eps0) grows with f; g ~ (f/2)(ln(eps_f/eps0) + 1) - (1/2) ln(pi f)
fv = 10**5; r = 2*mp.pi                                        # FoP: eps_f = 1 with eps0 = 1/(2 pi), i.e. ln(eps_f/eps0) = ln(2 pi eps_f)
approx = (fv/2)*(mp.log(r) + 1) - mp.log(mp.pi*fv)/2
assert abs(float(gval(fv, fv*r/2) - approx)) < 1e-4
assert all(gval(a+1, (a+1)*r/2) > gval(a, a*r/2) for a in (2, 10, 1000, 10**5))

print('Lambda = pi Q/p0^2 = E/(kB T0) = E/(2 eps0) is dimensionless; convention 2m=1,p0=1 <=> eps0=1/(2 pi)')
print('d1 = (ln Lambda - psi)/2, d2 = -psi_1/4 < 0 (psi_1 > 0 by series lower bound)')
print('existence threshold Lambda > e^-gamma =', round(float(thr), 6), '; lattice rise at f=1 iff Lambda > 4/pi =', round(float(thr_latt), 6))
print('Q, f*_continuous, M_integer, [L_m^-, L_m^+] =', rows)
print('FoP g(4,5,6,12) at Lambda=pi =', vals)
print('LemmaC expansion(200-100)=', round(exp_below, 4), ' collapse(800-700)=', round(col_above, 4))
print('unit rescale (2m=1,p0=1 -> alpha): f*(100pi), f*(100pi/alpha^2) =', round(float(fstar(L0)), 4), [(float(a), round(float(fstar(L0/a**2)), 4)) for a in (2, mp.sqrt(10), 10)])
print('16m(L_m^- - m/2 - 1/4), 16m(L_m^+ - m/2 - 3/4) -> 1:', asym)
print('Lambda^3 [f* - (2Lambda - 1 - 1/(12Lambda))] bounded:', asym7)
print('lattice f=nN: (Ln_+/Ln_-)^N -> e (relative width ~ e^{1/N}):', lattice_width)
print('Lambda_+/Lambda_- at nN = 5, 24, 627 (n=1):', [(k, float(Lminus(k)), float(Lplus(k)), float(Lminus(k)/mp.pi), float(Lplus(k)/mp.pi)) for k in (5, 24, 627)])
print('ALL CHECKS PASSED')
