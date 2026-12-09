from svgs import *
from ._fig import eje, tabla


def figs():
    f1 = tabla([('1808 Dalton', 'esferas macizas e indivisibles', MU), ('1897 Thomson', 'descubre el electrón: «pudin de pasas»', C2), ('1911 Rutherford', 'núcleo pequeño y positivo; electrones alrededor', C4),
                ('1913 Bohr', 'electrones en niveles de energía', AC), ('h. 1926 actual', 'orbitales: zonas de probabilidad', C6)], x2=130, size=12.5, label='Evolución de los modelos atómicos')
    rows = [('Grupo 1', 'alcalinos: 1 e⁻ de valencia (Na, K)', C4), ('Grupo 2', 'alcalinotérreos: 2 e⁻ (Mg, Ca)', C3), ('Grupos 3-12', 'metales de transición (Fe, Cu, Zn)', MU),
            ('Grupo 17', 'halógenos: 7 e⁻ (F, Cl)', C2), ('Grupo 18', 'gases nobles: capa llena', C6), ('Periodo', 'nº de capas ocupadas', AC)]
    f2 = tabla(rows, x2=110, size=12.5, label='Organización del sistema periódico')
    return [('Modelos atómicos', f1, 'Cada modelo corrigió al anterior con nuevos experimentos.'),
            ('Sistema periódico', f2, 'Los elementos de un grupo tienen propiedades parecidas.')]


T = dict(
    n=4, id='atomo', titulo='El átomo y el sistema periódico', bloque='La materia', saberes=['B1', 'A1'],
    objetivo='Describir la evolución de los modelos atómicos, calcular partículas a partir de Z y A, escribir configuraciones electrónicas y relacionarlas con la posición y las propiedades de los elementos en el sistema periódico.',
    flash=[
        'Z (número atómico) = protones; A (número másico) = protones + neutrones.',
        'Isótopos: mismo Z y distinto A (carbono-12 y carbono-14).',
        'Iones: el átomo gana (anión) o pierde (catión) electrones.',
        'Configuración electrónica: diagrama de Moeller (1s 2s 2p 3s 3p 4s 3d…).',
        'Los electrones de valencia deciden el grupo y el comportamiento químico.',
    ],
    cero=[
        'Toda la materia está formada por átomos.',
        'El átomo tiene un núcleo con protones y neutrones, y electrones alrededor.',
        'La tabla periódica ordena los elementos por su número de protones.',
    ],
    fondo=[
        ('Modelos atómicos', r'''<p><b>Dalton</b> imaginó átomos como esferas indivisibles. <b>Thomson</b> descubrió el electrón (1897) y propuso un átomo con cargas negativas incrustadas. <b>Rutherford</b> (1911) bombardeó una lámina de oro y dedujo que casi toda la masa está en un <b>núcleo</b> diminuto y positivo. <b>Bohr</b> (1913) situó los electrones en niveles de energía. El modelo actual habla de <b>orbitales</b>: zonas donde es probable encontrar el electrón.</p>'''),
        ('Partículas y configuración', r'''<p>Un átomo neutro tiene tantos electrones como protones (Z). Los neutrones son A − Z. Los electrones se colocan en niveles y subniveles (s, p, d, f) por orden de energía siguiendo el <b>diagrama de Moeller</b>: 1s² 2s² 2p⁶ 3s² 3p⁶ 4s² 3d¹⁰… Ejemplo: el cloro (Z = 17) es 1s² 2s² 2p⁶ 3s² 3p⁵, con 7 electrones de valencia.</p>'''),
        ('El sistema periódico', r'''<p>Mendeléiev (1869) ordenó los elementos y dejó huecos para los que faltaban. Hoy se ordenan por Z en 7 <b>periodos</b> (filas) y 18 <b>grupos</b> (columnas). Los metales están a la izquierda y tienden a perder electrones; los no metales, a la derecha, a ganarlos; los gases nobles casi no reaccionan. En la Sierra Minera de Cartagena-La Unión se extrajeron durante siglos plomo, zinc y plata.</p>
<div class="box trap"><b>Cuidado</b> En la configuración, el 4s se llena antes que el 3d.</div>'''),
    ],
    reel='fq2-t4-atomo', sim=('configuracion', 'Configuración electrónica', 'Mueve Z y verás la configuración, el diagrama de orbitales con flechas, el periodo, el grupo y el bloque del elemento.'),
    ejemplos=[
        dict(t='Partículas', enun='¿Cuántos protones, neutrones y electrones tiene el ion ²³Na⁺ (Z = 11)?',
             sol='<p>Protones 11; neutrones 23 − 11 = 12; electrones 11 − 1 = 10.</p><p class="sol-ok">11 p, 12 n, 10 e⁻.</p>'),
        dict(t='Configuración', enun='Escribe la configuración del calcio (Z = 20) y di su grupo y periodo.',
             sol='<p>1s² 2s² 2p⁶ 3s² 3p⁶ 4s². Último nivel 4 → periodo 4; 2 electrones de valencia → grupo 2.</p><p class="sol-ok">Periodo 4, grupo 2.</p>'),
        dict(t='Notación científica', enun='El radio de un átomo es unos 0,000 000 000 1 m. Exprésalo en notación científica.',
             sol='<p>1 · 10⁻¹⁰ m (100 picómetros).</p><p class="sol-ok">10⁻¹⁰ m.</p>'),
    ],
    test=[
        dict(q='Dos isótopos de un elemento tienen distinto…', o=[
            ('número de neutrones', True, 'Mismo Z, distinto A.'),
            ('número de protones', False, 'Serían otro elemento.'),
            ('símbolo', False, 'No.'),
            ('grupo', False, 'No.')]),
        dict(q='El núcleo atómico lo descubrió…', o=[
            ('Rutherford', True, 'Con la lámina de oro.'),
            ('Dalton', False, 'Átomos indivisibles.'),
            ('Thomson', False, 'Descubrió el electrón.'),
            ('Mendeléiev', False, 'Tabla periódica.')]),
        dict(q='Un catión se forma cuando el átomo…', o=[
            ('pierde electrones', True, 'Queda positivo.'),
            ('gana electrones', False, 'Es un anión.'),
            ('pierde protones', False, 'Cambiaría de elemento.'),
            ('gana neutrones', False, 'Es un isótopo.')]),
        dict(q='Los gases nobles están en el grupo…', o=[
            ('18', True, 'Capa de valencia llena.'),
            ('1', False, 'Alcalinos.'),
            ('17', False, 'Halógenos.'),
            ('2', False, 'Alcalinotérreos.')]),
    ],
    trucos=['Z = protones = electrones (si es neutro).', 'Neutrones = A − Z.', 'Grupo 1-2: valencia = grupo; grupos 13-18: valencia = grupo − 10.'],
    errores=['Restar protones al formar un ion.', 'Llenar el 3d antes que el 4s.', 'Confundir periodo con grupo.'],
    videos=[('F9zob3ZDAFg', 'Configuración electrónica desde cero: diagrama de Moeller', 'Moléculas y Manzanas')],
    mas=r'''<p>Busca la historia de la minería en la Sierra Minera de Cartagena-La Unión: ¿qué elementos se extraían y de qué minerales?</p>''',
)
