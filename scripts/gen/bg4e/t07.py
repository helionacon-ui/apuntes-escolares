from svgs import *
from ._fig import rejilla, tabla


def figs():
    filas = [('Causa del cambio', ['necesidad y uso', 'variación al azar']), ('Mecanismo', ['herencia de lo adquirido', 'selección natural']), ('Jirafa', ['estira el cuello y lo hereda', 'sobreviven las de cuello largo']),
             ('Hoy', ['descartada', 'base de la teoría actual'])]
    f1 = rejilla(['Lamarck', 'Darwin'], filas, w0=110, cw=165, rh=28, size=11.5, label='Lamarck frente a Darwin')
    rows = [('Fósiles', 'formas de transición (Archaeopteryx)', C3), ('Anatomía', 'órganos homólogos (brazo, ala, aleta)', AC), ('Embriología', 'embriones parecidos en vertebrados', C2),
            ('Biogeografía', 'especies de islas parecidas al continente', C5), ('Molecular', 'ADN más parecido en especies cercanas', C6)]
    f2 = tabla(rows, x2=110, size=12.5, label='Pruebas de la evolución')
    return [('Teorías', f1, 'Darwin explicó el cómo: la selección natural.'),
            ('Pruebas', f2, 'Varias disciplinas independientes apuntan a lo mismo.')]


T = dict(
    n=7, id='evolucion', titulo='El origen de la vida y la evolución', bloque='Genética y evolución', saberes=['E2', 'C1'],
    objetivo='Exponer hipótesis sobre el origen del universo y de la vida, comparar las teorías de Lamarck y Darwin, explicar la selección natural y la síntesis moderna, y analizar las pruebas de la evolución y la evolución humana.',
    flash=[
        'Universo: Big Bang hace unos 13 800 millones de años; Tierra: unos 4 600 millones.',
        'Origen de la vida: evolución química (experimento de Miller, 1953); primeras células hace más de 3 500 millones de años.',
        'Lamarck: herencia de caracteres adquiridos (descartada).',
        'Darwin y Wallace: variación + lucha por la existencia + selección natural.',
        'Síntesis moderna: mutaciones y recombinación dan variedad; la selección la filtra.',
    ],
    cero=[
        'Las especies cambian a lo largo de muchas generaciones.',
        'Los individuos mejor adaptados a su ambiente dejan más descendientes.',
        'Así, poco a poco, aparecen especies nuevas.',
    ],
    fondo=[
        ('Origen del universo y de la vida', r'''<p>Según la teoría del <b>Big Bang</b>, el universo se expande desde hace unos 13 800 millones de años. El sistema solar se formó hace unos 4 600 millones. Oparin y Haldane propusieron que en la Tierra primitiva se formaron moléculas orgánicas a partir de gases y energía; en 1953 <b>Miller</b> obtuvo aminoácidos en el laboratorio simulando esas condiciones. Las primeras células (procariotas) aparecieron hace más de 3 500 millones de años.</p>'''),
        ('Lamarck y Darwin', r'''<p><b>Lamarck</b> (1809) pensaba que los órganos se desarrollan con el uso y que esos cambios se heredan. Hoy sabemos que no es así. <b>Darwin</b> (y Wallace) propusieron en 1859 la <b>selección natural</b>: en una población hay variación; nacen más individuos de los que pueden sobrevivir; los que tienen rasgos ventajosos sobreviven y se reproducen más, y transmiten esos rasgos. La <b>síntesis moderna</b> añadió la genética: la variación procede de mutaciones y recombinación.</p>'''),
        ('Pruebas y evolución humana', r'''<p>Las pruebas vienen de los fósiles, la anatomía comparada, la embriología, la biogeografía y el ADN. La evolución humana pasó por <i>Australopithecus</i>, <i>Homo habilis</i>, <i>Homo erectus</i> y otras especies. En la Región de Murcia, la <b>Cueva Victoria</b> (Cartagena) ha dado fósiles de hace más de 800 000 años, y la <b>Sima de las Palomas</b> (Torre-Pacheco) restos neandertales.</p>
<div class="box trap"><b>Cuidado</b> No descendemos de los chimpancés: compartimos con ellos un antepasado común.</div>'''),
    ],
    reel='bg4-t7-evolucion', sim=('seleccion', 'Selección natural en directo', 'Elige el color de los troncos y la presión de los pájaros, y observa cómo cambia generación a generación la proporción de escarabajos claros y oscuros.'),
    ejemplos=[
        dict(t='Explicar', enun='Explica según Darwin por qué hay bacterias resistentes a los antibióticos.',
             sol='<p>En una población de bacterias algunas tienen por azar una mutación de resistencia. El antibiótico mata a las demás; las resistentes sobreviven y se multiplican.</p><p class="sol-ok">Selección natural.</p>'),
        dict(t='Lamarck', enun='«Los topos son ciegos porque dejaron de usar los ojos.» ¿Qué teoría representa la frase?',
             sol='<p>Lamarck: uso y desuso con herencia de lo adquirido.</p><p class="sol-ok">Lamarckismo.</p>'),
        dict(t='Pruebas', enun='El ala de un murciélago y el brazo humano tienen los mismos huesos. ¿Qué prueba es?',
             sol='<p>Anatomía comparada: órganos homólogos, con el mismo origen aunque distinta función.</p><p class="sol-ok">Homología.</p>'),
    ],
    test=[
        dict(q='La teoría de la selección natural la propusieron…', o=[
            ('Darwin y Wallace', True, 'En 1858-1859.'),
            ('Lamarck', False, 'Defendía otra idea.'),
            ('Mendel', False, 'Genética.'),
            ('Miller', False, 'Origen de la vida.')]),
        dict(q='La variación sobre la que actúa la selección procede de…', o=[
            ('mutaciones y recombinación', True, 'Síntesis moderna.'),
            ('el uso de los órganos', False, 'Idea de Lamarck.'),
            ('la voluntad del individuo', False, 'No.'),
            ('el clima directamente', False, 'El clima selecciona, no crea variación.')]),
        dict(q='El experimento de Miller obtuvo…', o=[
            ('aminoácidos', True, 'En 1953.'),
            ('células vivas', False, 'No.'),
            ('ADN completo', False, 'No.'),
            ('fósiles', False, 'No.')]),
        dict(q='Los órganos homólogos tienen…', o=[
            ('el mismo origen', True, 'Aunque distinta función.'),
            ('la misma función pero distinto origen', False, 'Son análogos.'),
            ('el mismo tamaño', False, 'No.'),
            ('ninguna relación', False, 'No.')]),
    ],
    trucos=['Darwin en tres palabras: variación, competencia, selección.', 'Homólogo = mismo origen; análogo = misma función.', 'Los individuos no evolucionan; las poblaciones sí.'],
    errores=['Decir que el individuo cambia para adaptarse.', 'Pensar que venimos del chimpancé.', 'Creer que evolución significa «mejorar».'],
    videos=[('k4EORDs0Qzk', 'La selección natural: explicación sencilla', 'Pase de lista')],
    mas=r'''<p>Busca información sobre los yacimientos de Cueva Victoria y la Sima de las Palomas: ¿qué especies se han encontrado y cómo se fechan?</p>''',
)
