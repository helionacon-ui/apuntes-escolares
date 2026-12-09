from svgs import *
from ._fig import tabla


def figs():
    f1 = tabla([('1469', 'boda de Isabel y Fernando', AC), ('1492', 'Granada, América y expulsión de los judíos', C2), ('1516', 'Carlos I, rey', C3),
                ('1521', 'derrota comunera en Villalar', C4), ('1556', 'Felipe II, rey', C5), ('1571', 'victoria de Lepanto', C6), ('1580', 'unión con Portugal', C3),
                ('1588', 'fracasa la Armada Invencible', AC)], x2=80, size=12.5, label='Los Reyes Católicos y los Austrias mayores')
    rows = [('Reyes Católicos', 'unión dinástica, Granada, América', AC), ('Carlos I (V)', 'imperio europeo; Francia, turcos, luteranos', C2),
            ('Felipe II', 'Madrid, El Escorial, Portugal', C3), ('Gobierno', 'consejos, virreyes, secretarios', C4),
            ('Economía', 'plata americana, inflación, bancarrotas', C5), ('Región', 'Cartagena, base de galeras', C6)]
    f2 = tabla(rows, x2=130, size=12.5, label='La Monarquía Hispánica')
    return [('Cronología', f1, 'En el siglo XVI la Monarquía Hispánica fue la mayor potencia de Europa.'),
            ('Reyes y gobierno', f2, 'Un imperio «donde no se ponía el sol»: territorios en Europa, América y Asia (Filipinas).')]


T = dict(
    n=10, id='austrias-mayores', titulo='Reyes Católicos y Austrias mayores', bloque='Sociedades y territorios: la Edad Moderna', saberes=['B3', 'B5'],
    objetivo='Explicar la formación de la Monarquía Hispánica con los Reyes Católicos, el imperio de Carlos I y Felipe II, sus instituciones, conflictos y economía, y el papel de Cartagena y del Reino de Murcia.',
    flash=[
        'Reyes Católicos: unión dinástica de Castilla y Aragón (1469), toma de Granada y llegada a América (1492).',
        'Monarquía autoritaria: Santa Hermandad, ejército permanente, Inquisición.',
        'Carlos I (1516-1556): heredó Castilla, Aragón, América, Países Bajos y el Imperio alemán.',
        'Felipe II (1556-1598): Madrid capital, Lepanto (1571), unión con Portugal (1580), Armada Invencible (1588).',
        'Gobierno polisinodial: consejos; virreyes en los reinos.',
    ],
    cero=[
        'España aún no era un Estado único: cada reino mantenía sus leyes.',
        'La plata de América pagaba las guerras.',
        'Felipe II reinó sobre territorios en cuatro continentes.',
    ],
    fondo=[
        ('Los Reyes Católicos', r'''<p>Isabel de Castilla y Fernando de Aragón se casaron en 1469: fue una <b>unión dinástica</b>, no de leyes. Reforzaron el poder real frente a la nobleza, crearon la <b>Santa Hermandad</b> y la <b>Inquisición</b>, conquistaron <b>Granada</b> (1492), expulsaron a los judíos que no se convirtieron, patrocinaron a Colón y, tras la muerte de Isabel, Fernando incorporó Navarra (1512). Su política matrimonial los unió con Portugal, Inglaterra y los Habsburgo.</p>'''),
        ('Carlos I', r'''<p>Nieto de los Reyes Católicos y del emperador Maximiliano, reunió una herencia enorme y fue elegido emperador (<b>Carlos V</b>). Al principio se enfrentó a las <b>Comunidades</b> de Castilla (derrotadas en Villalar, 1521) y a las <b>Germanías</b> de Valencia y Mallorca. Luchó contra Francia, contra los turcos y contra los príncipes luteranos. Abdicó en 1556 y se retiró a Yuste.</p>'''),
        ('Felipe II', r'''<p>Fijó la corte en <b>Madrid</b> (1561) y construyó <b>El Escorial</b>. Venció a los turcos en <b>Lepanto</b> (1571), heredó <b>Portugal</b> (1580) y fracasó con la <b>Armada Invencible</b> contra Inglaterra (1588). Se rebelaron los Países Bajos. Gobernaba con <b>consejos</b> y secretarios; la plata americana no evitó varias <b>bancarrotas</b>. <b>Cartagena</b> fue base de las galeras reales en el Mediterráneo y se fortificó contra los ataques berberiscos.</p>
<div class="box trap"><b>Cuidado</b> Carlos I de España y Carlos V de Alemania son la misma persona.</div>'''),
    ],
    reel='gh3-t10-austrias', sim=('austrias', 'Ordena el reinado', 'Coloca los acontecimientos de los Reyes Católicos, Carlos I y Felipe II en orden.'),
    ejemplos=[
        dict(t='Unión dinástica', enun='¿Por qué se dice que con los Reyes Católicos no nació todavía un Estado español unificado?',
             sol='<p>Mira leyes e instituciones.</p><p class="sol-ok">Porque Castilla y Aragón compartían reyes, pero cada reino conservó sus leyes, Cortes, moneda e instituciones.</p>'),
        dict(t='Herencia', enun='Explica de quién heredó Carlos I cada parte de sus territorios.',
             sol='<p>Cuatro abuelos.</p><p class="sol-ok">De Isabel, Castilla y América; de Fernando, Aragón con Nápoles y Sicilia; de María de Borgoña, los Países Bajos; de Maximiliano, Austria y la opción al Imperio.</p>'),
        dict(t='Cartagena', enun='¿Qué papel tuvo Cartagena en la política mediterránea de los Austrias?',
             sol='<p>Puerto natural protegido.</p><p class="sol-ok">Fue base de galeras y punto de embarque de tropas hacia Italia y el norte de África, por lo que se reforzaron sus defensas.</p>'),
    ],
    test=[
        dict(q='La toma de Granada fue en…', o=[
            ('1492', True, 'Fin de al-Ándalus.'),
            ('1469', False, 'Boda de los reyes.'),
            ('1516', False, 'Carlos I.'),
            ('1571', False, 'Lepanto.')]),
        dict(q='La batalla de Lepanto enfrentó a la Monarquía Hispánica contra…', o=[
            ('el Imperio otomano', True, 'Victoria cristiana en 1571.'),
            ('Inglaterra', False, 'Eso fue en 1588.'),
            ('Francia', False, 'No.'),
            ('Portugal', False, 'No.')]),
        dict(q='Los comuneros se rebelaron contra…', o=[
            ('Carlos I', True, 'Derrotados en Villalar, 1521.'),
            ('Felipe II', False, 'No.'),
            ('los Reyes Católicos', False, 'No.'),
            ('Felipe IV', False, 'No.')]),
        dict(q='El sistema de gobierno de los Austrias se basaba en…', o=[
            ('los consejos', True, 'Sistema polisinodial.'),
            ('un parlamento elegido', False, 'No.'),
            ('ministerios modernos', False, 'Eso llega después.'),
            ('asambleas populares', False, 'No.')]),
    ],
    trucos=['1469 boda, 1492 Granada y América, 1516 Carlos, 1556 Felipe.', 'Carlos I = Carlos V.', 'Felipe II: Madrid, Escorial, Lepanto, Portugal, Invencible.'],
    errores=['Decir que los Reyes Católicos unificaron las leyes.', 'Confundir Lepanto y la Armada Invencible.', 'Olvidar los territorios europeos.'],
    videos=[('yTWoWOcUODg', 'La Edad Moderna: Reyes Católicos y Austrias', 'La cuna de Halicarnaso'), ('dUrgyGffHgw', 'Los Reyes Católicos y el reino nazarí de Granada', 'Pero eso es otra Historia')],
    mas=r'''<p>Visita la muralla de Felipe II o el museo naval de Cartagena (o busca su información) y anota qué elementos defensivos del siglo XVI se conservan.</p>''',
)
