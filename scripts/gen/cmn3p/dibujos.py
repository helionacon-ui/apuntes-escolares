from dib import *


def _t1():
    s = cadena(15, 30, ['Pregunta', 'Predicción', 'Experimento', 'Resultado', 'Conclusión'], None, 88, 46, 14, 12)
    s += vaso(60, 110, 60, 60, .3, C2) + hoja(78, 120, .35) + T(90, 196, 'con luz', AM, 13, 'middle', True) + sol(150, 110, 10)
    s += vaso(260, 110, 60, 60, .3, C2) + R(240, 100, 100, 80, FG, FG, .25, 4) + T(290, 196, 'a oscuras', MU, 13, 'middle', True)
    s += T(440, 140, 'solo cambio', FG, 13, 'middle', True) + T(440, 160, 'una cosa: la luz', FG, 13, 'middle', True)
    return lienzo(520, 210, s, 'Experimento justo con lentejas')


def _t2():
    s = etiqueta(130, 30, 'vertebrados: tienen esqueleto', C4) + etiqueta(400, 30, 'invertebrados', C3)
    s += pez(30, 90) + T(70, 130, 'fartet (pez)', C2, 13, 'middle', True)
    s += P('M150 100a30 22 0 0 1 60 0z', C6, 2.4, C6, .3) + C(220, 92, 8, C6, C6, .3) + T(185, 130, 'tortuga mora', C6, 13, 'middle', True)
    s += L(260, 50, 260, 190, LN, 2, '6 5')
    s += E(330, 90, 18, 12, AM, AM, .4) + ''.join(L(320 + k * 10, 100, 314 + k * 10, 118, FG, 2) for k in range(3)) + E(330, 74, 10, 6, AC, AC, .2) + T(330, 140, 'abeja: 6 patas', AM, 13, 'middle', True)
    s += C(440, 90, 14, FG, FG, .6) + ''.join(P(f'M{440 + sg * 12} {84 + k * 5}q{sg * 14} -12 {sg * 26} 6', FG, 1.8) for sg in (-1, 1) for k in range(4)) + T(440, 140, 'araña: 8 patas', FG, 13, 'middle', True)
    return lienzo(520, 205, s, 'Vertebrados e invertebrados de la Región')


def _t3():
    s = hoja(70, 150, 1.4) + sol(40, 40, 16) + L(58, 58, 100, 100, AM, 2.4, flecha=True) + T(92, 64, 'luz', AM, 13, 'start', True)
    s += L(14, 130, 64, 130, MU, 2.4, flecha=True) + T(14, 120, 'CO₂', MU, 13, 'start', True)
    s += L(110, 200, 110, 150, C2, 2.4, flecha=True) + T(118, 196, 'agua', C2, 13, 'start', True)
    s += L(170, 90, 250, 60, C2, 2.4, flecha=True) + T(256, 60, 'oxígeno', C2, 13, 'start', True)
    s += L(170, 125, 250, 150, C6, 2.4, flecha=True) + T(256, 156, 'alimento', C6, 13, 'start', True)
    s += flor(400, 80, 1.3, '#f8fafc') + T(400, 180, 'azahar: flor del naranjo', C6, 13, 'middle', True)
    return lienzo(520, 205, s, 'La fotosíntesis')


def _t4():
    s = cadena(20, 50, [('hierba|productor', C6), ('conejo|herbívoro', AM), ('zorro|carnívoro', C4)], None, 120, 56, 40, 14)
    s += P('M80 140q180 70 360 0', 'var(--c4,#8a5a2b)', 2.4, dash='6 5', flecha=True) + T(260, 196, 'setas y bacterias: descomponen los restos y abonan', 'var(--c4,#8a5a2b)', 13, 'middle', True)
    return lienzo(520, 210, s, 'Cadena alimentaria con descomponedores')


def _t5():
    s = persona(140, 30, AC, 2.2, 'lado')
    s += rotulo(140, 30, 230, 30, 'cráneo: protege el cerebro', C4) + rotulo(170, 74, 240, 80, 'codo: articulación', C6) + rotulo(140, 120, 240, 130, 'columna', C3)
    s += P('M380 140l40 -50 40 50', FG, 3) + E(420, 110, 16, 26, C5, C5, .4, 2, 40) + T(420, 180, 'el músculo se encoge y tira', C5, 13, 'middle', True)
    return lienzo(520, 210, s, 'Huesos, músculos y articulaciones')


def _t6():
    s = PG([(260, 20), (60, 190), (460, 190)], AM, AM, .08)
    for y in (70, 110, 150):
        w = (y - 20) / 170 * 200
        s += L(260 - w, y, 260 + w, y, AM, 1.6)
    s += T(260, 58, 'dulces: a veces', C5, 12, 'middle', True) + T(260, 96, 'carne, pescado, huevos', C4, 12, 'middle', True)
    s += T(260, 136, 'pan, legumbres, aceite de oliva', AM, 12, 'middle', True) + T(260, 176, 'frutas y verduras de la huerta · agua', C6, 13, 'middle', True)
    s += manzana(470, 120, .8) + C(50, 120, 16, C5, C5, .4)
    return lienzo(520, 200, s, 'Pirámide de la dieta mediterránea')


def _t7():
    s = cadena(20, 30, [('sólido', C2), ('líquido', AC), ('gas', MU)], None, 100, 44, 40, 15)
    s += T(150, 100, 'calor →', C4, 13, 'middle', True) + T(290, 100, 'calor →', C4, 13, 'middle', True)
    s += L(420, 200, 420, 100, FG, 3) + ''.join(f'<path d="M420 100l-6 -46 12 0z" fill="{C2}" fill-opacity=".4" stroke="{C2}" stroke-width="2" transform="rotate({a} 420 100)"/>' for a in (0, 120, 240)) + C(420, 100, 5, FG, FG) + T(470, 150, 'energía', C6, 13, 'middle', True) + T(470, 168, 'del viento', C6, 13, 'middle', True)
    s += R(40, 130, 100, 60, C2, C2, .15, 4) + T(90, 166, 'vidrio', C2, 14, 'middle', True) + R(170, 130, 100, 60, 'var(--c4,#8a5a2b)', 'var(--c4,#8a5a2b)', .5, 4) + T(220, 166, 'madera', '#fff', 14, 'middle', True)
    s += T(160, 208, 'transparente · opaco', MU, 12)
    return lienzo(520, 215, s, 'Estados, materiales y energía')


def _t8():
    s = L(40, 180, 240, 180, FG, 3) + PG([(130, 180), (150, 180), (140, 160)], FG, GR, .5) + L(50, 150, 230, 170, C4, 5)
    s += R(50, 130, 30, 20, MU, GR, .5) + flecha(220, 120, 220, 160, AC, 2.4, 'fuerza')
    s += T(140, 205, 'palanca', C4, 14, 'middle', True)
    s += L(330, 30, 460, 30, FG, 4) + C(400, 50, 18, FG, GR, .3) + L(382, 50, 382, 160, FG, 2) + L(418, 50, 418, 110, FG, 2) + R(400, 110, 36, 30, C4, C4, .3) + flecha(382, 160, 382, 190, AC, 2.4)
    s += T(400, 205, 'polea de grúa', C4, 14, 'middle', True)
    return lienzo(520, 215, s, 'Palanca y polea')


def _t9():
    s = ordenador(30, 30, 140, 90) + T(100, 82, 'algoritmo', AC, 14, 'middle', True)
    s += lineas(320, 50, ['1. Coger el pan', '2. Untar tomate', '3. Echar aceite', '4. ¡A comer!'], FG, 15, 'middle', 26)
    s += R(240, 30, 160, 120, C6, 'none', 1, 10, 2) + T(320, 172, 'una receta también es un algoritmo', C6, 13, 'middle', True)
    s += movil(440, 40, 50, 86) + T(465, 160, 'contraseña', C5, 12, 'middle', True) + T(465, 176, 'secreta', C5, 12, 'middle', True)
    return lienzo(520, 195, s, 'Algoritmos y uso seguro')


def _t10():
    s = sol(50, 100, 30)
    pl = [(8, 4, MU), (12, 6, AM), (13, 6, C2), (11, 5, C4), (22, 9, AM), (20, 8, AM), (16, 7, C2), (16, 7, AC)]
    x = 110
    for k, (d, r, c) in enumerate(pl):
        s += C(x, 100, r, c, c, .5, 1.4) + P(f'M{x} {100 - (x - 50) * .5}A{x - 50} {x - 50} 0 0 1 {x} {100 + (x - 50) * .5}', LN, .8)
        x += 22 + r * 2
    s += rotulo(166, 100, 180, 180, 'la Tierra: 3.º planeta', C2)
    s += nube(330, 170, .8, GR, True) + T(450, 180, 'en la Región', C2, 12, 'middle', True) + T(450, 196, 'llueve poco', C2, 12, 'middle', True)
    return lienzo(520, 215, s, 'El sistema solar')


def _t11():
    s = mapa_esp(20, 30, 1.2, C2) + P('M200 140q10 -6 14 6q-4 10 -14 6z', C2, 2, C2, .5) + T(230, 160, 'Mar Menor', C2, 12, 'start', True)
    s += castillo(300, 70, 90, 60, C4) + T(345, 150, 'ayuntamiento', C4, 13, 'middle', True)
    s += ''.join(R(420 + k * 14, 160, 10, 40, FG, FG, .8, 0, 0) for k in range(6)) + T(460, 150, 'paso de peatones', FG, 12, 'middle', True)
    return lienzo(520, 215, s, 'Mi región y mi localidad')


def _t12():
    s = L(20, 110, 500, 110, FG, 3)
    for x, t, c in ((40, 'Paleolítico', C4), (160, 'Neolítico', C6), (270, 'Edad de los Metales', AM), (410, 'Edad Antigua', C3)):
        s += C(x + 30, 110, 6, c, c) + T(x + 30, 140, t, c, 13, 'middle', True)
    s += P('M50 90l10 -20 10 20z', C4, 2, C4, .3) + T(70, 70, '', FG) + hoja(170, 95, .4, C6) + P('M286 96l20 -20 6 6 -20 20z', AM, 2, AM, .3)
    s += arco(420, 40, 36, 50) + arco(460, 40, 36, 50)
    s += T(260, 190, 'Las personas pasan de cazar y recolectar a cultivar y construir ciudades', FG, 13)
    return lienzo(520, 205, s, 'Línea del tiempo de la Prehistoria a la Edad Antigua')


D = {
    1: ('Un experimento justo', _t1(), 'Solo cambiamos una cosa (la luz) y lo demás lo dejamos igual.'),
    2: ('Con esqueleto o sin él', _t2(), 'Los vertebrados tienen columna; los invertebrados, no.'),
    3: ('Así se alimenta una planta', _t3(), 'Con luz, agua y dióxido de carbono la hoja fabrica alimento y suelta oxígeno.'),
    4: ('Quién come a quién', _t4(), 'Las flechas van del que es comido al que come.'),
    5: ('Moverse por dentro', _t5(), 'Los huesos sostienen, los músculos tiran y las articulaciones doblan.'),
    6: ('Dieta mediterránea', _t6(), 'Abajo lo de cada día; arriba lo de vez en cuando.'),
    7: ('Materia y energía', _t7(), 'Con calor cambian los estados; el viento mueve los molinos.'),
    8: ('Máquinas simples', _t8(), 'La palanca y la polea nos ayudan a mover cosas pesadas con menos fuerza.'),
    9: ('Pasos en orden', _t9(), 'Un algoritmo es una lista de pasos en orden. Y las contraseñas, nunca se comparten.'),
    10: ('El Sistema Solar', _t10(), 'Ocho planetas giran alrededor del Sol; la Tierra es el tercero.'),
    11: ('Mi región', _t11(), 'La Región de Murcia está en el sureste; el Mar Menor es una laguna salada.'),
    12: ('Antes de la historia', _t12(), 'Una línea del tiempo ordena las etapas de más antigua a más moderna.'),
}
