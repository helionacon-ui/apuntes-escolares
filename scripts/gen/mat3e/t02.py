from svgs import *
from ._fig import tabla


def figs():
    rows = [('Producto', 'aᵐ · aⁿ = aᵐ⁺ⁿ', AC), ('Cociente', 'aᵐ : aⁿ = aᵐ⁻ⁿ', C2), ('Potencia', '(aᵐ)ⁿ = aᵐ·ⁿ', C3),
            ('Exponente 0', 'a⁰ = 1  (a ≠ 0)', C6), ('Negativo', 'a⁻ⁿ = 1 / aⁿ', C4), ('Fracción', '(a/b)⁻ⁿ = (b/a)ⁿ', C5)]
    f1 = tabla(rows, x2=140, size=13, label='Propiedades de las potencias')
    rows2 = [('Distancia Tierra-Sol', '1,5 · 10⁸ km', AC), ('Habitantes de la Región', '≈ 1,6 · 10⁶', C2), ('Bacteria', '≈ 2 · 10⁻⁶ m', C3),
             ('Átomo de hidrógeno', '≈ 10⁻¹⁰ m', C4), ('Regla', 'a · 10ⁿ con 1 ≤ a < 10', MU)]
    f2 = tabla(rows2, x2=185, size=12.5, label='Notación científica')
    return [('Reglas de las potencias', f1, 'Todas salen de contar factores: a³·a² son 5 aes multiplicadas.'),
            ('Muy grande y muy pequeño', f2, 'El exponente indica cuántos lugares se mueve la coma.')]


T = dict(
    n=2, id='potencias', titulo='Potencias, raíces y notación científica', bloque='Números', saberes=['A2', 'A1'],
    objetivo='Operar con potencias de exponente entero, calcular raíces cuadradas y cúbicas sencillas, y escribir y operar números en notación científica.',
    flash=[
        r'\(a^m\cdot a^n=a^{m+n}\), \(a^m:a^n=a^{m-n}\), \((a^m)^n=a^{mn}\).',
        r'\(a^0=1\) y \(a^{-n}=\frac1{a^n}\): \(2^{-3}=\frac18\).',
        r'\(\sqrt{a}\) es el número que al cuadrado da \(a\); \(\sqrt[3]{a}\), al cubo.',
        r'Notación científica: \(a\cdot10^n\) con \(1\le a<10\).',
        r'Multiplicar: se multiplican las \(a\) y se suman exponentes.',
    ],
    cero=[
        'Una potencia es una multiplicación repetida: 2⁵ = 2·2·2·2·2 = 32.',
        'Una raíz deshace una potencia: √49 = 7 porque 7² = 49.',
        'La notación científica ahorra ceros: 3 000 000 = 3 · 10⁶.',
    ],
    fondo=[
        ('Potencias de exponente entero', r'''<p>Las reglas \(a^m\cdot a^n=a^{m+n}\) y \(a^m:a^n=a^{m-n}\) obligan a definir \(a^0=1\) y \(a^{-n}=\frac1{a^n}\). Así \(5^{-2}=\frac1{25}\) y \(\left(\frac23\right)^{-2}=\frac94\). Signos: \((-3)^2=9\) pero \(-3^2=-9\); una base negativa con exponente impar da resultado negativo: \((-2)^3=-8\).</p>'''),
        ('Raíces', r'''<p>\(\sqrt{144}=12\), \(\sqrt[3]{-27}=-3\). Los números negativos no tienen raíz cuadrada real. Si no es exacta, se aproxima: \(\sqrt{20}\approx4,47\) (entre 4 y 5 porque \(16<20<25\)). Producto: \(\sqrt{a\cdot b}=\sqrt a\cdot\sqrt b\), útil para extraer factores: \(\sqrt{50}=5\sqrt2\).</p>'''),
        ('Notación científica', r'''<p>Se escribe \(a\cdot10^n\) con una sola cifra no nula antes de la coma. \(0,00045=4,5\cdot10^{-4}\); \(23\,000\,000=2,3\cdot10^7\). Para multiplicar: \((3\cdot10^5)(4\cdot10^3)=12\cdot10^8=1,2\cdot10^9\). Para sumar, primero se igualan los exponentes. La luz tarda unos \(\frac{1,5\cdot10^8}{3\cdot10^5}=5\cdot10^2\) s (más de 8 minutos) en llegar del Sol.</p>
<div class="box trap"><b>Cuidado</b> \(\sqrt{a+b}\neq\sqrt a+\sqrt b\): \(\sqrt{9+16}=5\), no 7.</div>'''),
    ],
    reel='m3-t2-potencias', sim=('notacion', 'Notación científica', 'Escribe un número o mueve la coma: verás su notación científica, el orden de magnitud y una comparación con objetos reales.'),
    ejemplos=[
        dict(t='Potencias', enun=r'Simplifica \(\dfrac{2^5\cdot4^{-1}}{8^2}\).',
             sol=r'''<p>Todo en base 2: \(\frac{2^5\cdot2^{-2}}{2^6}=2^{5-2-6}=2^{-3}\).</p><p class="sol-ok">\(\frac18\).</p>'''),
        dict(t='Raíces', enun=r'Calcula \(\sqrt{81}-\sqrt[3]{64}+\sqrt{0,25}\).',
             sol=r'''<p>\(9-4+0,5\).</p><p class="sol-ok">5,5.</p>'''),
        dict(t='Notación científica', enun=r'El Mar Menor tiene unos 135 km² de superficie. Exprésalo en m² con notación científica.',
             sol=r'''<p>1 km² = \(10^6\) m²: \(135\cdot10^6=1,35\cdot10^8\).</p><p class="sol-ok">\(1,35\cdot10^8\) m².</p>'''),
    ],
    test=[
        dict(q=r'\(3^{-2}\) vale…', o=[
            (r'\(\frac19\)', True, r'\(\frac1{3^2}\).'),
            ('−9', False, 'El exponente negativo no da un número negativo.'),
            ('−6', False, 'No se multiplica base por exponente.'),
            (r'\(\frac16\)', False, 'No.')]),
        dict(q=r'\((-2)^3\cdot(-2)^2\) es…', o=[
            ('−32', True, r'\((-2)^5=-32\).'),
            ('32', False, 'Exponente impar con base negativa: negativo.'),
            ('64', False, 'Los exponentes se suman, no se multiplican.'),
            ('−64', False, 'Revisa: 3 + 2 = 5.')]),
        dict(q=r'0,000072 en notación científica:', o=[
            (r'\(7,2\cdot10^{-5}\)', True, 'La coma se mueve 5 lugares a la derecha.'),
            (r'\(72\cdot10^{-6}\)', False, '72 no está entre 1 y 10.'),
            (r'\(7,2\cdot10^{5}\)', False, 'Sería un número grande.'),
            (r'\(7,2\cdot10^{-4}\)', False, 'Cuenta los lugares.')]),
        dict(q=r'\((2\cdot10^4)\cdot(6\cdot10^{3})\) =', o=[
            (r'\(1,2\cdot10^8\)', True, r'\(12\cdot10^7=1,2\cdot10^8\).'),
            (r'\(12\cdot10^{12}\)', False, 'Los exponentes se suman.'),
            (r'\(1,2\cdot10^7\)', False, 'Al pasar 12 a 1,2 sube un exponente.'),
            (r'\(8\cdot10^7\)', False, 'Las mantisas se multiplican.')]),
    ],
    trucos=['Pasa todo a la misma base antes de operar.', 'Estima raíces entre dos cuadrados perfectos.', 'Comprueba que la mantisa esté entre 1 y 10.'],
    errores=[r'Escribir \(\sqrt{a+b}=\sqrt a+\sqrt b\).', r'Confundir \((-3)^2\) con \(-3^2\).', 'Multiplicar exponentes en un producto de potencias.'],
    videos=[('q3xf0Po_jGU', 'Propiedades de las potencias para la notación científica', 'Olga Cardenas')],
    mas=r'''<p>Busca en tu libro de Física o en una enciclopedia la masa de la Tierra y la de un grano de arena. Escríbelas en notación científica y calcula cuántos granos de arena «pesan» lo mismo que la Tierra.</p>''',
)
