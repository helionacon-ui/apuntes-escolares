from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(1951, 'CECA', AC, 0), (1957, 'Tratados de Roma', AC, 1), (1973, 'entra Reino Unido', C2, 2), (1986, 'entran España y Portugal', C4, 3),
              (1992, 'Maastricht: UE', C3, 0), (2002, 'monedas de euro', C6, 1), (2004, 'ampliación al Este', C5, 2), (2020, 'Brexit', C5, 3)], 1948, 2024,
             label='Cronología de la construcción europea')
    rows = [('Perestroika', 'reformas de Gorbachov (1985)', C4), ('Caída del Muro', '9 de noviembre de 1989', C5), ('Fin de la URSS', 'diciembre de 1991', C3),
            ('Globalización', 'comercio, finanzas e internet mundiales', AC), ('11-S', '2001: terrorismo yihadista', C2), ('Crisis de 2008', 'financiera mundial', C6)]
    f2 = tabla(rows, x2=140, size=13, label='Del fin de la bipolaridad al mundo global')
    return [('Europa', f1, 'De seis países fundadores a una unión de 27 tras el Brexit.'),
            ('Mundo global', f2, 'EE. UU. queda como única superpotencia; luego emergen China y otros.')]


T = dict(
    n=11, id='globalizacion', titulo='Del fin de la URSS a la globalización y la Unión Europea', bloque='Sociedades en el tiempo', saberes=['A9'],
    objetivo='Explicar el hundimiento del bloque soviético, el mundo globalizado posterior a 1991 y las etapas de la construcción europea, con la integración de España.',
    flash=[
        'Gorbachov: perestroika y glasnost (1985).',
        '1989: caída del muro de Berlín; 1991: disolución de la URSS.',
        'Globalización: comercio, finanzas, tecnología y cultura a escala mundial.',
        'CECA (1951), Tratados de Roma (1957), Maastricht (1992): Unión Europea.',
        'España entra en la CEE el 1 de enero de 1986.',
    ],
    cero=[
        'El bloque comunista se derrumbó casi sin guerra.',
        'Hoy la economía y la información son mundiales.',
        'La Unión Europea nació para que Europa no volviera a la guerra.',
    ],
    fondo=[
        ('El fin del bloque soviético', r'''<p>La URSS sufría estancamiento económico y una costosa carrera de armamentos. <b>Gorbachov</b> (1985) impulsó la <b>perestroika</b> (reforma económica) y la <b>glasnost</b> (transparencia). Los países del Este se liberaron en 1989 (Solidaridad en Polonia; el <b>muro de Berlín</b> cayó el 9 de noviembre). Alemania se reunificó en 1990 y la <b>URSS</b> se disolvió en diciembre de 1991. Yugoslavia se desintegró con guerras terribles en los años noventa.</p>'''),
        ('El mundo global', r'''<p>La <b>globalización</b> conecta economías (multinacionales, deslocalización, flujos financieros), comunicaciones (internet) y culturas. Ha reducido la pobreza extrema en Asia, pero ha aumentado algunas desigualdades. Hitos: atentados del <b>11-S</b> (2001), crisis financiera de <b>2008</b>, ascenso de <b>China</b>, pandemia de covid-19 (2020) e invasión rusa de Ucrania (2022). Se habla de un mundo multipolar.</p>'''),
        ('La construcción europea', r'''<p>Tras la guerra, Schuman y Monnet propusieron unir el carbón y el acero franco-alemán: <b>CECA</b> (1951). Los <b>Tratados de Roma</b> (1957) crearon la Comunidad Económica Europea con seis países. Hubo ampliaciones (Reino Unido 1973; España y Portugal 1986; diez países del Este y el Mediterráneo en 2004). El <b>Tratado de Maastricht</b> (1992) creó la Unión Europea y la ciudadanía europea; el euro circula en monedas y billetes desde 2002. En 2020 el Reino Unido salió (Brexit).</p>'''),
        ('España en Europa', r'''<p>España ingresó en la CEE el 1 de enero de 1986, tras la Transición. Recibió fondos estructurales que financiaron autovías, depuradoras y otras infraestructuras, también en la Región de Murcia. Hoy los estudiantes pueden estudiar en otros países con <b>Erasmus+</b>.</p>
<div class="box trap"><b>Cuidado</b> La CEE (1957) y la UE (1992) no son lo mismo: Maastricht añadió la unión política y monetaria.</div>'''),
    ],
    reel='hm1-t11-global', sim=('europa', 'Construye Europa', 'Ordena los hitos de la construcción europea y explora cuándo entró cada país.'),
    ejemplos=[
        dict(t='Causas', enun='¿Por qué se hundió la URSS?',
             sol=r'''<p class="sol-ok">Crisis económica, gasto militar, falta de libertades, nacionalismos internos y reformas de Gorbachov que abrieron el sistema.</p>'''),
        dict(t='Globalización', enun='Pon un ejemplo de globalización en tu vida cotidiana.',
             sol=r'''<p class="sol-ok">Un móvil diseñado en EE. UU., montado en China con minerales africanos y vendido en Cartagena; o una serie vista a la vez en todo el mundo.</p>'''),
        dict(t='Europa', enun='¿Por qué la integración europea empezó con el carbón y el acero?',
             sol=r'''<p class="sol-ok">Eran la base de la industria de guerra; ponerlos en común hacía casi imposible otra guerra entre Francia y Alemania.</p>'''),
    ],
    test=[
        dict(q='El muro de Berlín cayó en…', o=[('1989', True, '9 de noviembre.'), ('1991', False, 'Fin de la URSS.'), ('1961', False, 'Construcción.'), ('1986', False, 'No.')]),
        dict(q='El Tratado de Maastricht es de…', o=[('1992', True, 'Crea la UE.'), ('1957', False, 'Roma.'), ('1951', False, 'CECA.'), ('2002', False, 'Euro físico.')]),
        dict(q='España entró en la CEE en…', o=[('1986', True, 'Con Portugal.'), ('1978', False, 'Constitución.'), ('1992', False, 'No.'), ('1975', False, 'No.')]),
        dict(q='Perestroika significa…', o=[('reestructuración', True, 'Reforma económica.'), ('transparencia', False, 'Glasnost.'), ('revolución', False, 'No.'), ('unión', False, 'No.')]),
    ],
    trucos=['URSS: 85 Gorbachov, 89 Muro, 91 fin.', 'Europa: 51 CECA, 57 Roma, 86 España, 92 Maastricht, 2002 euro.', 'Globalización con ventajas y riesgos.'],
    errores=['Confundir CEE y UE.', 'Decir que el muro cayó en 1991.', 'Ver solo lo positivo o solo lo negativo de la globalización.'],
    videos=[('p7Hwvx9HqFs', 'La globalización: concepto, tipos, ventajas e inconvenientes', 'Geo Mundo')],
    mas=r'''<p>Busca en tu localidad un cartel de obra «financiada por la Unión Europea». ¿Qué proyecto fue?</p>''',
)
