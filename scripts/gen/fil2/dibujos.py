from dib import *
from fil1.dibujos import D as F1


def _t2():
    s = R(20, 30, 240, 160, MU, GR, .15, 8, 2) + T(140, 50, 'la caverna', MU, 13, 'middle', True)
    for k in range(3):
        s += persona(60 + k * 30, 120, MU, .7)
    s += C(230, 80, 14, AM, AM, .6) + T(230, 110, 'fuego', AM, 11, 'middle')
    s += flecha(255, 140, 300, 60, AM, 2.4) + sol(330, 45, 18, AM)
    s += caja(360, 80, 140, 110, 'Platón', ['sombras: opinión', 'sol: Idea de Bien', 'saber = salir'], C3, 11)
    return lienzo(520, 210, s, 'El mito de la caverna')


def _t3():
    s = ''
    for k, (n, ej, c) in enumerate([('material', 'el mármol', C4), ('formal', 'la forma', C2), ('eficiente', 'el escultor', C5), ('final', 'adornar', C6)]):
        x = 20 + k * 124
        s += R(x, 30, 112, 80, c, c, .14, 10, 2) + T(x + 56, 62, 'causa ' + n, c, 13, 'middle', True) + T(x + 56, 90, ej, FG, 12, 'middle')
    s += T(260, 150, 'una estatua explicada por sus cuatro causas', AC, 13, 'middle', True)
    s += T(260, 176, 'felicidad: vivir según la virtud (término medio)', MU, 12, 'middle', True)
    return lienzo(520, 195, s, 'Aristóteles: las cuatro causas')


def _t4():
    s = caja(20, 30, 230, 140, 'Ciudad de Dios', ['amor a Dios', 'paz verdadera'], C2, 13) + caja(270, 30, 230, 140, 'Ciudad terrena', ['amor a uno mismo', 'poder'], C5, 13)
    s += T(260, 195, 'Agustín: creer para entender, entender para creer', AC, 13, 'middle', True)
    return lienzo(520, 210, s, 'Las dos ciudades')


def _t5():
    s = cadena(20, 30, ['movimiento', 'causa', 'contingencia', 'grados', 'orden'], None, 86, 46, 14, 12)
    s += T(260, 110, 'cinco vías para demostrar a Dios desde el mundo', AC, 13, 'middle', True)
    s += caja(20, 130, 480, 60, 'Ley natural', ['conservar la vida · cuidar de los hijos · vivir en sociedad y buscar la verdad'], C6, 12)
    return lienzo(520, 205, s, 'Tomás de Aquino')


def _t6():
    s = cadena(20, 30, [('dudar|de todo', GR), ('pienso,|luego existo', C2), ('Dios', C3), ('el mundo', C6)], None, 105, 54, 22, 12)
    s += caja(20, 110, 480, 80, 'Método', ['evidencia · análisis · síntesis · revisión'], C4, 12)
    return lienzo(520, 210, s, 'Descartes')


def _t7():
    s = caja(20, 30, 200, 140, 'Impresiones', ['vivas'], C5, 13) + flecha(225, 100, 295, 100, AC, 2.4) + caja(300, 30, 200, 140, 'Ideas', ['copias más débiles'], C2, 13)
    s += T(260, 195, 'causa = costumbre de ver una cosa tras otra', AC, 13, 'middle', True)
    return lienzo(520, 210, s, 'Hume')


def _t8():
    s = bombilla(70, 50, 1.3, AM) + T(70, 180, '¡atrévete a saber!', AM, 12, 'middle', True)
    s += caja(160, 20, 340, 170, 'Kant', ['qué puedo conocer: fenómenos', 'imperativo categórico:', 'obra según una máxima que', 'puedas querer como ley universal', 'autonomía: darse la ley'], C3, 12)
    return lienzo(520, 210, s, 'Ilustración y Kant')


def _t9():
    s = R(30, 120, 220, 60, GR, GR, .3, 4, 2) + T(140, 155, 'infraestructura: economía', FG, 12, 'middle', True)
    s += R(60, 50, 160, 60, C3, C3, .2, 4, 2) + T(140, 85, 'superestructura', C3, 12, 'middle', True)
    s += flecha(140, 118, 140, 112, FG, 2)
    s += caja(280, 20, 220, 170, 'Marx', ['alienación del trabajo', 'materialismo histórico', 'lucha de clases', 'burguesía y proletariado'], C5, 12)
    return lienzo(520, 210, s, 'Base y superestructura')


def _t10():
    s = cadena(20, 40, [('camello', GR), ('león', C4), ('niño', C6)], None, 120, 50, 40, 14)
    s += T(220, 130, 'tres transformaciones del espíritu', AC, 13, 'middle', True)
    s += T(220, 160, 'crítica de los valores · voluntad de poder', MU, 12, 'middle', True)
    return lienzo(520, 185, s, 'Nietzsche')


def _t11():
    s = persona(70, 60, C2, 1.2) + casa(100, 110, 60, 50, MU) + T(100, 200, 'cada vida, en su circunstancia', C2, 11, 'middle', True)
    s += caja(220, 20, 280, 170, 'Ortega y Arendt', ['Ortega: razón vital', 'perspectivismo', 'Arendt: acción política,', 'totalitarismo,', 'banalidad del mal'], C3, 12)
    return lienzo(520, 215, s, 'Razón vital y política')


def _t12():
    s = balanza(130, 60, 'mujeres', 'hombres', 0, MU, 180)
    s += caja(280, 20, 220, 170, 'Feminismo', ['Wollstonecraft: educación', 'igual para las mujeres', 'Beauvoir: el papel de mujer', 'lo construye la sociedad'], C5, 12)
    return lienzo(520, 210, s, 'Igualdad')


D = {1: F1[1], 2: ('Platón', _t2(), 'Salir de la caverna es pasar de las sombras a la verdad.'), 3: ('Aristóteles', _t3(), 'Todo se explica por cuatro causas.'),
     4: ('Agustín', _t4(), 'Dos ciudades, dos amores.'), 5: ('Tomás', _t5(), 'Fe y razón no se contradicen.'), 6: ('Descartes', _t6(), 'La duda lleva a una primera certeza.'),
     7: ('Hume', _t7(), 'Todo conocimiento viene de la experiencia.'), 8: ('Kant', _t8(), 'La razón se da su propia ley.'), 9: ('Marx', _t9(), 'La economía condiciona la sociedad.'),
     10: ('Nietzsche', _t10(), 'Crear valores nuevos.'), 11: ('Ortega y Arendt', _t11(), 'La vida y la política como lugares de la razón.'), 12: ('Feminismo', _t12(), 'La igualdad, una tarea filosófica.')}
