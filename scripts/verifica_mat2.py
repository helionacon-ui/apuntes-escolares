"""Comprueba con SymPy todos los resultados numéricos de la guía de Matemáticas II
(temas y PAU de Murcia 2025). Uso: python3 scripts/verifica_mat2.py"""
from sympy import *
from sympy.stats import Binomial, Normal, P as Pr, density, cdf

x, y, z, k, m, t, l, mu_ = symbols('x y z k m t lambda mu', real=True)
ok = 0
def chk(nombre, cond):
    global ok
    assert cond, nombre
    ok += 1
def aprox(a, b, tol=5e-4):
    return abs(float(a) - float(b)) < tol

# ---------- Temas ----------
A = Matrix([[2, 1], [1, 3]]); B = Matrix([[1, 0], [2, 1]])
chk('T1 AB', A * B == Matrix([[4, 1], [7, 3]])); chk('T1 BA', B * A == Matrix([[2, 1], [5, 5]]))
pre = Matrix([[1.5, 2.5, 3.5]]); ven = Matrix([[30, 50], [45, 60], [20, 35]])
chk('T1 heladería', pre * ven == Matrix([[227.5, 347.5]]))
chk('T2 det', Matrix([[1, 2, 0], [3, -1, 2], [1, 0, 4]]).det() == -24)
M = Matrix([[1, 0, 1], [0, 1, 1], [1, 1, 0]]); chk('T2 inversa', M.inv() == Rational(1, 2) * Matrix([[1, -1, 1], [-1, 1, 1], [1, 1, -1]]))
chk('T3 Gauss', solve([x + y + z - 6, 2*x - y + z - 3, x + 2*y - z - 2], [x, y, z]) == {x: 1, y: 2, z: 3})
chk('T3 frutas', solve([2*x + y + z - 7, x + 2*z - 6, x + y + z - 5], [x, y, z]) == {x: 2, y: 1, z: 2})
Ak = Matrix([[1, 1, k], [1, k, 1], [k, 1, 1]])
chk('T3 det param', factor(Ak.det()) == factor(-(k - 1)**2 * (k + 2)))
s = solve([x + y + k*z - 1, x + k*y + z - 1, k*x + y + z - 1], [x, y, z]); chk('T3 SCD', simplify(s[x] - 1/(k + 2)) == 0)
chk('T3 k=-2 SI', Ak.subs(k, -2).rank() == 2 and Ak.subs(k, -2).row_join(Matrix([1, 1, 1])).rank() == 3)
# T4 (vectores del ejemplo): comprobación genérica de fórmulas con el simulador
u = Matrix([2, 1, 0]); v = Matrix([0, 1, 2])
chk('T4 sim', u.cross(v) == Matrix([2, -4, 2]))
# T8 huerto
Aa = x * (60 - 2*x); chk('T8 huerto', solve(diff(Aa, x), x) == [15] and Aa.subs(x, 15) == 450)
chk('T8 tangente', diff(x**3 - 3*x, x).subs(x, 1) == 0)
# T7
chk('T7 lim', limit((1 - cos(x)) / x**2, x, 0) == Rational(1, 2))
chk('T7 Bolzano', aprox(nsolve(x**3 + x - 1, x, 0.7), 0.6823))
# T9
chk('T9 partes', simplify(diff(exp(x)*(x - 1), x) - x*exp(x)) == 0)
F = Rational(7, 3)*log(x - 2) - Rational(4, 3)*log(x + 1); chk('T9 racional', simplify(diff(F, x) - (x + 5)/(x**2 - x - 2)) == 0)
# T10
chk('T10 área', integrate(2*x - x**2, (x, 0, 2)) == Rational(4, 3))
# T11
chk('T11 total', Rational(5, 10)*Rational(1, 10) + Rational(3, 10)*Rational(2, 10) + Rational(2, 10)*Rational(4, 10) == Rational(19, 100))
chk('T11 Bayes', aprox(Rational(8, 100) / Rational(19, 100), 0.4211))
chk('T11 urna', Rational(4, 10)*Rational(3, 9) == Rational(2, 15) and 2*Rational(4, 10)*Rational(6, 9) == Rational(8, 15))
# T12
X = Binomial('X', 10, Rational(3, 10))
chk('T12 P(X=2)', aprox(Pr(Eq(X, 2)), 0.2335)); chk('T12 P(X>=1)', aprox(Pr(X >= 1), 0.9718))
Zs = Normal('Z', 170, 8); chk('T12 normal', aprox(Pr(Zs > 180), 0.1056))
X = Binomial('X', 100, Rational(4, 10)); chk('T12 exacta', aprox(Pr(X <= 45), 0.8689))

# ---------- PAU 2025 ordinaria ----------
s = solve([x - m*y, y - 2*z, x + y + m*z - 600], [x, y, z])
chk('1A', simplify(s[x] - 1200*m/(3*m + 2)) == 0 and [s[v].subs(m, 2) for v in (x, y, z)] == [300, 150, 75])
chk('1A det', factor(Matrix([[1, -m, 0], [0, 1, -2], [1, 1, m]]).det()) == 3*m + 2)
C = Matrix([[5, 0], [5, 0]]); Xs = A.T.inv() * C * B.inv(); chk('1B', Xs == Matrix([[2, 0], [1, 0]]))
chk('1B inv', A.inv() == Matrix([[Rational(3, 5), Rational(-1, 5)], [Rational(-1, 5), Rational(2, 5)]]) and B.inv() == Matrix([[1, 0], [-2, 1]]))
f = x*sqrt(98 - x**2)/2; chk('2A', [r for r in solve(diff(f, x), x) if r > 0] == [7] and f.subs(x, 7) == Rational(49, 2))
Fp = x*log((x + 1)/x) + log(x + 1); chk('2B prim', simplify(diff(Fp, x) - log((x + 1)/x)) == 0)
chk('2B área', simplify(integrate(log((x + 1)/x), (x, 1, 2)) - log(Rational(27, 16))) == 0)
P0 = Matrix([1, 5, 0]); u = Matrix([0, 1, 1]); Q0 = Matrix([7, -5, 7]); v = Matrix([3, 1, 0])
dd = Matrix.hstack(u, v, Q0 - P0).det(); chk('3A cruzan', dd != 0)
w = u.cross(v); chk('3A dist', simplify(abs(dd) / w.norm() - 3*sqrt(19)) == 0)
Rr = P0 + l*u; Ss = Q0 + mu_*v; sol = solve([(Ss - Rr).dot(u), (Ss - Rr).dot(v)], [l, mu_])
chk('3A perp', Rr.subs(sol) == Matrix([1, 3, -2]) and (Ss - Rr).subs(sol) == Matrix([3, -9, 9]))
chk('3B recta', solve([x - y + z, x + y - z - 2], [x, y]) == {x: 1, y: z + 1})
n1 = Matrix([1, -1, 1]); Pp = Matrix([1, 2, 3]); tt = -(n1.dot(Pp)) / n1.dot(n1); chk('3B proy', Pp + tt*n1 == Matrix([Rational(1, 3), Rational(8, 3), Rational(7, 3)]))
chk('3B paralela', n1.dot(Matrix([0, 1, 1])) == 0 and Matrix([1, 1, -1]).dot(Matrix([0, 1, 1])) == 0)
pR = Rational(2, 5)*Rational(7, 10) + Rational(3, 5)*Rational(6, 10)
chk('4A c', 1 - pR == Rational(9, 25)); chk('4A d', Rational(2, 5)*Rational(7, 10) / pR == Rational(7, 16))
G = Binomial('G', 10, Rational(98, 100)); chk('4B a', aprox(Pr(Eq(G, 9)), 0.1667) and aprox(sqrt(10*0.98*0.02), 0.4427))
D = Binomial('D', 2000, Rational(2, 100)); sg = sqrt(2000*0.02*0.98)
chk('4B b exacta', aprox(Pr(D <= 49), 0.9317, 1e-3)); chk('4B b normal', aprox(0.5*(1 + erf((49.5 - 40)/sg/sqrt(2))), 0.9354, 1e-3))

# ---------- PAU 2025 extraordinaria ----------
Ak = Matrix([[1, 1, 1], [2, 2, k], [1, k, 3]]); chk('E1A det', factor(Ak.det()) in (factor(-(k - 2)*(k - 1)), factor((k - 2)*(1 - k))))
s = solve([x + y + z - 1, 2*x + 2*y + k*z - 2, x + k*y + 3*z], [x, y, z])
chk('E1A SCD', simplify(s[x] - k/(k - 1)) == 0 and simplify(s[y] + 1/(k - 1)) == 0 and s[z] == 0)
s2 = solve([x + y + z - 1, 2*x + 2*y + 2*z - 2, x + 2*y + 3*z], [x, y]); chk('E1A SCI', s2 == {x: z + 2, y: -2*z - 1})
chk('E1A SI', Ak.subs(k, 1).rank() == 2 and Ak.subs(k, 1).row_join(Matrix([1, 2, 0])).rank() == 3)
chk('E2A a', limit(1/x - 1/sin(x), x, 0, '+') == 0); chk('E2A c', limit(x*(exp(1/x) - 1), x, oo) == 1)
Ft = tan(x)**2/2 + log(cos(x)); chk('E2B prim', simplify(diff(Ft, x) - tan(x)**3) == 0)
chk('E2B área', simplify(integrate(tan(x)**3, (x, 0, pi/4)) - (1 - log(2))/2) == 0)
# 3A: r = intersección de los dos planos; dirección y punto
dr = Matrix([1, 1, 1]).cross(Matrix([1, -2, 1])); chk('E3A dir', dr == Matrix([3, 0, -3]))
a_, b_ = symbols('a b'); Pr0 = Matrix([Rational(2, 3), Rational(1, 3), 0])
chk('E3A contiene', solve([Matrix([2, 1, a_]).dot(dr), 2*Pr0[0] + Pr0[1] - b_], [a_, b_]) == {a_: 2, b_: Rational(5, 3)})
rr = Pr0 + t*dr; tt = solve(2*rr[0] + rr[1] - 7, t)[0]; chk('E3A punto', rr.subs(t, tt) == Matrix([Rational(10, 3), Rational(1, 3), Rational(-8, 3)]))
n = Matrix([1, 1, 3]); Ph = Matrix([1, 2, 1]); tt = -n.dot(Ph)/n.dot(n); Mh = Ph + tt*n
chk('E3B punto', Mh == Matrix([Rational(5, 11), Rational(16, 11), Rational(-7, 11)])); chk('E3B dist', simplify((Mh - Ph).norm() - 6/sqrt(11)) == 0)
pg = Rational(240*40 + 180*50 + 80*90, 100) / 500; chk('E4A a', pg == Rational(129, 250)); chk('E4A c', Rational(72, 500) / pg == Rational(12, 43))
Xp = Binomial('X', 280, Rational(95, 100)); s4 = sqrt(280*0.95*0.05); chk('E4B sigma', aprox(s4, 3.6469))
pex = Pr(Xp >= 261); print('E4B b exacta', N(pex, 6), ' c', N(1 - pex, 6), ' d', N(Pr(Eq(Xp, 260)), 6))
z1 = (260.5 - 266)/s4; print('E4B b normal z', round(z1, 4), N(1 - (0.5*(1 + erf(z1/sqrt(2)))), 6))
print('Todo correcto:', ok, 'comprobaciones')
