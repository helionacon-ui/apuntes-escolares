from svgs import *
from ._fig import rejilla


def figs():
    f1 = rejilla(['Piel', 'Respiración', 'Reproducción', 'Temperatura'],
                 [('Peces', ['escamas', 'branquias', 'huevos en el agua', 'variable']), ('Anfibios', ['desnuda, húmeda', 'branquias → pulmones', 'huevos en el agua', 'variable']),
                  ('Reptiles', ['escamas córneas', 'pulmones', 'huevos con cáscara', 'variable']), ('Aves', ['plumas', 'pulmones', 'huevos con cáscara', 'constante']), ('Mamíferos', ['pelo', 'pulmones', 'vivíparos, maman', 'constante'])],
                 w0=86, cw=112, rh=28, size=11.5, label='Los cinco grupos de vertebrados')
    rows = [('Fartet', 'pez del Mar Menor, en peligro', AC), ('Tortuga mora', 'reptil de las sierras del sur', C2), ('Águila perdicera', 'ave rapaz de las sierras', C3), ('Caballito de mar', 'pez del Mar Menor', C4), ('Murciélagos', 'mamíferos que comen insectos', C5)]
    from ._fig import tabla
    f2 = tabla(rows, x2=135, size=12.5, label='Vertebrados protegidos de la Región')
    return [('Comparar grupos', f1, 'Aves y mamíferos mantienen la temperatura del cuerpo constante.'),
            ('Cerca de casa', f2, 'Proteger su hábitat es la mejor forma de protegerlos.')]


T = dict(
    n=10, id='vertebrados', titulo='Los animales vertebrados', bloque='Biodiversidad', saberes=['D4', 'F2'],
    objetivo='Describir las características comunes de los vertebrados y las de peces, anfibios, reptiles, aves y mamíferos, explicar sus adaptaciones y conocer especies protegidas de la Región de Murcia.',
    flash=[
        'Vertebrados: esqueleto interno con columna vertebral.',
        'Peces: branquias, aletas, escamas.',
        'Anfibios: piel húmeda, metamorfosis.',
        'Reptiles: escamas córneas, huevos con cáscara.',
        'Aves: plumas, pico; mamíferos: pelo, glándulas mamarias.',
    ],
    cero=[
        'Somos vertebrados: tenemos columna vertebral.',
        'Los vertebrados son pocos en especies, pero muy conocidos.',
        'En la Región hay especies únicas que hay que proteger.',
    ],
    fondo=[
        ('Características comunes', r'''<p>Tienen un <b>esqueleto interno</b> de hueso o cartílago con <b>columna vertebral</b> y cráneo, simetría bilateral y el cuerpo dividido en cabeza, tronco y extremidades (o aletas). Los peces, anfibios y reptiles tienen temperatura <b>variable</b> (dependen del ambiente); aves y mamíferos la mantienen <b>constante</b>.</p>'''),
        ('Los cinco grupos', r'''<p><b>Peces</b>: acuáticos, aletas, branquias y escamas; óseos (sardina, mújol) o cartilaginosos (tiburón, raya). <b>Anfibios</b>: piel desnuda y húmeda; nacen en el agua con branquias (renacuajo) y sufren <b>metamorfosis</b> (rana, sapo). <b>Reptiles</b>: piel con escamas córneas, pulmones, huevos con cáscara (lagartija, culebra, tortuga). <b>Aves</b>: plumas, pico sin dientes, alas, huesos huecos, huevos con cáscara (flamenco de las salinas de San Pedro). <b>Mamíferos</b>: pelo, glándulas mamarias, casi todos <b>vivíparos</b> (zorro, jabalí, delfín, murciélago).</p>'''),
        ('Especies protegidas', r'''<p>En la Región viven especies amenazadas como el <b>fartet</b> (pez del Mar Menor y saladares), la <b>tortuga mora</b>, el <b>águila perdicera</b> o el <b>caballito de mar</b>. Las amenazas principales son la pérdida de hábitat, la contaminación y las especies invasoras. Los espacios protegidos (Sierra Espuña, Calblanque, Salinas de San Pedro) ayudan a conservarlas.</p>
<div class="box trap"><b>Cuidado</b> El delfín y el murciélago son mamíferos, no peces ni aves.</div>'''),
    ],
    reel='bg1e-t10-vertebrados', sim=('vertebrado', 'Fichas de vertebrados', 'Elige un animal: verás su grupo, cómo respira, cómo se reproduce y una curiosidad.'),
    ejemplos=[
        dict(t='Delfín', enun='¿Por qué el delfín es un mamífero y no un pez?',
             sol='<p>Respiración, crías, temperatura.</p><p class="sol-ok">Respira con pulmones, sus crías nacen vivas y maman, y mantiene la temperatura constante.</p>'),
        dict(t='Metamorfosis', enun='Describe la metamorfosis de la rana.',
             sol='<p>Del agua a la tierra.</p><p class="sol-ok">Huevo → renacuajo con branquias y cola → le salen patas y pulmones, pierde la cola → rana adulta.</p>'),
        dict(t='Huevo', enun='¿Qué ventaja tiene el huevo con cáscara de reptiles y aves?',
             sol='<p>Independencia del agua.</p><p class="sol-ok">Protege al embrión de la desecación y permite poner huevos en tierra firme.</p>'),
    ],
    test=[
        dict(q='Los anfibios…', o=[
            ('sufren metamorfosis', True, 'Renacuajo → adulto.'),
            ('tienen plumas', False, 'Eso son aves.'),
            ('tienen escamas córneas', False, 'Eso son reptiles.'),
            ('maman', False, 'Eso son mamíferos.')]),
        dict(q='¿Qué grupos tienen temperatura constante?', o=[
            ('aves y mamíferos', True, 'Endotermos.'),
            ('peces y anfibios', False, 'No.'),
            ('reptiles y aves', False, 'Los reptiles no.'),
            ('todos', False, 'No.')]),
        dict(q='El murciélago es…', o=[
            ('un mamífero', True, 'Pelo y crías que maman.'),
            ('un ave', False, 'No tiene plumas.'),
            ('un reptil', False, 'No.'),
            ('un insecto', False, 'No.')]),
        dict(q='El fartet es…', o=[
            ('un pez protegido del Mar Menor', True, 'En peligro.'),
            ('un ave de las salinas', False, 'No.'),
            ('una planta', False, 'No.'),
            ('un reptil', False, 'No.')]),
    ],
    trucos=['Plumas = ave; pelo = mamífero.', 'Anfibio = doble vida: agua y tierra.', 'Ballenas, delfines y murciélagos: mamíferos.'],
    errores=['Llamar pez al delfín.', 'Pensar que la tortuga es anfibio.', 'Decir que todos los mamíferos son terrestres.'],
    videos=[('A6VisZhxyjI', 'Vertebrados: anfibios y reptiles (1.º ESO)', 'Víctor Blanco Gozalo')],
    mas=r'''<p>Elige una especie protegida de la Región, investiga en fuentes oficiales dónde vive y qué la amenaza, y diseña un cartel para protegerla.</p>''',
)
