"""Comprueba con SymPy los resultados numéricos de la guía de Física (2.º Bachillerato)."""
from sympy import *
ok = tot = 0
G, MT, RT, k, mu0, e, h, c, me, mp = 6.67e-11, 6e24, 6.4e6, 9e9, 4*pi*1e-7, 1.6e-19, 6.63e-34, 3e8, 9.1e-31, 1.67e-27
def chk(n, v, esp, rel=6e-3):
    global ok, tot
    v = float(N(v)); b = abs(v - esp) <= rel*abs(esp) + 1e-30; tot += 1; ok += b
    print('✓' if b else '✗', n, f'{v:.5g}', '' if b else f'(esperado {esp})')
# T1
chk('t1 F Tierra-Luna', G*MT*7.35e22/3.84e8**2, 1.99e20)
chk('t1 g EEI', G*MT/6.8e6**2, 8.65)
chk('t1 nulo', 3.84e8/(1 + sqrt(7.35e22/MT)), 3.46e8)
chk('t1 Marte', 1.52**1.5, 1.87)
# T2
chk('t2 escape', sqrt(2*G*MT/RT), 1.12e4)
r = 6.8e6; v = sqrt(G*MT/r); chk('t2 v', v, 7.67e3); chk('t2 T', 2*pi*r/v, 5.57e3); chk('t2 E', -G*MT*1000/(2*r), -2.94e10)
rg = (G*MT*86400**2/(4*pi**2))**Rational(1, 3); chk('t2 geo r', rg, 4.23e7); chk('t2 geo h', rg - RT, 3.59e7, 1e-2)
# T3
chk('t3 E dipolo', 2*k*2e-6/4, 9000); chk('t3 W', 1e-6*k*5e-6/3, 0.015); chk('t3 v e', sqrt(2*e*100/me), 5.93e6)
# T4
chk('t4 hilo', mu0*10/(2*pi*0.05), 4e-5); chk('t4 r', mp*1e6/(e*0.1), 0.104); chk('t4 T', 2*pi*mp/(e*0.1), 6.56e-7); chk('t4 F/L', mu0*10*5/(2*pi*0.1), 1e-4)
# T5
chk('t5 fem', 100*0.5*0.01/0.1, 5); chk('t5 alternador', 50*0.4*0.02*100*pi, 125.7); chk('t5 trafo', 230*50/1000, 11.5); chk('t5 test', 0.0009*0.75, 6.75e-4)
# T6
chk('t6 w', sqrt(200/0.5), 20); chk('t6 T', 2*pi/20, 0.314); chk('t6 E', 0.5*200*0.01, 1); chk('t6 v', 20*sqrt(0.01 - 0.0025), 1.73); chk('t6 péndulo', 2*pi*sqrt(1/9.8), 2.01)
# T7
chk('t7 vmax', 0.05*10*pi, 1.57); I = 10/(4*pi*400); chk('t7 I', I, 1.99e-3); chk('t7 dB', 10*log(I/1e-12, 10), 93.0); chk('t7 desfase', 2*pi*0.17/0.68, float(pi/2)); chk('t7 -6dB', 10*log(4, 10), 6.02)
# T8
chk('t8 snell', asin(sin(pi/6)/1.33)*180/pi, 22.1); chk('t8 límite', asin(1/1.33)*180/pi, 48.8); chk('t8 v diamante', c*sin(25*pi/180), 1.27e8)
# T9
sp = 1/(Rational(1, 10) + Rational(1, -30)); chk("t9 s'", sp, 15); chk('t9 A', sp/-30, -0.5)
sp = 1/(-4 + 1/(-0.5)); chk("t9 miope s'", sp, -0.1667); chk('t9 miope A', sp/-0.5, 0.333)
sp = 1/(Rational(-1, 20) + Rational(1, 60)); chk("t9 espejo s'", sp, -30)
# T10
g = 1/sqrt(1 - 0.99**2); chk('t10 γ', g, 7.09); chk('t10 t', g*2.2, 15.6); chk('t10 d', 0.99*c*g*2.2e-6, 4630)
chk('t10 L', 100*sqrt(1 - 0.64), 60); chk('t10 Ec', 0.25*mp*c**2, 3.76e-11); chk('t10 clásica', 0.5*mp*(0.6*c)**2, 2.71e-11)
# T11
Ef = h*c/5e-7; chk('t11 E', Ef, 3.98e-19); chk('t11 eV', Ef/e, 2.49)
Ef = h*c/4e-7/e; chk('t11 Na hf', Ef, 3.11); chk('t11 Ec', Ef - 2.3, 0.808); chk('t11 v', sqrt(2*(Ef - 2.3)*e/me), 5.33e5); chk('t11 λ0', h*c/(2.3*e)*1e9, 540.5)
chk('t11 De Broglie', h/(me*1e6), 7.29e-10)
# T12
dm = 2*1.00728 + 2*1.00866 - 4.00151; chk('t12 Δm', dm, 0.03037); chk('t12 E', dm*931.5, 28.29); chk('t12 E/A', dm*931.5/4, 7.07)
chk('t12 I-131', 100*Rational(1, 8), 12.5); chk('t12 λ', log(2)/8, 0.0866); chk('t12 fisión', 6.022e23/235*200*1.602e-13, 8.21e10)
# PAU ordinaria
chk('ord 1A T', 2*pi*sqrt(7.8e11**3/(G*2e30))/(365.25*86400), 11.9)
chk('ord 1B a', 2e30/MT*1.5e9/1.515e11, 3300); chk('ord 1B b', 1.5e11/(1 + sqrt(2e30/MT)), 2.6e8, 2e-2)
I = 2.5e21*e/2e-3; chk('ord 2B I', I, 2e5); chk('ord 2B B', mu0*I/(2*pi*5), 8e-3)
chk('ord 3A E', 0.5*1e8*0.01, 5e5)
vp = 1/4.2e-9; g = 1/sqrt(1 - (vp/c)**2); chk('ord 4A γ', g, 1.644); chk('ord 4A λ', h/(g*mp*vp), 1.01e-15, 1e-2); chk('ord 4A Ec', (g - 1)*mp*c**2, 9.68e-11); chk('ord 4A t0', 4.2e-9/g, 2.56e-9)
chk('ord 4B E', (3.344 + 5.012 - 6.645 - 1.675)*1e-27*c**2, 3.24e-12); chk('ord 4B MeV', 3.24e-12/1.602e-13, 20.2, 1e-2)
# PAU extraordinaria
ve = sqrt(2*G*7.3e22/1.74e6); chk('ext 1A ve', ve, 2366); chk('ext 1A v∞', sqrt(3)*ve, 4098)
chk('ext 1A Ep', -3*G*(1.6e30)**2/(200*1.5e11), -1.71e37)
chk('ext 1B T', 2*pi*sqrt(6.6e6**3/(G*MT)), 5330); chk('ext 1B W', G*MT*1.5e5*(1/6.55e6 - 1/6.4e6), -2.15e11)
x = symbols('x', positive=True); xs = [s for s in solve(2/x**2 - 3/(2 - x)**2, x) if s < 2][0]; chk('ext 2A x', xs, 0.90, 1e-2)
chk('ext 2B r', me*2e6/(e*5e-3), 2.28e-3)
chk('ext 3A dB', 10*log(2.83/(4*pi*225)/1e-12, 10), 90.0)
sp = 1/(-6 + 1/(-0.4)); chk("ext 3B s'", sp, -0.118, 1e-2); chk('ext 3B A', sp/-0.4, 0.294)
Ec = h*c/238e-9 - 4.2*e; chk('ext 4A Ec', Ec, 1.64e-19); chk('ext 4A v', sqrt(2*Ec/me), 6.0e5)
chk('ext 4B I-123', 14*log(2)/log(10/4.79), 13.2); chk('ext 4B Tc', 6*log(2)/log(2), 6); chk('ext 4B t', 6*log(16, 2), 24)
print(f'\n{ok}/{tot} comprobaciones correctas')
