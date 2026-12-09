from svgs import *
from ._fig import tabla, eje


def figs():
    ev = [(-227, 'Qart Hadasht (Asdrúbal)', C3, 0), (-209, 'Escipión la toma', C4, 1), (-44, 'colonia (h. 44 a. C.)', AC, 2), (-5, 'teatro (época de Augusto)', C6, 3),
          (100, 'esplendor', C2, 0), (298, 'capital de la Carthaginense', C5, 1)]
    f1 = eje(ev, -260, 330, 520, 'Carthago Nova')
    rows = [('Teatro romano', 'época de Augusto; redescubierto en 1988', C6), ('Barrio del Foro', 'termas, edificio del atrio, calles (Molinete)', AC), ('Augusteum', 'sede del culto imperial', C3),
            ('Casa de la Fortuna', 'domus con pinturas y mosaicos', C5), ('Minas de plata', 'sierra de Cartagena-La Unión', C4), ('Región de Murcia', 'Begastri (Cehegín), villa de Los Villaricos (Mula)', C2)]
    f2 = tabla(rows, x2=150, size=12, label='Patrimonio romano')
    return [('Historia de Carthago Nova', f1, 'Algunas fechas son aproximadas: la condición de colonia se fecha en época de César o de Augusto.'),
            ('Patrimonio romano', f2, 'Cartagena conserva uno de los conjuntos romanos más importantes de la península.')]


T = dict(
    n=12, id='hispania', titulo='Hispania romana y Carthago Nova', bloque='Legado y patrimonio', saberes=['E1'],
    objetivo='Explicar la conquista y la romanización de Hispania, conocer la historia y el patrimonio romano de Cartagena y la Región de Murcia y valorar su conservación.',
    flash=[
        '218 a. C.: los romanos llegan a Hispania; la conquista dura unos dos siglos.',
        'Qart Hadasht, fundada por Asdrúbal (h. 227 a. C.), tomada por Escipión (209 a. C.).',
        'Carthago Nova: puerto y minas de plata; luego capital de la Carthaginense.',
        'Patrimonio: teatro romano, barrio del Foro, Casa de la Fortuna, Augusteum.',
        'Romanización: lengua, derecho, ciudades, calzadas, religión.',
    ],
    cero=[
        'Cartagena fue una de las ciudades romanas más importantes de Hispania.',
        'Hoy puedes ver su teatro, calles y casas de hace dos mil años.',
        'Lo romano está en nuestra lengua, leyes y ciudades.',
    ],
    fondo=[
        ('Conquista y romanización', r'''<p>Los romanos desembarcaron en Ampurias en el 218 a. C. para combatir a Cartago. La conquista acabó en el 19 a. C., con las guerras cántabras. La <b>romanización</b> fue la adopción de la lengua latina, el derecho, el urbanismo, la religión y las costumbres romanas. Hispania dio a Roma escritores (Séneca) y emperadores (Trajano, Adriano).</p>'''),
        ('Carthago Nova', r'''<p>El cartaginés Asdrúbal fundó <i>Qart Hadasht</i> («ciudad nueva») hacia el 227 a. C. Escipión la tomó en el 209 a. C. y los romanos la llamaron <i>Carthago Nova</i>. Su puerto natural y las <b>minas de plata</b> de la sierra de Cartagena-La Unión la hicieron muy rica. Fue colonia romana y, a finales del siglo III, capital de la provincia <b>Carthaginense</b>.</p>'''),
        ('Patrimonio', r'''<p>El <b>teatro romano</b>, de época de Augusto, se redescubrió en 1988 bajo el barrio antiguo. En el cerro del Molinete se excava el <b>barrio del Foro</b>, con termas y calles. La <b>Casa de la Fortuna</b> conserva pinturas y mosaicos, y el <b>Augusteum</b> fue sede del culto al emperador. En la Región hay más restos: Begastri (Cehegín) o la villa de Los Villaricos (Mula). En las lápidas funerarias se leen abreviaturas como <b>D M</b> (<i>Dis Manibus</i>, «a los dioses Manes») o <b>H S E</b> (<i>hic situs est</i>, «aquí yace»).</p>
<div class="box trap"><b>Cuidado</b> Carthago Nova (Cartagena) no es Cartago, la capital púnica, que estaba en el actual Túnez.</div>'''),
    ],
    reel='la4-t12-hispania', sim=('carthago', 'Paseo por Carthago Nova', 'Elige un lugar de la Cartagena romana o de la Región: qué era, qué se conserva, de qué época es y qué palabras latinas aprendes allí.'),
    ejemplos=[
        dict(t='Nombre', enun='¿Qué significan Qart Hadasht y Carthago Nova?',
             sol='<p>Qart Hadasht, en púnico, «ciudad nueva»; Carthago Nova, «Cartago la Nueva».</p><p class="sol-ok">De ahí, Cartagena.</p>'),
        dict(t='Riqueza', enun='¿Por qué interesaba tanto Carthago Nova a Roma?',
             sol='<p>Por su puerto natural, protegido, y por las minas de plata cercanas.</p><p class="sol-ok">Puerto y minas.</p>'),
        dict(t='Romanización', enun='Di tres huellas de la romanización que uses cada día.',
             sol='<p>La lengua castellana, el calendario (meses de origen latino) y el trazado de muchas carreteras y ciudades.</p><p class="sol-ok">Lengua, calendario, urbanismo.</p>'),
    ],
    test=[
        dict(q='Escipión tomó Qart Hadasht en…', o=[
            ('209 a. C.', True, 'Segunda guerra púnica.'),
            ('218 a. C.', False, 'Desembarco en Ampurias.'),
            ('476', False, 'Caída de Occidente.'),
            ('27 a. C.', False, 'Augusto.')]),
        dict(q='El teatro romano de Cartagena se redescubrió en…', o=[
            ('1988', True, 'Bajo el barrio antiguo.'),
            ('1492', False, 'No.'),
            ('1900', False, 'No.'),
            ('2010', False, 'Se inauguró el museo en 2008.')]),
        dict(q='La riqueza de Carthago Nova venía sobre todo de…', o=[
            ('las minas de plata y el puerto', True, 'Sierra de Cartagena-La Unión.'),
            ('el oro del río', False, 'No.'),
            ('la seda', False, 'No.'),
            ('el petróleo', False, 'No.')]),
        dict(q='Romanización significa…', o=[
            ('adoptar la lengua y costumbres de Roma', True, 'Latín, derecho, urbanismo.'),
            ('destruir las ciudades', False, 'No.'),
            ('volver a lo cartaginés', False, 'No.'),
            ('viajar a Roma', False, 'No.')]),
    ],
    trucos=['227 fundación, 209 conquista.', 'Puerto + plata = riqueza.', 'Carthago Nova ≠ Cartago.'],
    errores=['Confundir Cartagena con Cartago.', 'Pensar que la conquista fue rápida.', 'Creer que el teatro se veía siempre.'],
    videos=[('S16UxnlRMGI', 'Carthago Nova: reconstrucción virtual del teatro romano', 'kartageneroo')],
    mas=r'''<p>Planifica una ruta romana por Cartagena: teatro, barrio del Foro, Casa de la Fortuna y Augusteum. ¿Qué palabras latinas encontrarás en los paneles?</p>''',
)
