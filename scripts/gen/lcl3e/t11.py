from svgs import *
from ._fig import tabla


def figs():
    rows = [('Culteranismo', 'Góngora: forma, cultismos, hipérbaton, metáforas difíciles', AC), ('Conceptismo', 'Quevedo: ideas, juegos de palabras, ingenio, concisión', C4),
            ('Desengaño', 'la vida es breve, todo es apariencia', C2), ('Tempus fugit', 'el tiempo huye', C3), ('Memento mori', 'recuerda que morirás', C6)]
    f1 = tabla(rows, x2=130, size=12.5, label='Corrientes y tópicos de la poesía barroca')
    rows = [('Tres actos', 'en lugar de cinco', AC), ('Mezcla', 'lo trágico y lo cómico; nobles y villanos', C2), ('Polimetría', 'cada situación, una estrofa (romance, redondilla, soneto)', C3),
            ('Gracioso', 'criado cómico, contrapunto del galán', C4), ('Temas', 'honor, amor, religión, historia', C5), ('Objetivo', 'gustar al público de los corrales', C6)]
    f2 = tabla(rows, x2=110, size=12.5, label='La comedia nueva de Lope (Arte nuevo, 1609)')
    return [('Poesía', f1, 'Dos estilos enfrentados, una misma visión pesimista.'),
            ('Teatro', f2, 'El teatro fue el gran espectáculo de masas del siglo XVII.')]


T = dict(
    n=11, id='barroco', titulo='El Barroco: poesía y teatro', bloque='Educación literaria', saberes=['C4'],
    objetivo='Caracterizar el Barroco, distinguir culteranismo y conceptismo en poemas de Góngora y Quevedo, y explicar la comedia nueva de Lope de Vega y el teatro de Calderón de la Barca.',
    flash=[
        'Barroco (siglo XVII): crisis, pesimismo, desengaño, contraste y exageración.',
        'Góngora (culteranismo): Polifemo, Soledades; lenguaje oscuro y sensorial.',
        'Quevedo (conceptismo): juegos de ingenio, sátira, poesía metafísica y amorosa; El Buscón.',
        'Lope de Vega: Arte nuevo de hacer comedias (1609); Fuenteovejuna, El perro del hortelano.',
        'Calderón: La vida es sueño (Segismundo), El alcalde de Zalamea, autos sacramentales.',
    ],
    cero=[
        'El siglo XVII es una época de crisis: guerras, hambre y pérdida de poder de España.',
        'Los poetas reflejan que todo pasa y nada es lo que parece.',
        'El teatro llenaba los corrales de comedias como hoy el cine.',
    ],
    fondo=[
        ('El Barroco', r'''<p>Frente al equilibrio renacentista, el Barroco busca el contraste, la complicación y el asombro. Hay una visión <b>pesimista</b> de la vida: la belleza y la juventud se acaban, el mundo es engaño. En la Región, <b>Diego de Saavedra Fajardo</b> (nacido en Algezares, Murcia, en 1584) escribió las <i>Empresas políticas</i>, un tratado para educar al príncipe con emblemas.</p>'''),
        ('Góngora y Quevedo', r'''<p><b>Luis de Góngora</b> cultiva primero una poesía sencilla (letrillas, romances) y luego la culterana: <i>Fábula de Polifemo y Galatea</i> y <i>Soledades</i>, con cultismos, hipérbaton latinizante y metáforas complejas. Su soneto «Mientras por competir con tu cabello» lleva el carpe diem a un final sombrío: «en tierra, en humo, en polvo, en sombra, en nada». <b>Francisco de Quevedo</b> juega con los conceptos: sátira burlesca («Érase un hombre a una nariz pegado»), poesía metafísica sobre el paso del tiempo y amorosa («Amor constante más allá de la muerte»: «polvo serán, mas polvo enamorado»). Escribió además la novela picaresca <i>El Buscón</i>.</p>'''),
        ('Lope de Vega', r'''<p>El «Fénix de los ingenios» escribió cientos de comedias. En el <i>Arte nuevo de hacer comedias</i> (1609) defiende un teatro para gustar al público: tres actos, mezcla de lo trágico y lo cómico, rotura de las unidades de lugar y tiempo, verso variado y la figura del <b>gracioso</b>. En <i>Fuenteovejuna</i>, un pueblo entero se levanta contra un comendador abusivo: «—¿Quién mató al comendador? —Fuenteovejuna, señor».</p>'''),
        ('Calderón de la Barca', r'''<p>Calderón da al teatro mayor profundidad filosófica y una construcción muy cuidada. En <i>La vida es sueño</i> (1635), el príncipe Segismundo, encerrado en una torre por su padre, reflexiona sobre la libertad y el destino: «¿Qué es la vida? Un frenesí. / ¿Qué es la vida? Una ilusión». En <i>El alcalde de Zalamea</i> trata el honor del villano frente al noble. Sus <b>autos sacramentales</b> son piezas alegóricas religiosas.</p>
<div class="box trap"><b>Cuidado</b> Culteranismo y conceptismo no son opuestos absolutos: ambos buscan la dificultad; uno en la forma y otro en el ingenio.</div>'''),
    ],
    reel='l3-t11-barroco', sim=('barroco', 'Culterano o conceptista', 'Lee cada fragmento y decide su autor o su corriente; después explora las fichas de las obras de teatro.'),
    ejemplos=[
        dict(t='Comentar un tópico', enun='Explica el último verso de Góngora: «en tierra, en humo, en polvo, en sombra, en nada».',
             sol=r'''<p>Gradación descendente: la belleza acaba reducida a la nada. Es un carpe diem que termina en desengaño barroco.</p><p class="sol-ok">Gradación y tópicos del carpe diem y el memento mori.</p>'''),
        dict(t='Comedia nueva', enun='Cita tres rasgos de la comedia nueva que aparecen en Fuenteovejuna.',
             sol=r'''<p class="sol-ok">Tres actos; mezcla de personajes nobles (comendador, Reyes Católicos) y villanos (Laurencia, Frondoso); tema del honor y polimetría.</p>'''),
        dict(t='Segismundo', enun='¿Qué conflicto plantea La vida es sueño?',
             sol=r'''<p>Libertad frente a destino: Basilio encierra a su hijo por una profecía; Segismundo aprende a dominarse y elige obrar bien porque la vida podría ser un sueño.</p><p class="sol-ok">Libre albedrío frente a destino, y la vida como sueño.</p>'''),
    ],
    test=[
        dict(q='El culteranismo se asocia con…', o=[('Góngora', True, 'Polifemo, Soledades.'), ('Quevedo', False, 'Conceptismo.'), ('Lope', False, 'Teatro.'), ('Garcilaso', False, 'Renacimiento.')]),
        dict(q='«Érase un hombre a una nariz pegado» es de…', o=[('Quevedo', True, 'Soneto satírico.'), ('Góngora', False, 'Su rival.'), ('Calderón', False, 'No.'), ('Cervantes', False, 'No.')]),
        dict(q='El «Arte nuevo de hacer comedias» es de…', o=[('Lope de Vega', True, '1609.'), ('Calderón', False, 'No.'), ('Tirso', False, 'No.'), ('Moratín', False, 'S. XVIII-XIX.')]),
        dict(q='Segismundo es el protagonista de…', o=[('La vida es sueño', True, 'Calderón.'), ('Fuenteovejuna', False, 'No.'), ('El Buscón', False, 'No.'), ('El burlador de Sevilla', False, 'Es Don Juan.')]),
    ],
    trucos=['Góngora = forma oscura; Quevedo = ideas ingeniosas.', 'Comedia nueva: tres actos, mezcla, gracioso.', 'Relaciona el pesimismo con la crisis del siglo XVII.'],
    errores=['Situar a Garcilaso en el Barroco.', 'Confundir corrales de comedias con teatros de la corte.', 'Atribuir Fuenteovejuna a Calderón.'],
    videos=[('Ur8FsTnvaRk', 'Literatura del Barroco. Poesía: Góngora, Quevedo y Lope', 'Javier Lengua')],
    mas=r'''<p>Busca una representación grabada de La vida es sueño de la Compañía Nacional de Teatro Clásico y compara el monólogo de Segismundo en escena con el texto escrito.</p>''',
)
