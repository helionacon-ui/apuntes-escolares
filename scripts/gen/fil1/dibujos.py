from dib import *


def _t1():
    s = persona(50, 40, AC, 1.1) + bocadillo(95, 15, 170, 54, '¿Por qué hay algo?', AC, 13)
    s += cadena(110, 140, [('mito', C5), ('logos', C2)], None, 80, 44, 30, 14)
    s += caja(320, 20, 180, 170, 'Preguntas', ['¿qué es la realidad?', '¿qué puedo saber?', '¿qué debo hacer?', '¿qué es el ser', 'humano?'], C3, 12)
    return lienzo(520, 210, s, 'Del mito al logos')


def _t2():
    s = caja(20, 20, 220, 120, 'Argumento', ['Todos los humanos son mortales.', 'Sócrates es humano.', '———————', 'Sócrates es mortal.'], C2, 12)
    s += caja(270, 20, 230, 120, 'Conectivas', ['¬ no    ∧ y    ∨ o', '→ si…, entonces', '↔ si y solo si'], C4, 13)
    s += T(260, 180, 'válido: si las premisas son verdad, la conclusión también', C6, 13, 'middle', True)
    return lienzo(520, 200, s, 'Lógica')


def _t3():
    s = caja(20, 30, 200, 120, 'Racionalismo', ['la razón', 'Descartes'], C2, 13) + caja(300, 30, 200, 120, 'Empirismo', ['la experiencia', 'Hume'], C5, 13)
    s += flecha(225, 90, 295, 90, AC, 2.4) + flecha(295, 110, 225, 110, AC, 2.4)
    s += T(260, 180, 'Kant: conceptos + experiencia', AC, 14, 'middle', True)
    return lienzo(520, 200, s, '¿De dónde viene el conocimiento?')


def _t4():
    s = cadena(20, 40, ['observar', 'hipótesis', 'experimento', 'teoría'], None, 100, 46, 28, 13)
    s += P('M466 88L466 112L70 112L70 92', MU, 2, flecha=True) + T(270, 130, 'si la prueba falla, se revisa', MU, 12, 'middle', True)
    s += T(260, 175, 'Popper: una teoría científica se puede refutar', C4, 13, 'middle', True)
    return lienzo(520, 200, s, 'El método científico')


def _t5():
    s = caja(20, 30, 220, 150, 'Platón', ['mundo de las ideas', '(eterno, verdadero)', '———', 'mundo sensible', '(cambia, copia)'], C3, 12)
    s += caja(280, 30, 220, 150, 'Aristóteles', ['la forma está en', 'las cosas', 'sustancia = materia', '+ forma'], C6, 12)
    return lienzo(520, 200, s, '¿Qué es lo real?')


def _t6():
    s = persona(80, 60, AC, 1.3) + T(80, 200, 'animal racional', AC, 13, 'middle', True)
    s += caja(170, 20, 160, 160, 'Naturaleza', ['genes', 'cuerpo', 'evolución'], C6, 13) + caja(340, 20, 160, 160, 'Cultura', ['lenguaje', 'normas', 'técnica'], C5, 13)
    return lienzo(520, 210, s, 'El ser humano')


def _t7():
    s = ordenador(40, 40, 140, 90, C2) + T(110, 160, 'IA: ¿piensa o calcula?', C2, 13, 'middle', True)
    s += caja(230, 20, 270, 160, 'Lenguaje y mente', ['signo = significante', '+ significado', 'test de Turing', 'habitación china (Searle)'], C3, 12)
    return lienzo(520, 200, s, 'Mente y máquinas')


def _t8():
    s = caja(20, 20, 150, 150, 'Virtud', ['Aristóteles:', 'término medio', 'felicidad'], C6, 12)
    s += caja(185, 20, 150, 150, 'Deber', ['Kant:', 'actúa como si', 'fuera ley universal'], C2, 12)
    s += caja(350, 20, 150, 150, 'Consecuencias', ['utilitarismo:', 'el mayor bien para', 'el mayor número'], C5, 12)
    return lienzo(520, 190, s, 'Tres éticas')


def _t9():
    s = balanza(140, 60, 'libertad', 'daño', 0, MU, 180)
    s += caja(280, 20, 220, 160, 'Ética aplicada', ['bioética', 'animales y medio ambiente', 'tecnología y datos', 'deporte y juego limpio'], C3, 12)
    return lienzo(520, 200, s, 'Pensar casos reales')


def _t10():
    s = cadena(20, 40, [('Hobbes|pacto', C4), ('Locke|derechos', C2), ('Rousseau|voluntad general', C6)], None, 140, 56, 30, 12)
    s += T(260, 150, 'contrato social: el poder viene del acuerdo de la ciudadanía', AC, 13, 'middle', True)
    s += T(260, 175, 'Montesquieu: separación de poderes', C5, 13, 'middle', True)
    return lienzo(520, 200, s, 'Filosofía política')


def _t11():
    s = balanza(130, 60, 'iguales', 'diferentes', 0, MU, 180)
    s += caja(280, 20, 220, 160, 'Justicia', ['Rawls: velo de ignorancia', 'derechos humanos (1948)', 'igualdad de oportunidades'], C3, 12)
    return lienzo(520, 200, s, 'Justicia')


def _t12():
    s = marco(30, 30, 150, 110, AM) + sol(105, 85, 22, AM) + T(105, 165, '¿qué es bello?', AM, 13, 'middle', True)
    s += caja(220, 20, 280, 160, 'Estética', ['belleza y gusto', 'Kant: belleza sin interés', 'arte como imitación', 'o como expresión'], C3, 12)
    return lienzo(520, 200, s, 'Estética')


D = {1: ('Filosofar', _t1(), 'La filosofía nace al buscar explicaciones racionales.'),
     2: ('Lógica', _t2(), 'Un argumento válido conserva la verdad de las premisas.'),
     3: ('Conocimiento', _t3(), 'Razón y experiencia: Kant une las dos.'),
     4: ('Ciencia', _t4(), 'La ciencia avanza poniendo a prueba sus teorías.'),
     5: ('Metafísica', _t5(), 'Platón y Aristóteles responden distinto a qué es lo real.'),
     6: ('Ser humano', _t6(), 'Somos naturaleza y cultura a la vez.'),
     7: ('Lenguaje y mente', _t7(), '¿Puede pensar una máquina?'),
     8: ('Ética', _t8(), 'Tres formas de decidir qué está bien.'),
     9: ('Ética aplicada', _t9(), 'Se ponderan valores en casos concretos.'),
     10: ('Política', _t10(), 'El poder legítimo nace de un pacto.'),
     11: ('Justicia', _t11(), 'Tratar igual lo igual, y atender lo diferente.'),
     12: ('Estética', _t12(), 'La estética piensa la belleza y el arte.')}
