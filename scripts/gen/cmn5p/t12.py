from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Legislativo', ['Cortes Generales:', 'Congreso y Senado', 'hacen las leyes'], AC), ('Ejecutivo', ['Gobierno:', 'presidente y ministros', 'gobierna'], C4), ('Judicial', ['jueces', 'y tribunales', 'juzgan'], C3)],
               label='Los tres poderes del Estado', bw=130, gap=30, h=92, size=13.5)
    rows = [('Municipio', 'Ayuntamiento: alcalde y concejales', AC), ('Región de Murcia', 'Asamblea Regional (Cartagena) y Gobierno (Murcia)', C2), ('España', 'Cortes, Gobierno y jueces; el Rey, jefe del Estado', C4), ('Unión Europea', '27 países; muchos usan el euro', C3)]
    f2 = tabla(rows, x2=150, size=13.5, label='Dónde se toman las decisiones')
    return [('Separar para proteger', f1, 'Separar los poderes evita que una sola persona lo controle todo.'),
            ('Del barrio a Europa', f2, 'La Región de Murcia tiene 45 municipios.')]


T = dict(
    n=12, id='sociedad', titulo='Vivir en sociedad: instituciones y economía', bloque='Sociedades y territorios', saberes=['C3', 'C4'],
    objetivo='Conocer la Constitución de 1978, los poderes del Estado, la organización territorial (municipio, comunidad autónoma, Estado y Unión Europea), los derechos y deberes, y los sectores económicos y el consumo responsable.',
    flash=[
        'Constitución de 1978: norma más importante. España es una monarquía parlamentaria.',
        'Poderes: legislativo, ejecutivo y judicial.',
        '17 comunidades autónomas y 2 ciudades autónomas.',
        'Unión Europea: 27 países.',
        'Sectores: primario, secundario y terciario.',
    ],
    cero=[
        'En clase también hay normas, derechos y deberes.',
        'Votar es elegir a quienes nos representan.',
        'El pan que comes pasa por agricultores, fábricas y tiendas.',
    ],
    fondo=[
        ('La Constitución y los poderes', r'''<p>La <b>Constitución de 1978</b> es la ley más importante de España. Dice que somos una <b>monarquía parlamentaria</b>: el <b>Rey</b> es el jefe del Estado y el pueblo elige a sus representantes en las <b>Cortes Generales</b> (Congreso y Senado), que hacen las leyes. El <b>Gobierno</b> gobierna y los <b>jueces</b> juzgan.</p>
<p>Recoge <b>derechos</b> (educación, igualdad, libertad de expresión) y <b>deberes</b> (cumplir las leyes, pagar impuestos, cuidar el medio ambiente).</p>'''),
        ('Del municipio a Europa', r'''<p>El <b>Ayuntamiento</b> gobierna el municipio: limpieza, parques, bibliotecas. La <b>Región de Murcia</b> es una comunidad autónoma uniprovincial con 45 municipios; su <b>Asamblea Regional</b> está en Cartagena y el Gobierno regional, en Murcia. España forma parte de la <b>Unión Europea</b>, con 27 países, muchos de los cuales comparten el <b>euro</b>.</p>
<div class="box key"><b>Idea clave</b> Todas las personas tienen los mismos derechos, sin importar su origen, sexo, religión o capacidades.</div>'''),
        ('La economía', r'''<ul><li><b>Sector primario</b>: obtiene recursos de la naturaleza (agricultura de la huerta, pesca, ganadería, minería).</li><li><b>Sector secundario</b>: transforma (fábricas de conservas, la refinería de Escombreras, la construcción naval).</li><li><b>Sector terciario</b>: servicios (comercio, turismo, sanidad, educación, transporte).</li></ul>
<p>Consumo responsable: comparar precios, no malgastar, elegir productos de cercanía y pensar antes de comprar.</p>'''),
    ],
    reel='c5p-t12-sociedad', sim=('poderes', '¿Qué poder actúa?', 'Lee cada situación y di si actúa el poder legislativo, el ejecutivo o el judicial.'),
    ejemplos=[
        dict(t='Poderes', enun='El Congreso aprueba una ley. ¿Qué poder actúa?',
             sol='<p>Hacer leyes.</p><p class="sol-ok">El legislativo.</p>'),
        dict(t='Instituciones', enun='Tu calle está llena de baches. ¿A quién se lo dirías?',
             sol='<p>Las calles son del municipio.</p><p class="sol-ok">Al Ayuntamiento.</p>'),
        dict(t='Sectores', enun='Clasifica: pescador, panadero en un obrador industrial, maestra.',
             sol='<p>Obtener, transformar, servir.</p><p class="sol-ok">Primario, secundario y terciario.</p>'),
    ],
    test=[
        dict(q='La Constitución española actual es de…', o=[
            ('1978', True, 'Aprobada en referéndum.'),
            ('1812', False, 'Esa fue la primera.'),
            ('1982', False, 'Es el Estatuto de la Región.'),
            ('1492', False, 'No.')]),
        dict(q='Los jueces forman el poder…', o=[
            ('judicial', True, 'Juzgan.'),
            ('legislativo', False, 'Hace leyes.'),
            ('ejecutivo', False, 'Gobierna.'),
            ('municipal', False, 'No es un poder del Estado.')]),
        dict(q='La Asamblea Regional de Murcia tiene su sede en…', o=[
            ('Cartagena', True, 'Lo establece el Estatuto de Autonomía.'),
            ('Murcia', False, 'Allí está el Gobierno regional.'),
            ('Lorca', False, 'No.'),
            ('Madrid', False, 'No.')]),
        dict(q='El turismo pertenece al sector…', o=[
            ('terciario', True, 'Es un servicio.'),
            ('primario', False, 'No obtiene recursos naturales.'),
            ('secundario', False, 'No transforma.'),
            ('cuaternario', False, 'No se usa en Primaria.')]),
    ],
    trucos=['Legislativo = leyes (empiezan igual).', 'Primario = de la naturaleza; secundario = fábrica; terciario = servicio.'],
    errores=['Pensar que el Rey hace las leyes.', 'Confundir Ayuntamiento y Gobierno regional.', 'Creer que los derechos no traen deberes.'],
    videos=[('ofMR4HhaqBQ', 'La Constitución española para niños', 'Smile and Learn - Español')],
    mas=r'''<p>Organizad en clase una votación para elegir un proyecto y elaborad unas normas entre todos. En ESO estudiarás la Constitución y la economía con más detalle.</p>''',
)
