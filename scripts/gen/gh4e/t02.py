from svgs import *
from ._fig import eje, tabla


def figs():
    f1 = eje([(1776, 'Independencia de EE. UU.', C2, 0), (1789, 'Toma de la Bastilla', C4, 1), (1792, 'República', C4, 2),
              (1799, 'Golpe de Napoleón', C5, 0), (1804, 'Napoleón emperador', C5, 1), (1815, 'Waterloo', MU, 2)],
             1770, 1820, label='De la independencia de EE. UU. a Waterloo')
    rows = [('Monarquía constitucional', '1789-1792: Declaración de Derechos, Constitución de 1791', AC), ('República democrática', '1792-1794: el Terror', C4),
            ('Directorio', '1795-1799: república burguesa moderada', C2), ('Napoleón', '1799-1815: consulado e imperio; Código Civil', C5)]
    f2 = tabla(rows, x2=170, size=12, label='Etapas de la Revolución francesa')
    return [('Cronología', f1, 'En pocos años se pasa de la monarquía absoluta al imperio napoleónico.'),
            ('Etapas', f2, 'La revolución se radicaliza y después vuelve a la moderación.')]


T = dict(
    n=2, id='revoluciones', titulo='Las revoluciones liberales', bloque='Sociedades y territorios', saberes=['B1', 'C1'],
    objetivo='Explicar la independencia de Estados Unidos, las causas, etapas y consecuencias de la Revolución francesa, el Imperio napoleónico y las oleadas revolucionarias del siglo XIX.',
    flash=[
        '1776: independencia de EE. UU.; 1787: primera Constitución escrita moderna.',
        '1789: Estados Generales, Asamblea Nacional, toma de la Bastilla, Declaración de Derechos.',
        'Etapas: monarquía constitucional, república (Terror), Directorio, Napoleón.',
        'Liberalismo: soberanía nacional, división de poderes, derechos, constitución.',
        'Oleadas de 1820, 1830 y 1848; nacionalismo: unificación de Italia y Alemania.',
    ],
    cero=[
        'A finales del siglo XVIII, la gente empezó a exigir derechos y leyes iguales para todos.',
        'En Francia, el pueblo derribó la monarquía absoluta.',
        'De ahí nacen las constituciones y los derechos que hoy damos por normales.',
    ],
    fondo=[
        ('Estados Unidos', r'''<p>Las trece colonias británicas se rebelaron contra los impuestos decididos sin su representación. En 1776 declararon la independencia, inspirada en Locke. La Constitución de 1787 creó una república federal con división de poderes.</p>'''),
        ('La Revolución francesa', r'''<p>Causas: crisis económica, hambre, ideas ilustradas y una monarquía en bancarrota. En 1789 el tercer estado se proclamó <b>Asamblea Nacional</b>, el pueblo tomó la <b>Bastilla</b> y se aprobó la <b>Declaración de los Derechos del Hombre y del Ciudadano</b>. En 1792 se proclamó la república; Robespierre impuso el <b>Terror</b>. Tras el Directorio, <b>Napoleón</b> tomó el poder (1799), se coronó emperador (1804) y extendió por Europa el Código Civil, hasta su derrota en Waterloo (1815). Olympe de Gouges reclamó los mismos derechos para las mujeres.</p>'''),
        ('Restauración y revoluciones', r'''<p>El Congreso de Viena (1815) restauró el absolutismo, pero el <b>liberalismo</b> y el <b>nacionalismo</b> provocaron revoluciones en 1820, 1830 y 1848. En la segunda mitad del siglo se unificaron Italia (1861-1870) y Alemania (1871).</p>
<div class="box trap"><b>Cuidado</b> Liberalismo no es democracia: muchos liberales defendían el sufragio censitario (solo votaban los ricos).</div>'''),
    ],
    reel='gh4-t2-revoluciones', sim=('revolucion', 'Ordena la revolución', 'Pon en orden los acontecimientos de 1776 a 1815 y descubre qué ocurrió en cada uno.'),
    ejemplos=[
        dict(t='Fuente', enun='«Los hombres nacen y permanecen libres e iguales en derechos» (1789). ¿De qué documento es y qué principio defiende?',
             sol='<p>Declaración de los Derechos del Hombre y del Ciudadano; igualdad ante la ley frente a los privilegios estamentales.</p><p class="sol-ok">Igualdad y libertad.</p>'),
        dict(t='Causas', enun='Cita tres causas de la Revolución francesa.',
             sol='<p>Crisis financiera de la monarquía, malas cosechas y hambre, difusión de ideas ilustradas y descontento de la burguesía.</p><p class="sol-ok">Económicas, sociales e ideológicas.</p>'),
        dict(t='Napoleón', enun='¿Por qué se dice que Napoleón extendió la revolución por Europa?',
             sol='<p>Con sus conquistas difundió el Código Civil, la igualdad ante la ley y el fin de los privilegios feudales, aunque gobernó de forma autoritaria.</p><p class="sol-ok">Exportó principios revolucionarios.</p>'),
    ],
    test=[
        dict(q='La toma de la Bastilla fue en…', o=[
            ('1789', True, '14 de julio.'),
            ('1776', False, 'Independencia de EE. UU.'),
            ('1815', False, 'Waterloo.'),
            ('1848', False, 'Oleada revolucionaria.')]),
        dict(q='El Terror se asocia con…', o=[
            ('Robespierre', True, 'República jacobina.'),
            ('Napoleón', False, 'Vino después.'),
            ('Luis XVI', False, 'Fue ejecutado en 1793.'),
            ('Montesquieu', False, 'Murió en 1755.')]),
        dict(q='El sufragio censitario permitía votar…', o=[
            ('solo a los hombres con cierta riqueza', True, 'Por renta o propiedades.'),
            ('a todos los adultos', False, 'Eso es universal.'),
            ('solo a los nobles', False, 'No.'),
            ('a las mujeres', False, 'No.')]),
        dict(q='Alemania se unificó en…', o=[
            ('1871', True, 'Imperio alemán.'),
            ('1789', False, 'No.'),
            ('1815', False, 'No.'),
            ('1914', False, 'No.')]),
    ],
    trucos=['Recuerda 1776-1789-1815 como tres pilares.', 'Asocia cada etapa con un color y un líder.', 'Liberal ≠ demócrata en el siglo XIX.'],
    errores=['Pensar que la Revolución dio el voto a todos.', 'Confundir Asamblea Nacional y Estados Generales.', 'Olvidar a las mujeres revolucionarias.'],
    videos=[('DBDLXLvySE4', 'La Revolución francesa, resumen en 10 minutos', 'Clases Particulares en Ávila')],
    mas=r'''<p>Lee la Declaración de Derechos de 1789 y la de Olympe de Gouges (1791). ¿Qué derechos reclama ella que faltaban en la primera?</p>''',
)
