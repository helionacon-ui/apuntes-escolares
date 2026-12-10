from dib import *


def _t1():
    s = balanza(130, 40, 'legal', 'justo', 0, C3, 180)
    s += T(130, 180, '¿siempre coinciden?', MU, 13, 'middle', True)
    s += cadena(270, 40, [('Pensar', C2), ('Decidir', AC)], None, 100, 44, 20, 14) + T(380, 130, 'la ética pregunta:', MU, 13, 'middle', True) + T(380, 152, '¿qué debo hacer?', FG, 15, 'middle', True)
    return lienzo(520, 195, s, 'Legal y justo')


def _t2():
    s = cara(60, 70, 26, 'feliz', AM) + cara(130, 70, 26, 'triste', C2) + cara(200, 70, 26, 'serio', C5) + T(130, 130, 'todas las emociones valen', MU, 12, 'middle', True)
    s += caja(270, 30, 230, 130, 'Autoestima', ['conocerte', 'aceptarte', 'cuidarte', 'no compararte en redes'], C3, 12)
    return lienzo(520, 190, s, 'Emociones y autoestima')


def _t3():
    s = cadena(20, 40, [('miedo al|castigo', C5), ('lo que|dicen otros', C4), ('convicción|propia', C6)], None, 140, 56, 30, 13)
    s += T(260, 140, 'de cumplir normas por miedo a cumplirlas por convicción', FG, 13, 'middle', True)
    s += T(260, 168, 'teorías: consecuencias · deber · virtud', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Por qué cumplimos normas')


def _t4():
    s = movil(40, 40, 60, 110) + persona(170, 50, C4, 1) + T(130, 180, 'detrás hay una persona', MU, 12, 'middle', True)
    s += caja(260, 30, 240, 130, 'Antes de publicar', ['¿es verdad?', '¿es amable?', '¿es necesario?', '¿tengo permiso?'], C3, 12)
    return lienzo(520, 192, s, 'Ética digital')


def _t5():
    s = R(30, 30, 160, 130, MU, 'var(--surface,#fff)', 1, 4) + T(110, 60, 'Declaración', AC, 14, 'middle', True) + T(110, 80, 'Universal', AC, 14, 'middle', True) + T(110, 120, '1948', MU, 16, 'middle', True)
    s += caja(220, 30, 280, 130, 'Derechos', ['vida y libertad', 'igualdad y no discriminación', 'educación y salud', 'expresión'], C2, 12)
    return lienzo(520, 185, s, 'Derechos humanos')


def _t6():
    s = libro(40, 40, 140, 100, AC) + T(110, 160, 'Constitución 1978', AC, 13, 'middle', True)
    s += caja(220, 20, 280, 140, 'Democracia', ['votar', 'separación de poderes', 'respetar a la minoría', 'participar'], C4, 12)
    return lienzo(520, 180, s, 'Democracia y Constitución')


def _t7():
    s = balanza(130, 40, 'mujeres', 'hombres', 0, C3, 180) + T(130, 180, 'mismos derechos y oportunidades', C3, 13, 'middle', True)
    s += L(280, 100, 500, 100, FG, 2.4) + C(320, 100, 6, C5, C5) + T(320, 80, '1931', C5, 14, 'middle', True) + T(320, 124, 'voto femenino', MU, 12, 'middle', True)
    s += C(450, 100, 6, C6, C6) + T(450, 80, 'hoy', C6, 14, 'middle', True) + T(450, 124, 'brecha salarial', MU, 12, 'middle', True)
    return lienzo(520, 195, s, 'Igualdad')


def _t8():
    cols = [AC, C4, C6, C3, C2, C5]
    s = ''.join(persona(50 + k * 80, 40, c, 1, 'lado', pelo=FG if k % 2 else None) for k, c in enumerate(cols))
    s += T(260, 160, 'inclusión: que todos puedan participar', FG, 14, 'middle', True)
    return lienzo(520, 180, s, 'Diversidad e inclusión')


def _t9():
    s = cadena(20, 40, [('Calmarse', C2), ('Escuchar', C6), ('Hablar|en «yo»', AC), ('Acordar', C4)], None, 110, 56, 14, 12)
    s += T(260, 140, 'discutir no es malo; hacer daño sí', FG, 14, 'middle', True)
    s += T(260, 168, 'mediación: alguien neutral ayuda', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Resolver conflictos')


def _t10():
    s = monedas_pila(60, 70, 5) + flecha(110, 90, 170, 90, AM, 2.4, 'impuestos')
    s += caja(190, 30, 150, 120, 'Bien común', ['instituto', 'centro de salud', 'carreteras'], C6, 12)
    s += caja(360, 30, 140, 120, 'Justicia', ['ayudar más a', 'quien más', 'lo necesita'], C3, 12)
    return lienzo(520, 170, s, 'Justicia y bien común')


def _t11():
    s = globo(90, 100, 60) + termometro(180, 40, 110, .85, C5) + T(200, 170, '+1,2 °C', C5, 13, 'start', True)
    s += caja(280, 30, 220, 130, 'Actuar', ['menos emisiones', 'transporte público', 'cuidar el Mar Menor', 'pensar en el futuro'], C6, 12)
    return lienzo(520, 190, s, 'Emergencia climática')


def _t12():
    s = cadena(20, 40, [('¿Lo|necesito?', AC), ('¿Quién lo|fabricó?', C4), ('¿Cuánto|dura?', C6), ('Comprar|con cabeza', C2)], None, 110, 56, 14, 12)
    s += T(260, 140, '17 Objetivos de Desarrollo Sostenible (ODS)', FG, 14, 'middle', True)
    s += T(260, 168, 'respeto a los animales: no al maltrato', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Consumo responsable')


D = {
    1: ('Ética', _t1(), 'No todo lo legal es justo: la ética nos ayuda a pensar qué hacer.'),
    2: ('Identidad', _t2(), 'Conocer y aceptar tus emociones es el primer paso.'),
    3: ('Normas', _t3(), 'Cumplir una norma porque crees en ella es más sólido que por miedo.'),
    4: ('En la red', _t4(), 'Detrás de cada perfil hay una persona.'),
    5: ('Derechos humanos', _t5(), 'Tienes derechos solo por ser persona.'),
    6: ('Democracia', _t6(), 'Decidir entre todos y respetar a quien piensa distinto.'),
    7: ('Igualdad', _t7(), 'Mucho se ha conseguido; queda camino.'),
    8: ('Diversidad', _t8(), 'Cada persona es distinta y todas cuentan.'),
    9: ('Convivencia', _t9(), 'Escuchar es la mitad de la solución.'),
    10: ('Bien común', _t10(), 'Lo que pagamos entre todos vuelve en servicios para todos.'),
    11: ('Clima', _t11(), 'El planeta también es de quienes vendrán.'),
    12: ('Consumo', _t12(), 'Cada compra es también una decisión ética.'),
}
