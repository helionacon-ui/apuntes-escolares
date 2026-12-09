"""Comprueba con SymPy los resultados numéricos de la guía de Química (2.º Bachillerato)."""
from sympy import *
ok = tot = 0
h, c, eV, NA, R, Ra, F = 6.626e-34, 2.998e8, 1.602e-19, 6.022e23, 8.314, 0.082, 96485
x = symbols('x', positive=True)
def chk(n, v, esp, rel=6e-3):
    global ok, tot
    v = float(N(v)); b = abs(v - esp) <= rel*abs(esp) + 1e-30; tot += 1; ok += b
    print('✓' if b else '✗', n, f'{v:.5g}', '' if b else f'(esperado {esp})')
def raiz(expr, guess): return nsolve(expr, x, guess)
# T1
dE = 13.6*(1/4 - 1/9); chk('t1 ΔE 3→2 (eV)', dE, 1.889); chk('t1 λ Hα (nm), constantes redondeadas', 6.63e-34*3e8/(1.889*1.6e-19)*1e9, 658)
# T4
dHc = 4*-393.5 + 5*-285.8 - (-125.6); chk('t4 ΔHc butano', dHc, -2877.4); n = 12500/58.12; chk('t4 mol bombona', n, 215.1); chk('t4 energía', -dHc*n, 6.19e5)
chk('t4 ΔHf CO', -393.5 - (-283.0), -110.5)
# T5
chk('t5 ΔG CaCO3', 178.3 - 298*0.1605, 130.5); chk('t5 T CaCO3', 178.3/0.1605, 1111)
# T6
chk('t6 k', 2.5e-5/(0.01**2*0.01), 25); chk('t6 Arrhenius', exp(50000/R*(1/298 - 1/308)), 1.93); chk('t6 t½', log(2)/0.0231, 30, 1e-2)
# T7
chk('t7 x HI', raiz((2*x)**2/(1 - x)**2 - 50, 0.7), 0.780, 1e-2); chk('t7 α PCl5', raiz(x**2/(1 - x) - 0.042, 0.2), 0.185); chk('t7 Kp', 0.042*Ra*523, 1.80)
# T8
chk('t8 s AgCl', sqrt(1.8e-10), 1.34e-5); chk('t8 g/L', sqrt(1.8e-10)*143.3, 1.92e-3); chk('t8 s CaF2', (3.9e-11/4)**Rational(1, 3), 2.14e-4); chk('t8 ion común', 1.8e-10/0.1, 1.8e-9); chk('t8 Q PbI2', 2e-3*(4e-3)**2, 3.2e-8)
# T9
xf = raiz(x**2/(0.1 - x) - 1.8e-4, 0.004); chk('t9 pH fórmico', -log(xf, 10), 2.38); chk('t9 α fórmico', xf/0.1, 0.0415, 1e-2)
chk('t9 pH NH3', 14 + log(raiz(x**2/(0.05 - x) - 1.8e-5, 0.001), 10), 10.97); chk('t9 pH acetato', 14 + log(sqrt(1e-14/1.8e-5*0.1), 10), 8.87)
# T10
chk('t10 [Fe2+]', 15e-3*0.02*5/20e-3, 0.075)
# T11
chk('t11 ΔG Daniell', -2*F*1.10/1000, -212.3); chk('t11 masa Cu', 2*3600*63.55/(2*F), 2.37)
# PAU
chk('pau NaHCO3 V HCl (mL)', 2/84.01/0.1*1000, 238); chk('pau V CO2', 2/84.01*Ra*310, 0.605)
hf = 10**-2.53; chk('pau Ka fórmico', hf**2/(0.05 - hf), 1.85e-4); chk('pau α fórmico', hf/0.05, 0.059, 1e-2)
chk('pau Winkler mg/L', 6.5e-3*0.01/4*32e3*10, 5.2)
chk('pau k cinética', 5e-4/(0.1**2*0.1), 0.5)
chk('pau ΔH pirita', 2*-824.2 + 8*-296.8 - 4*-178.2, -3310); chk('pau SO2 kg', 800e3/119.98*2*64.06/1000, 854)
chk('pau s PbS', sqrt(8e-28), 2.83e-14)
nb = 1000/58.12; chk('pau O2 L', nb*6.5*22.4, 2505); chk('pau aire m3', nb*6.5*22.4/0.21/1000, 11.9, 1e-2)
chk('pau ΔG Al-Cu', -6*F*2.00/1000, -1158)
xb = raiz(x**2/(0.02 - x) - 6.3e-5, 0.001); chk('pau pH benzoico', -log(xb, 10), 2.96); chk('pau α benzoico', xb/0.02, 0.055, 1e-2)
xn = raiz(4*x**2/(0.1 - x) - 4.6e-3, 0.01); chk('pau α N2O4', xn/0.1, 0.102, 1e-2); chk('pau [NO2]', 2*xn, 0.0203, 1e-2)
print(f'\n{ok}/{tot} comprobaciones correctas')
