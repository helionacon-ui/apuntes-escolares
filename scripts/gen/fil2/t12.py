from svgs import *
from ._fig import eje, tabla


def figs():
    f1 = eje([(1792, 'Wollstonecraft: Vindicación', AC, 0), (1791, 'De Gouges: Declaración', C4, 1), (1848, 'Seneca Falls', C6, 2),
              (1869, 'Mill: La sujeción', MU, 3), (1931, 'Voto femenino en España', C3, 0), (1949, 'Beauvoir: El segundo sexo', C5, 1),
              (1963, 'Friedan', C4, 2), (1990, 'Butler', C6, 3)], 1780, 2000, w=540,
             label='Línea de tiempo del pensamiento feminista de 1790 a 1990')
    rows = [('Ilustrado', 'igual razón, igual educación y derechos', AC),
            ('Sufragista', 'voto y ciudadanía (siglos XIX-XX)', C4),
            ('Existencialista', 'Beauvoir: la mujer como «la Otra»', C5),
            ('Radical / segunda ola', 'lo personal es político', C6),
            ('Ética del cuidado', 'Gilligan: relaciones y responsabilidad', C3)]
    f2 = tabla(rows, x2=170, size=11.5, label='Corrientes del pensamiento feminista')
    return [('Dos siglos de vindicación', f1, 'Fechas de obras y hechos clave. El voto femenino en España se aprobó en la Constitución de 1931.'),
            ('Corrientes', f2, 'El feminismo no es una sola teoría: cada corriente pone el acento en un problema distinto.')]


T = dict(
    n=12, id='feminismo', titulo='El pensamiento feminista: Wollstonecraft y Beauvoir', bloque='Filosofía contemporánea', saberes=['C4', 'D1'],
    objetivo='Explicar los orígenes ilustrados del feminismo (Wollstonecraft, De Gouges, Mill), el análisis existencialista de Simone de Beauvoir y algunos debates actuales, y relacionarlos con otros autores del programa.',
    flash=[
        'Wollstonecraft (1792): las mujeres tienen la misma razón; su inferioridad es fruto de una educación que las hace dependientes. Critica a Rousseau.',
        'Olympe de Gouges: Declaración de los derechos de la mujer y la ciudadana (1791). J. S. Mill y Harriet Taylor: igualdad legal.',
        'Beauvoir, El segundo sexo (1949): «No se nace mujer: se llega a serlo». La mujer ha sido definida como la Otra respecto al varón.',
        'Existencialismo: no hay una esencia femenina fija; la libertad y el proyecto definen a cada persona.',
        'Debates actuales: igualdad y diferencia, ética del cuidado, violencia de género, brecha salarial.',
    ],
    cero=[
        'Durante siglos muchos filósofos dijeron que las mujeres eran menos racionales. La Ilustración proclamó la igualdad, pero la dejó solo para los hombres.',
        'Algunas pensadoras respondieron con los mismos argumentos de la razón: si todos somos racionales, todos merecemos los mismos derechos.',
        'En el siglo XX, Simone de Beauvoir mostró que muchas de las cosas que se consideran «naturales» en las mujeres son en realidad aprendidas.',
    ],
    fondo=[
        ('El feminismo ilustrado', r'''<p>La Revolución francesa proclamó los derechos «del hombre y del ciudadano», pero excluyó a las mujeres. <b>Olympe de Gouges</b> redactó en 1791 una <i>Declaración de los derechos de la mujer y la ciudadana</i>; fue guillotinada en 1793. <b>Mary Wollstonecraft</b> (1759-1797), escritora inglesa, publicó <i>Vindicación de los derechos de la mujer</i> (1792). Su argumento es ilustrado: la <b>razón</b> es común a todos los seres humanos; si las mujeres parecen frívolas o dependientes es por una <b>educación</b> que las prepara solo para agradar. Critica a <b>Rousseau</b>, que en el <i>Emilio</i> educaba a Sofía para servir al varón. Pide educación igual, independencia económica y derechos civiles. En el siglo XIX, <b>John Stuart Mill</b> y <b>Harriet Taylor</b> defendieron la igualdad legal en <i>La sujeción de las mujeres</i> (1869), y el movimiento <b>sufragista</b> consiguió el voto. En España, <b>Clara Campoamor</b> lo defendió en las Cortes y se aprobó en la Constitución de 1931.</p>'''),
        ('Simone de Beauvoir', r'''<p>Simone de Beauvoir (1908-1986), filósofa francesa existencialista, compañera de Sartre. Su obra <i>El segundo sexo</i> (1949) aplica el <b>existencialismo</b>: en el ser humano «la existencia precede a la esencia», no hay una naturaleza fija; cada persona se hace a sí misma mediante sus elecciones. Pero la cultura ha definido a la mujer como <b>la Otra</b>: el varón es el sujeto, lo esencial, y la mujer se define en relación con él. Su famosa tesis «no se nace mujer: se llega a serlo» significa que la feminidad no es un destino biológico, sino una construcción social que se aprende desde la infancia (el concepto que después se llamará <b>género</b>). Esa situación la condena a la <b>inmanencia</b> (repetición, tareas domésticas) frente a la <b>trascendencia</b> (proyecto, creación) reservada al varón. La liberación pasa por la independencia económica, el trabajo y la libertad para elegir su proyecto.</p>'''),
        ('Desarrollos y debates', r'''<p>La <b>segunda ola</b> (años sesenta y setenta) amplió la crítica a la vida privada: «lo personal es político» (Kate Millett, Betty Friedan). Surgió el debate entre el feminismo de la <b>igualdad</b> (eliminar las diferencias impuestas) y el de la <b>diferencia</b> (valorar lo propio de las mujeres). Carol Gilligan propuso una <b>ética del cuidado</b> que completa la ética de la justicia. En España destacan Celia Amorós y Amelia Valcárcel, que vinculan el feminismo con la Ilustración. Hoy se debate sobre la brecha salarial, la corresponsabilidad en los cuidados, la violencia de género y la representación en ciencia y política. Las obras de estas autoras del siglo XX están protegidas por derechos de autor: aquí las resumimos con nuestras palabras.</p>
<div class="box trap"><b>Cuidado</b> Beauvoir no niega las diferencias biológicas: niega que de ellas se deduzca un destino social.</div>'''),
    ],
    reel='f-t12-feminismo', sim=('feminismo', 'Natural o aprendido', 'Clasifica rasgos y papeles sociales en biológicos o construidos socialmente y descubre cómo los analizan Wollstonecraft y Beauvoir.'),
    ejemplos=[
        dict(t='Analiza', enun=r'''<p>Explica la crítica de Wollstonecraft a Rousseau.</p>''',
             sol=r'''<p>Rousseau defendía en el <i>Emilio</i> que el niño debía educarse para la autonomía y la niña para agradar y servir al hombre. Wollstonecraft le responde con sus propios principios ilustrados: si la razón es universal y la virtud depende de la razón, negar a las mujeres una educación racional es condenarlas a la dependencia y luego culparlas de ella. La desigualdad no es natural, sino producida.</p>'''),
        dict(t='Relaciona', enun=r'''<p>Relaciona a Beauvoir con Aristóteles.</p>''',
             sol=r'''<p><b>Aristóteles</b> justificaba la subordinación de la mujer con una supuesta naturaleza: la razón femenina sería «sin autoridad» y el varón estaría hecho para mandar. Es un argumento <b>esencialista</b>. <b>Beauvoir</b> lo rechaza desde el existencialismo: no hay esencia que determine qué debe ser una mujer; lo que parecía natural es resultado de la historia y la educación.</p>'''),
        dict(t='Disertación', enun=r'''<p>¿Ha alcanzado nuestra sociedad la igualdad entre hombres y mujeres?</p>''',
             sol=r'''<p>Esquema: <b>Avances</b>: igualdad legal, acceso a la educación (en España hay más mujeres que hombres matriculados en la universidad). <b>Desigualdades</b>: brecha salarial, carga de cuidados, pocas mujeres en ingeniería, violencia de género. <b>Argumento</b>: Beauvoir mostraría que la igualdad legal no basta si persisten roles aprendidos. <b>Conclusión</b>: igualdad formal sí, igualdad real aún en construcción, con datos actualizados del INE.</p>'''),
    ],
    test=[
        dict(q='Para Wollstonecraft, la causa de la inferioridad social de las mujeres es…', o=[
            ('Su educación', True, 'Las educan para agradar.'),
            ('Su naturaleza', False, 'Lo niega.'),
            ('La voluntad de Dios', False, 'No.'),
            ('La economía, según la lucha de clases', False, 'No.')]),
        dict(q='«No se nace mujer: se llega a serlo» significa…', o=[
            ('La feminidad es una construcción social', True, 'No es un destino biológico.'),
            ('Las mujeres no existen', False, 'No.'),
            ('La biología lo determina todo', False, 'Al contrario.'),
            ('Ser mujer es un mérito', False, 'No.')]),
        dict(q='¿Quién redactó la Declaración de los derechos de la mujer y la ciudadana?', o=[
            ('Olympe de Gouges', True, '1791.'),
            ('Simone de Beauvoir', False, 'Siglo XX.'),
            ('Mary Wollstonecraft', False, 'Escribió la Vindicación.'),
            ('Clara Campoamor', False, 'Defendió el voto en España.')]),
        dict(q='Beauvoir dice que la mujer ha sido definida como…', o=[
            ('La Otra', True, 'Respecto al varón, que es el sujeto.'),
            ('El sujeto', False, 'No.'),
            ('Res extensa', False, 'No.'),
            ('Superhombre', False, 'No.')]),
    ],
    trucos=['Feminismo ilustrado = misma razón, mismos derechos. Beauvoir = existencialismo: ninguna esencia fija.', 'Relaciona con Rousseau (crítica), Aristóteles (esencialismo), Kant (universalidad incompleta) y Marx (trabajo doméstico no pagado).', 'Para disertaciones, apóyate en datos del INE y en ejemplos de tu entorno.'],
    errores=['Decir que el feminismo empieza en el siglo XX.', 'Confundir igualdad formal (leyes) con igualdad real.', 'Atribuir a Beauvoir la negación de toda diferencia biológica.'],
    videos=[('pa1buzn9Sjw', 'Simone de Beauvoir y El segundo sexo', 'La Travesía')],
    mas=r'''<p>El <a href="https://www.ine.es/" rel="noopener" target="_blank">Instituto Nacional de Estadística</a> publica, en su informe «Mujeres y hombres en España», datos actualizados de empleo, salarios y educación por sexo, muy útiles para disertaciones.</p>''',
)
