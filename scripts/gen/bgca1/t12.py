from svgs import *
from ._fig import tabla


def figs():
    P = Plot(430, 250, (0, 6.2), (0, 70), pad=38)
    P.axes(xt=[0, 1, 2, 3, 4, 5, 6], yt=[0, 32, 64], xl='horas', yl='bacterias')
    P.curve(lambda t: 2 ** (t / (1 / 3)) if t <= 2 else 64, 0, 6, C5, 3)
    P.dot(2, 64, C4, 5, 'una sola bacteria → 64 en 2 h', dx=8, dy=-10)
    P.label(4.3, 56, 'falta de nutrientes: fase estacionaria', FG, 11, 'middle')
    f1 = P.render('Crecimiento bacteriano con una división cada 20 minutos')
    rows = [('Bacterias', 'procariotas: descomponedoras, fijadoras, patógenas', C5), ('Protoctistas', 'algas y protozoos', C3), ('Hongos', 'levaduras y mohos', C4),
            ('Virus', 'acelulares: ADN o ARN + cápsida', AC), ('Viroides y priones', 'ARN desnudo; proteínas mal plegadas', C2)]
    f2 = tabla(rows, x2=150, size=13, label='Microorganismos y formas acelulares')
    return [('Crecimiento', f1, 'Esquema: en el laboratorio la población se estabiliza al agotarse los nutrientes.'),
            ('Tipos', f2, 'Los virus solo se reproducen dentro de una célula.')]


T = dict(
    n=12, id='microorganismos', titulo='Microorganismos y formas acelulares', bloque='Microorganismos y formas acelulares', saberes=['G1'],
    objetivo='Clasificar los microorganismos y las formas acelulares, explicar su papel en los ecosistemas, sus aplicaciones biotecnológicas y las enfermedades infecciosas.',
    flash=[
        'Microorganismos: bacterias, protoctistas unicelulares, hongos microscópicos.',
        'Virus: acelulares, parásitos obligados (ciclo lítico y lisogénico).',
        'Papel ecológico: descomposición, ciclos del nitrógeno y carbono, simbiosis.',
        'Usos: pan, vino, yogur, antibióticos, insulina, depuración de aguas.',
        'Antibióticos contra bacterias, no contra virus; resistencia por mal uso.',
    ],
    cero=[
        'Los microbios están en todas partes, también dentro de nosotros.',
        'La mayoría son inofensivos o útiles; algunos causan enfermedades.',
        'Los virus no son células: necesitan una para multiplicarse.',
    ],
    fondo=[
        ('Tipos de microorganismos', r'''<p>Las <b>bacterias</b> son procariotas: sin núcleo, con pared de peptidoglucano, un cromosoma circular y a menudo plásmidos. Se dividen por bipartición, muy rápido: algunas cada 20 minutos. Las <b>arqueas</b> viven en ambientes extremos. Los <b>protoctistas</b> incluyen algas unicelulares y protozoos. Los <b>hongos</b> microscópicos son levaduras y mohos.</p>'''),
        ('Formas acelulares', r'''<p>Los <b>virus</b> tienen material genético (ADN o ARN) dentro de una cápsida de proteínas, a veces con envoltura. Solo se multiplican dentro de una célula: en el <b>ciclo lítico</b> la destruyen; en el <b>lisogénico</b> se integran en su ADN y quedan latentes. Los <b>viroides</b> son pequeñas moléculas de ARN que infectan plantas. Los <b>priones</b> son proteínas mal plegadas que transmiten su forma anómala (encefalopatía espongiforme).</p>'''),
        ('Papel ecológico y aplicaciones', r'''<p>Descomponen la materia orgánica y cierran los ciclos; fijan nitrógeno; forman simbiosis (microbiota intestinal, líquenes). En <b>biotecnología</b>: fermentaciones (pan y cerveza con levaduras, yogur con bacterias lácticas), antibióticos (penicilina, descubierta por Fleming en 1928), insulina por ingeniería genética, depuración de aguas residuales y biorremediación de suelos contaminados, por ejemplo con metales en antiguas zonas mineras.</p>'''),
        ('Enfermedades infecciosas', r'''<p>Bacterias (tuberculosis, salmonelosis), virus (gripe, covid-19, sarampión), hongos (pie de atleta), protozoos (malaria). Se previenen con higiene, potabilización del agua y <b>vacunas</b>. Los <b>antibióticos</b> solo actúan contra bacterias; su mal uso selecciona bacterias resistentes, un grave problema de salud mundial.</p>
<div class="box trap"><b>Cuidado</b> Tomar antibióticos para un resfriado (vírico) no sirve y favorece las resistencias.</div>'''),
    ],
    reel='bg1-t12-microbios', sim=('bacterias', 'Cultivo de bacterias', 'Elige el tiempo de duplicación y las horas de cultivo: verás crecer la población y por qué una infección o un alimento mal conservado avanzan tan rápido.'),
    ejemplos=[
        dict(t='Crecimiento', enun='Una bacteria se divide cada 20 min. ¿Cuántas habrá a las 3 h si partimos de una?',
             sol=r'''<p>3 h = 9 divisiones: \(2^9 = 512\).</p><p class="sol-ok">512 bacterias.</p>'''),
        dict(t='¿Seres vivos?', enun='¿Por qué se dice que los virus están en la frontera de la vida?',
             sol=r'''<p class="sol-ok">No tienen metabolismo propio ni estructura celular y solo se reproducen dentro de una célula, aunque tienen material genético y evolucionan.</p>'''),
        dict(t='Resistencias', enun='Explica cómo aparecen bacterias resistentes a un antibiótico.',
             sol=r'''<p class="sol-ok">Por selección natural: si alguna bacteria tiene una mutación que la protege, sobrevive al tratamiento y se multiplica; el uso innecesario o incompleto lo favorece.</p>'''),
    ],
    test=[
        dict(q='Las bacterias son…', o=[('procariotas', True, 'Sin núcleo.'), ('eucariotas', False, 'No.'), ('acelulares', False, 'Virus.'), ('hongos', False, 'No.')]),
        dict(q='En el ciclo lisogénico el virus…', o=[('se integra en el ADN de la célula', True, 'Latente.'), ('destruye la célula enseguida', False, 'Lítico.'), ('hace fotosíntesis', False, 'No.'), ('se divide por bipartición', False, 'No.')]),
        dict(q='La penicilina la descubrió…', o=[('Fleming', True, '1928.'), ('Pasteur', False, 'No.'), ('Koch', False, 'No.'), ('Jenner', False, 'Vacuna.')]),
        dict(q='Los priones son…', o=[('proteínas mal plegadas infecciosas', True, 'Sin ácido nucleico.'), ('virus de ARN', False, 'No.'), ('bacterias', False, 'No.'), ('hongos', False, 'No.')]),
    ],
    trucos=['Divisiones = tiempo / tiempo de duplicación; población = 2^divisiones.', 'Antibióticos: solo bacterias.', 'Virus, viroides, priones: de más a menos complejo.'],
    errores=['Usar antibióticos contra virus.', 'Decir que todos los microbios son patógenos.', 'Confundir lítico y lisogénico.'],
    videos=[('rycb9KZiLwk','Ciclo lítico y lisogénico de los virus','Clases Manuel de las Heras')],
    mas=r'''<p>Haz yogur casero con leche y una cucharada de yogur natural: ¿qué bacterias trabajan y qué hacen con la lactosa?</p>''',
)
