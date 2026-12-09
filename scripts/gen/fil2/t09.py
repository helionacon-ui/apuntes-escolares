from svgs import *
from ._fig import tabla


def figs():
    W, H = 440, 250
    b = arrow_defs()
    b += f'<rect x="20" y="20" width="{W-40}" height="70" rx="10" fill="{C4}" opacity=".12"/>'
    b += txt(W / 2, 44, 'SUPERESTRUCTURA', C4, 13, 'middle', True) + txt(W / 2, 66, 'Estado, derecho, religión, moral, filosofía (ideología)', FG, 11, 'middle')
    b += f'<rect x="20" y="130" width="{W-40}" height="90" rx="10" fill="{AC}" opacity=".12"/>'
    b += txt(W / 2, 152, 'INFRAESTRUCTURA (base económica)', AC, 13, 'middle', True)
    b += txt(W / 2, 176, 'Fuerzas productivas: trabajo, técnica, recursos', FG, 11, 'middle')
    b += txt(W / 2, 198, 'Relaciones de producción: propietarios y trabajadores', FG, 11, 'middle')
    b += line(W / 2 - 40, 128, W / 2 - 40, 94, AC, 2.5, arrow=True) + txt(W / 2 - 46, 116, 'determina', AC, 10.5, 'end', True)
    b += line(W / 2 + 40, 94, W / 2 + 40, 126, C4, 1.5, '4 3', arrow=True) + txt(W / 2 + 46, 116, 'legitima', C4, 10.5, 'start', True)
    b += txt(W / 2, 240, 'Cuando chocan fuerzas y relaciones de producción: revolución', C5, 11, 'middle', True)
    f1 = svg(W, H, b, 'Infraestructura y superestructura en el materialismo histórico de Marx')
    rows = [('Al producto', 'lo que fabrica pertenece al capitalista', C5),
            ('A la actividad', 'el trabajo es forzado, no realiza', C4),
            ('A la especie', 'no se desarrolla como ser humano', C6),
            ('A los demás', 'relaciones de competencia y explotación', MU),
            ('Plusvalía', 'valor creado que no se paga al obrero', AC)]
    f2 = tabla(rows, x2=120, size=11.5, label='Las formas de alienación del trabajo y la plusvalía según Marx')
    return [('Base y edificio', f1, 'La economía condiciona la conciencia, aunque Engels matizó que la superestructura también influye.'),
            ('La alienación del trabajo', f2, 'En el capitalismo el trabajador se vuelve extraño a lo que hace y a sí mismo.')]


T = dict(
    n=9, id='marx', titulo='Marx: alienación, materialismo histórico y lucha de clases', bloque='Filosofía contemporánea', saberes=['C1', 'D1'],
    objetivo='Explicar la crítica de Marx a Hegel, a la religión y al capitalismo: alienación, materialismo histórico, infraestructura y superestructura, ideología, lucha de clases y sociedad comunista.',
    flash=[
        'Influencias: Hegel (dialéctica), Feuerbach (materialismo, crítica de la religión), economía inglesa y socialismo francés.',
        'El ser humano se realiza trabajando; en el capitalismo el trabajo está alienado. La religión es «el opio del pueblo».',
        'Materialismo histórico: el modo de producción (infraestructura) condiciona la superestructura (política, derecho, ideología).',
        'La historia es historia de la lucha de clases; motor: contradicción entre fuerzas y relaciones de producción.',
        'Plusvalía: valor que crea el obrero y se apropia el capitalista. Revolución → dictadura del proletariado → sociedad sin clases.',
    ],
    cero=[
        'En el siglo XIX la Revolución Industrial llenó las ciudades de fábricas y de obreros que trabajaban catorce horas al día, también niños.',
        'Marx quiso explicar por qué ocurría eso. Su respuesta: la forma en que una sociedad produce lo que necesita determina sus leyes, sus ideas y hasta su religión.',
        'Pensaba que los filósofos solo habían interpretado el mundo y que lo importante era transformarlo.',
    ],
    fondo=[
        ('Contexto', r'''<p>Karl Marx (1818-1883), alemán, doctor en filosofía, periodista y exiliado en París, Bruselas y Londres, donde vivió en la pobreza. Colaboró con <b>Friedrich Engels</b>. Obras: <i>Manuscritos económico-filosóficos</i> (1844), <i>Tesis sobre Feuerbach</i> (1845), <i>La ideología alemana</i> (1845-1846), <i>Manifiesto comunista</i> (1848), <i>Contribución a la crítica de la economía política</i> (1859), <i>El capital</i> (1867). Parte de <b>Hegel</b>, para quien la historia es el despliegue dialéctico del Espíritu, pero le da la vuelta: no son las ideas las que mueven la historia, sino las condiciones <b>materiales</b>. De <b>Feuerbach</b> toma que la religión es una proyección humana. La tesis 11 sobre Feuerbach resume su intención: transformar el mundo.</p>'''),
        ('Ser humano y alienación', r'''<p>El ser humano es un ser <b>natural</b>, <b>social</b> e <b>histórico</b> que se realiza mediante el <b>trabajo</b>, transformando la naturaleza y a sí mismo. Alienación significa que algo propio se vuelve ajeno y domina a quien lo produjo. La <b>alienación religiosa</b> proyecta en Dios las cualidades humanas y consuela del sufrimiento real: es «el opio del pueblo». Pero es efecto de una alienación más profunda, la <b>económica</b>: en el capitalismo el obrero vende su fuerza de trabajo como una mercancía. Está alienado respecto al <b>producto</b>, a la <b>actividad</b>, a su <b>esencia</b> como especie y a los <b>demás</b>. La <b>plusvalía</b> es la diferencia entre el valor que el obrero produce y el salario que recibe: fuente del beneficio capitalista y de la explotación.</p>'''),
        ('Materialismo histórico y comunismo', r'''<p>«No es la conciencia la que determina el ser, sino el ser social el que determina la conciencia». Cada sociedad se basa en un <b>modo de producción</b>, formado por las <b>fuerzas productivas</b> (trabajadores, técnicas, máquinas) y las <b>relaciones de producción</b> (quién posee los medios de producción). Esta <b>infraestructura</b> condiciona la <b>superestructura</b>: Estado, derecho, religión, moral, arte, filosofía. La <b>ideología</b> es el conjunto de ideas que presentan como natural y eterno el dominio de la clase dominante. La historia avanza dialécticamente por la <b>lucha de clases</b>: esclavista, feudal, capitalista. Cuando las fuerzas productivas chocan con las relaciones de producción llega la <b>revolución</b>. El proletariado, tomando conciencia de clase, abolirá la propiedad privada de los medios de producción; tras una fase de <b>dictadura del proletariado</b>, desaparecerán las clases y el Estado: <b>comunismo</b>, «de cada cual según su capacidad, a cada cual según sus necesidades».</p>
<div class="box trap"><b>Cuidado</b> Distingue a Marx de los regímenes que se proclamaron marxistas en el siglo XX: el examen pregunta por su teoría.</div>'''),
    ],
    reel='f-t9-marx', sim=('plusvalia', 'Calculadora de la plusvalía', 'Ajusta la jornada, el tiempo de trabajo necesario para cubrir el salario y la productividad: el simulador muestra el trabajo pagado, la plusvalía y la tasa de explotación.'),
    ejemplos=[
        dict(t='Calcula', enun=r'''<p>Un obrero trabaja 10 horas y en 4 produce el valor de su salario diario. Calcula la plusvalía y la tasa de explotación.</p>''',
             sol=r'''<p>Trabajo necesario: 4 h. Trabajo excedente: 10 − 4 = <b>6 h</b>, que es la plusvalía en tiempo. Tasa de plusvalía = excedente / necesario = 6 / 4 = <b>150 %</b>. Para aumentarla el capitalista puede alargar la jornada (plusvalía absoluta) o aumentar la productividad para reducir el trabajo necesario (plusvalía relativa).</p>'''),
        dict(t='Relaciona', enun=r'''<p>Relaciona la concepción de la historia de Marx con la de Agustín.</p>''',
             sol=r'''<p>Las dos son <b>lineales</b> y tienen un final: el juicio y la ciudad de Dios (Agustín), la sociedad sin clases (Marx). Para Agustín el motor es la Providencia y la lucha entre dos amores; para Marx, la lucha de clases por razones materiales. Marx ofrece una versión <b>secularizada</b>: la salvación llega en la historia, por la acción humana.</p>'''),
        dict(t='Disertación', enun=r'''<p>¿Nos realiza el trabajo?</p>''',
             sol=r'''<p>Esquema: <b>Marx</b>: el trabajo es la esencia humana, pero en condiciones de explotación aliena. <b>Ejemplos</b>: jornadas en el campo murciano bajo el sol, trabajo en plataformas digitales, teletrabajo. <b>Contraargumento</b>: muchos encuentran sentido en su profesión aunque sean asalariados. <b>Conclusión</b>: el trabajo realiza cuando permite autonomía, creatividad y condiciones dignas; los derechos laborales son una conquista para reducir la alienación.</p>'''),
    ],
    test=[
        dict(q='Para Marx, la superestructura incluye…', o=[
            ('El Estado, el derecho y la religión', True, 'Ideología e instituciones.'),
            ('Las fábricas y las máquinas', False, 'Fuerzas productivas.'),
            ('Las relaciones de propiedad', False, 'Infraestructura.'),
            ('La naturaleza', False, 'No.')]),
        dict(q='La plusvalía es…', o=[
            ('El valor producido por el obrero que no se le paga', True, 'Fuente del beneficio.'),
            ('El salario mínimo', False, 'No.'),
            ('Un impuesto', False, 'No.'),
            ('El precio del producto', False, 'No.')]),
        dict(q='Marx invierte la dialéctica de Hegel porque…', o=[
            ('Pone lo material como motor de la historia', True, 'Materialismo histórico.'),
            ('Niega toda dialéctica', False, 'La conserva.'),
            ('Pone a Dios como motor', False, 'No.'),
            ('Defiende el idealismo', False, 'No.')]),
        dict(q='«El opio del pueblo» se refiere a…', o=[
            ('La religión', True, 'Consuelo ilusorio que no cambia la realidad.'),
            ('El trabajo', False, 'No.'),
            ('El Estado', False, 'No.'),
            ('La filosofía', False, 'No.')]),
    ],
    trucos=['Marx: economía → todo lo demás. Pregunta siempre qué base material hay detrás de una idea.', 'Relaciona alienación con Feuerbach (religión) y con Nietzsche (crítica a la moral cristiana).', 'Tesis 11: «transformar el mundo» es una cita fácil de recordar y muy útil.'],
    errores=['Decir que Marx inventó el comunismo soviético.', 'Confundir materialismo histórico (economía) con materialismo vulgar (solo existe la materia).', 'Explicar la plusvalía como «el beneficio»: es su origen.'],
    videos=[('25VunKaG4BM', 'Marx (más fácil de lo que piensas)', 'Titi CLB'), ('6hAlU5-ZJeE', 'Marx: materialismo histórico y lucha de clases', 'CoronaFilus')],
    mas=r'''<p>El <a href="https://www.marxists.org/espanol/" rel="noopener" target="_blank">archivo en español de marxists.org</a> tiene el <i>Manifiesto comunista</i> y otras obras de dominio público. Muy cerca de Cartagena, el Museo Minero de La Unión explica cómo vivían los mineros de finales del siglo XIX, en la época de Marx.</p>''',
)
