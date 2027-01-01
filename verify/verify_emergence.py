# -*- coding: utf-8 -*-
import sympy as sp
n=sp.symbols('n',positive=True,integer=True)
f=sp.symbols('f',positive=True)
Q=sp.symbols('Q',positive=True)
# Clarification
assert sp.simplify(1**n)==1
# Lemma B: derivatives of ln Omega_p
lnOm=(f/2)*sp.log(sp.pi*Q)-sp.loggamma(f/2+1)
d1=sp.diff(lnOm,f); d2=sp.diff(lnOm,f,2)
exp_d1=sp.Rational(1,2)*(sp.log(sp.pi*Q)-sp.digamma(f/2+1))
exp_d2=-sp.Rational(1,4)*sp.polygamma(1,f/2+1)
assert sp.simplify(d1-exp_d1)==0
assert sp.simplify(d2-exp_d2)==0
# peak and trigamma positivity
Qv=100
peak=float(sp.nsolve(sp.digamma(f/2+1)-sp.log(sp.pi*Qv),f,600))
trig=float(sp.polygamma(1,peak/2+1))
assert trig>0
# Lemma C: sign of d1 below/above peak
lnOmN=lambda fv:(fv/2)*sp.log(sp.pi*Qv)-sp.loggamma(fv/2+1)
d1N=lambda fv:float(sp.Rational(1,2)*(sp.log(sp.pi*Qv)-sp.digamma(fv/2+1)))
assert d1N(100)>0 and d1N(800)<0
exp_below=float(lnOmN(200)-lnOmN(100)); col_above=float(lnOmN(800)-lnOmN(700))
assert exp_below>0 and col_above<0
d2peak=float(d2.subs({f:peak,Q:Qv}))
assert d2peak<0
print('tensor_dim_1D=1 cartesian_dim=n')
print('LemmaB d1,d2 match; trigamma_at_peak=',round(trig,6))
print('peak_f*=',round(peak,4))
print('LemmaC d1(100)>0,d1(800)<0; expansion=',round(exp_below,4),'collapse=',round(col_above,4))
print('second_deriv_at_peak=',round(d2peak,6))
print('ALL CHECKS PASSED')
