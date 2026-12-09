from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(1776, 'Independencia EE. UU.', C4, 0), (1787, 'Constitución EE. UU.', C4, 1), (1789, 'Bastilla', AC, 2),
              (1793, 'Terror', C5, 3), (1799, 'golpe de Napoleón', C3, 0), (1804, 'Emperador', C3, 1), (1815, 'Waterloo', C2, 2)], 1770, 1820, w=520,
             label='Cronología de las revoluciones atlánticas')
    rows = [('Estados Generales', 'mayo de 1789', MU), ('Asamblea Nacional', '1789-1791: Declaración de Derechos', AC), ('Monarquía constitucional', '1791-1792', C2),
            ('Convención', '1792-1795: república, Terror', C5), ('Directorio', '1795-1799: burguesía moderada', C3), ('Napoleón', '1799-1815: Consulado e Imperio', C4)]
    f2 = tabla(rows, x2=205, size=12.5, label='Fases de la Revolución francesa')
    return [('Cronología', f1, 'En 40 años, el Antiguo Régimen se derrumba a ambos lados del Atlántico.'),
            ('Fases', f2, 'De la monarquía constitucional a la república radical y al imperio.')]


T = dict(
    n=2, id='revoluciones', titulo='La independencia de EE. UU. y la Revolución francesa', bloque='Sociedades en el tiempo', saberes=['A2', 'C1'],
    objetivo='Explicar las causas, fases y consecuencias de la independencia de Estados Unidos y de la Revolución francesa, y valorar su aportación a los derechos y la democracia.',
    flash=[
        '1776: Declaración de Independencia de EE. UU.; 1787: Constitución federal.',
        '14 de julio de 1789: toma de la Bastilla.',
        'Declaración de los Derechos del Hombre y del Ciudadano (agosto de 1789).',
        'Convención y Terror (1793-1794), con Robespierre.',
        'Napoleón extiende por Europa el Código Civil (1804) y los principios liberales.',
    ],
    cero=[
        'Las trece colonias británicas se rebelaron contra impuestos sin representación.',
        'En Francia, la crisis económica y las ideas ilustradas acabaron con el Antiguo Régimen.',
        'Libertad, igualdad y fraternidad: el lema de la revolución.',
    ],
    fondo=[
        ('La independencia de Estados Unidos', r'''<p>Las trece colonias rechazaron los impuestos británicos aprobados sin su representación. Tras la guerra (1775-1783), con ayuda de Francia y España, nació la primera república federal con una <b>Constitución</b> escrita (1787), separación de poderes y, después, una declaración de derechos. Pero mantuvo la esclavitud y excluyó a mujeres e indígenas.</p>'''),
        ('Causas de la Revolución francesa', r'''<p>Hubo una <b>crisis financiera</b> (deudas de guerra), malas cosechas y pan caro, el rechazo de los privilegiados a pagar impuestos y la difusión de la Ilustración. Luis XVI convocó los <b>Estados Generales</b> (mayo de 1789); el tercer estado se proclamó <b>Asamblea Nacional</b> y el pueblo de París tomó la Bastilla.</p>'''),
        ('Fases', r'''<p>La Asamblea abolió los privilegios feudales, aprobó la <b>Declaración de Derechos</b> y la Constitución de 1791 (monarquía constitucional, sufragio censitario). Tras el intento de huida del rey, se proclamó la república (1792); Luis XVI fue ejecutado en 1793. La <b>Convención jacobina</b> impuso el Terror. Después, el Directorio y finalmente <b>Napoleón</b>, que se coronó emperador en 1804 y conquistó gran parte de Europa hasta su derrota en Waterloo (1815). En España, la invasión napoleónica provocó la Guerra de la Independencia y la Constitución de Cádiz (1812).</p>'''),
        ('Legado y límites', r'''<p>Fin de la sociedad estamental, soberanía nacional, igualdad ante la ley, separación de poderes y derechos individuales. Sin embargo, las mujeres quedaron fuera: <b>Olympe de Gouges</b> escribió la Declaración de los Derechos de la Mujer y la Ciudadana (1791) y fue guillotinada en 1793.</p>
<div class="box trap"><b>Cuidado</b> El sufragio de 1791 era censitario: solo votaban los hombres con cierta renta.</div>'''),
    ],
    reel='hm1-t2-revolucion', sim=('revolucion', 'Ordena la revolución', 'Pon en orden los acontecimientos de 1776 a 1815 y descubre qué ocurrió en cada uno.'),
    ejemplos=[
        dict(t='Causas', enun='Clasifica las causas: deuda del Estado, ideas de Rousseau, malas cosechas de 1788, privilegios fiscales.',
             sol=r'''<p class="sol-ok">Económicas: deuda y cosechas. Sociales: privilegios. Ideológicas: Ilustración.</p>'''),
        dict(t='Fuente', enun='«Los hombres nacen y permanecen libres e iguales en derechos» (art. 1, 1789). ¿Qué principio expresa y contra qué va?',
             sol=r'''<p class="sol-ok">La igualdad jurídica; va contra la sociedad estamental y sus privilegios.</p>'''),
        dict(t='Comparar', enun='¿Qué tienen en común la Constitución de EE. UU. (1787) y la francesa de 1791?',
             sol=r'''<p class="sol-ok">Ambas son constituciones escritas con soberanía nacional y separación de poderes; ninguna dio el voto a las mujeres.</p>'''),
    ],
    test=[
        dict(q='La Bastilla fue tomada el…', o=[('14 de julio de 1789', True, 'Fiesta nacional francesa.'), ('4 de julio de 1776', False, 'EE. UU.'), ('1793', False, 'Terror.'), ('1804', False, 'Imperio.')]),
        dict(q='El Terror se asocia a…', o=[('Robespierre y la Convención jacobina', True, '1793-1794.'), ('Napoleón', False, 'No.'), ('Luis XVI', False, 'No.'), ('el Directorio', False, 'Moderado.')]),
        dict(q='Olympe de Gouges reclamó…', o=[('los derechos de las mujeres', True, '1791.'), ('la vuelta del rey', False, 'No.'), ('el imperio', False, 'No.'), ('la esclavitud', False, 'No.')]),
        dict(q='Napoleón fue derrotado definitivamente en…', o=[('Waterloo, 1815', True, 'Congreso de Viena.'), ('Trafalgar, 1805', False, 'Batalla naval.'), ('Bailén, 1808', False, 'Derrota en España, no definitiva.'), ('Austerlitz', False, 'Victoria suya.')]),
    ],
    trucos=['Fases: Asamblea → Convención → Directorio → Napoleón.', 'Une cada fase con su tipo de sufragio.', 'Relaciona con la Constitución de Cádiz (1812).'],
    errores=['Decir que la revolución dio derechos a todos.', 'Confundir 1776 y 1789.', 'Situar el Terror en la monarquía constitucional.'],
    videos=[('DBDLXLvySE4','La Revolución francesa, resumen en 10 minutos','Clases Particulares en Ávila')],
    mas=r'''<p>Lee la Declaración de 1789 y la de Olympe de Gouges (1791). Compara un artículo de cada una.</p>''',
)
