"""Comprueba con SymPy los resultados numéricos de la guía de Matemáticas Aplicadas a las CC. SS. II."""
from sympy import *
x, y, z, t, a = symbols('x y z t a')
ok = 0
def chk(nombre, v, esperado, tol=5e-4):
    global ok
    v = N(v) if not isinstance(v, (Matrix, tuple, list)) else v
    bien = (v == esperado) if isinstance(v, (Matrix, tuple, list)) else abs(float(v) - float(esperado)) < tol
    print(('✓' if bien else '✗'), nombre, v, '' if bien else f'(esperado {esperado})'); ok += bien; return bien
Ph = lambda q: (1 + erf(q / sqrt(2))) / 2
# Tema 1
chk('t1 ventas', Matrix([[20, 50, 10], [15, 40, 25]]) * Matrix([2, Rational(1, 2), 3]), Matrix([95, 125]))
chk('t1 inversa', Matrix([[2, 1], [3, 2]]).inv(), Matrix([[2, -1], [-3, 2]]))
chk('t1 XA+I=C', (Matrix([[3, 1], [4, 3]]) - eye(2)) * Matrix([[2, 1], [3, 2]]).inv(), Matrix([[1, 0], [2, 0]]))
# Tema 2
chk('t2 gauss', tuple(solve([x + 2*y + z - 8, 2*x - y + z - 3, x + y - z], [x, y, z]).values()), (1, 2, 3))
chk('t2 cine', tuple(solve([x + y + z - 200, 8*x + 6*y + 4*z - 1240, x - y - z], [x, y, z]).values()), (100, 20, 80))
s = solve([x + y + z - 1, x + 2*y + z - 2, x + y + a*z - 2], [x, y, z])
chk('t2 parámetro', (simplify(s[x] + 1/(a - 1)), s[y], simplify(s[z] - 1/(a - 1))), (0, 1, 0))
# Tema 3
def vert(R, f):
    from itertools import combinations
    V = set()
    for (a1, b1, c1), (a2, b2, c2) in combinations(R, 2):
        sol = solve([a1*x + b1*y - c1, a2*x + b2*y - c2], [x, y], dict=True)
        if sol and all(r[0]*sol[0][x] + r[1]*sol[0][y] <= r[2] + 1e-9 for r in R): V.add((sol[0][x], sol[0][y]))
    return max(f(*v) for v in V), sorted(V)
R = [(1, 1, 10), (2, 1, 16), (1, 0, 7), (-1, 0, 0), (0, -1, 0)]
chk('t3 cooperativa', vert(R, lambda p, q: 3000*p + 2000*q)[0], 26000)
R = [(-1, -1, -6), (-1, -3, -12), (-1, 0, 0), (0, -1, 0)]
print('  pienso vértices', vert(R, lambda p, q: -(2*p + 3*q))); chk('t3 pienso', -vert(R, lambda p, q: -(2*p + 3*q))[0], 15)
# Tema 4
chk('t4 AH', limit((2*x + 1)/(x - 3), x, oo), 2)
chk('t4 a', solve(4 + a - 5, a)[0], 1)
chk('t4 coste', limit((2*x + 100)/x, x, oo), 2)
# Tema 5
f = x**3 - 6*x**2 + 9*x + 1
chk('t5 extremos', tuple((r, f.subs(x, r)) for r in solve(diff(f), x)), ((1, 5), (3, 1)))
B = -2*x**2 + 120*x - 1000
chk('t5 churrería', (solve(diff(B))[0], B.subs(x, 30), diff(B).subs(x, 20)), (30, 800, 40))
g = x**2 - 3*x; chk('t5 tangente', expand(g.subs(x, 2) + diff(g).subs(x, 2)*(x - 2) - (x - 4)), 0)
# Tema 6
chk('t6 área x²−4', integrate(-(x**2 - 4), (x, -2, 2)), Rational(32, 3))
chk('t6 entre curvas', integrate(x + 2 - x**2, (x, -1, 2)), Rational(9, 2))
# Tema 7
chk('t7 P(Ch|D)', Rational(70, 100), .7); chk('t7 P(D|Ch)', Rational(70, 120), .5833)
PD = .45*.02 + .35*.03 + .2*.05; chk('t7 P(D)', PD, .0295); chk('t7 Bayes', .2*.05/PD, .3390)
chk('t7 P(A∩B)', .4 + .5 - .7, .2); chk('t7 ninguno', 1 - .7, .3)
# Tema 8
chk('t8 P(X=2)', binomial(8, 2)*Rational(1, 4)**2*Rational(3, 4)**6, .3115)
chk('t8 P(X≥1)', 1 - Rational(3, 4)**8, .8999)
chk('t8 P(X<90)', Ph(-1), .1587); chk('t8 P(100<X<150) tabla', .8413 - (1 - .7486), .5899)
chk('t8 k', 120 + 1.645*30, 169.35)
# Tema 9
chk('t9 media', 1 - Ph(Rational(3, 2)), .0668); chk('t9 σ prop', sqrt(.4*.6/150), .04); chk('t9 prop', 1 - Ph(1.25), .1056)
chk('t9 estratos', [50*k/1000 for k in (200, 180, 160, 140, 320)], [10, 9, 8, 7, 16])
# Tema 10
chk('t10 E', 1.96*15/6, 4.9); chk('t10 E prop', 1.96*sqrt(.3*.7/400), .0449); chk('t10 n', ceiling((2.575*8/2)**2), 107)
# PAU ordinaria
A, Bm, C = Matrix([[2, -1], [1, 0]]), Matrix([[1, 0], [-1, 1]]), Matrix([[1, 2], [0, -1]])
chk('ord 1.1 C²', C**2, eye(2)); M = A + Bm + C**2; chk('ord 1.1 M', M, Matrix([[4, -1], [0, 2]]))
chk('ord 1.1 inv', (A - Bm).inv(), Matrix([[-1, 1], [-2, 1]])); chk('ord 1.1 X', (A - Bm).inv()*M, Matrix([[-4, 3], [-8, 4]]))
chk('ord 1.1 sistema', tuple(solve([3*x + 2*y - z - 3, x - y + 2*z - 4, 2*x + 3*y - z - 3], [x, y, z]).values()), (1, 1, 2))
chk('ord 1.1 det', Matrix([[3, 2, -1], [1, -1, 2], [2, 3, -1]]).det(), -10)
R = [(2, 1, 14), (1, 4, 16), (1, 2, 10), (-1, 0, 0), (0, -1, 0)]
print('  ord 1.2 vértices', vert(R, lambda p, q: 400*p + 500*q)); chk('ord 1.2', vert(R, lambda p, q: 400*p + 500*q)[0], 3400)
f = (x**2 + 3)/(1 - x)
chk('ord 2.1 oblicua', (limit(f/x, x, oo), limit(f + x, x, oo)), (-1, -1))
chk('ord 2.1 extremos', tuple((r, f.subs(x, r)) for r in solve(diff(f), x)), ((-1, 2), (3, -6)))
Nt = 20*t/(t + 1)**2
chk('ord 2.2', (solve(diff(Nt), t)[0], Nt.subs(t, 1), diff(Nt).subs(t, 2), Nt.subs(t, 3)), (1, 5, Rational(-20, 27), Rational(15, 4)))
chk('ord 3.1 área', integrate(2*x + 3 - x**2, (x, -1, 3)), Rational(32, 3))
chk('ord 3.2 área', integrate(exp(x/2)/2, (x, 0, 4)) - (exp(2) - 1), 0)
chk('ord 4.1 unión', (390 + 160)/1000 + .56 - .39, .72); chk('ord 4.1 cond', Rational(170, 450), .3778)
chk('ord 4.2 E', 1.96*12/8, 2.94); chk('ord 4.2 n', ceiling((2.33*12/4)**2), 49); chk('ord 4.2 c (tabla z=0,33)', 1 - Ph(.33), .3707)
# PAU extraordinaria
R = [(4, 1, 36), (1, 2, 20), (1, 1, 12), (-1, 0, 0), (0, -1, 0)]
print('  ext 1.2 vértices', vert(R, lambda p, q: 40*p + 20*q)); chk('ext 1.2', vert(R, lambda p, q: 40*p + 20*q)[0], 400)
B = -Rational(1, 10)*x**2 + 144*x - 50000
chk('ext 2.2', (B.subs(x, 750), diff(B).subs(x, 750), solve(diff(B))[0], B.subs(x, 720)), (1750, -6, 720, 1840))
chk('ext 3.1', integrate(-x**2 + 4*x, (x, 0, 4)), Rational(32, 3)); chk('ext 3.2', integrate(4 - x**2, (x, -1, 1)), Rational(22, 3))
chk('ext 4.1', (Rational(49, 100), Rational(13, 49), Rational(13, 51)), (Rational(49, 100), Rational(13, 49), Rational(13, 51)))
chk('ext 4.2 E', 1.96*2/10, .392); chk('ext 4.2 n', ceiling((2.575*2/.5)**2), 107); chk('ext 4.2 c', 1 - Ph(.4), .3446)
print(f'\n{ok} comprobaciones correctas')
