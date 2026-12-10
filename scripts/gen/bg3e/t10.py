from svgs import *
from ._fig import tabla


def figs():
    rows = [('Infecciosas', 'causadas por microbios: gripe, COVID-19, tuberculosis', AC), ('No infecciosas', 'cardiovasculares, cáncer, diabetes, alergias', C2),
            ('Bacterias', 'se tratan con antibióticos', C3), ('Virus', 'los antibióticos no sirven; vacunas y antivirales', C4), ('Hongos y parásitos', 'pie de atleta, malaria', C5)]
    f1 = tabla(rows, x2=135, size=12.5, label='Tipos de enfermedades')
    rows2 = [('1.ª barrera', 'piel, mucosas, lágrimas, ácido del estómago', AC), ('2.ª barrera', 'inflamación, fiebre, fagocitos', C2), ('3.ª barrera', 'linfocitos y anticuerpos específicos; memoria', C3),
             ('Vacuna', 'enseña al sistema inmunitario sin enfermar', C6), ('Inmunidad de grupo', 'si casi todos están vacunados, el microbio no circula', C5)]
    f2 = tabla(rows2, x2=150, size=12.5, label='Las defensas del cuerpo')
    return [('Enfermar', f1, 'Una enfermedad infecciosa se contagia; una no infecciosa, no.'),
            ('Defenderse', f2, 'La memoria inmunitaria explica por qué muchas enfermedades solo se pasan una vez y por qué funcionan las vacunas.')]


T = dict(
    n=10, id='salud', titulo='Salud, enfermedad y sistema inmunitario', bloque='Salud y enfermedad', saberes=['E1', 'D2'],
    objetivo='Diferenciar enfermedades infecciosas y no infecciosas, explicar las barreras defensivas del cuerpo, el funcionamiento de vacunas y antibióticos y valorar hábitos saludables, incluida la salud mental.',
    flash=[
        'Salud: bienestar físico, mental y social (OMS).',
        'Patógenos: bacterias, virus, hongos y parásitos.',
        'Defensas: barreras, respuesta inespecífica y respuesta específica (anticuerpos).',
        'Vacunas: inmunidad sin pasar la enfermedad. Antibióticos: solo contra bacterias.',
        'Hábitos: sueño de 8-10 h, ejercicio, dieta, no consumir drogas, cuidar la salud mental.',
    ],
    cero=[
        'Estar sano no es solo no estar enfermo: también es sentirse bien.',
        'Muchas enfermedades se previenen con gestos sencillos: lavarse las manos, vacunarse, dormir.',
        'Pedir ayuda cuando uno está mal es un signo de fortaleza.',
    ],
    fondo=[
        ('Enfermedades infecciosas', r'''<p>Las causan <b>patógenos</b> que se transmiten por el aire, el agua, los alimentos, el contacto o vectores como los mosquitos. Las bacterias pueden dividirse cada 20 minutos en buenas condiciones: por eso una infección avanza tan rápido. Los <b>antibióticos</b> solo actúan contra bacterias; usarlos mal favorece las bacterias resistentes, un grave problema mundial.</p>'''),
        ('El sistema inmunitario', r'''<p>Primero actúan las <b>barreras</b> (piel, mucosas). Si el patógeno entra, hay <b>inflamación</b> y los fagocitos lo engullen. Después, los <b>linfocitos</b> producen <b>anticuerpos</b> específicos y guardan memoria. La <b>vacuna</b> presenta al cuerpo un patógeno inactivado o una parte de él: así crea memoria sin enfermar. Si la mayoría se vacuna, se protege también a quien no puede vacunarse (<b>inmunidad de grupo</b>).</p>'''),
        ('Hábitos y salud mental', r'''<p>Las enfermedades <b>no infecciosas</b> (cardiovasculares, diabetes tipo 2, muchos cánceres) se relacionan con el tabaco, el sedentarismo y la mala alimentación. El <b>sueño</b> consolida lo aprendido. La <b>salud mental</b> importa igual que la física: si notas tristeza, ansiedad o cambios fuertes que no pasan, habla con tu familia, tu tutor o tu centro de salud. España tiene un sistema sanitario público y el programa de vacunación de la Región de Murcia es gratuito.</p>
<div class="box trap"><b>Cuidado</b> Tomar antibióticos para un resfriado no sirve: es un virus.</div>'''),
    ],
    reel='bg3-t10-salud', sim=('rebano', 'Inmunidad de grupo', 'Cambia el porcentaje de población vacunada y lo contagiosa que es la enfermedad: verás si el brote se extiende o se apaga.'),
    ejemplos=[
        dict(t='Clasificar', enun='Clasifica en infecciosa o no infecciosa: sarampión, diabetes tipo 2, salmonelosis, asma.',
             sol='<p>¿La causa un microbio que se contagia?</p><p class="sol-ok">Infecciosas: sarampión, salmonelosis. No infecciosas: diabetes tipo 2, asma.</p>'),
        dict(t='Antibióticos', enun='Lucía tiene gripe y quiere tomar los antibióticos que sobraron a su hermano. ¿Qué le dirías?',
             sol='<p>La gripe es un virus.</p><p class="sol-ok">No le servirán, pueden sentarle mal y favorecen las bacterias resistentes. Debe seguir las indicaciones del médico.</p>'),
        dict(t='Vacunas', enun='Si una enfermedad tiene un número básico de reproducción R₀ = 10, ¿qué parte de la población debe estar inmunizada para frenarla?',
             sol=r'''<p>Umbral \(1-\frac1{R_0}=1-\frac1{10}\).</p><p class="sol-ok">Al menos el 90 %.</p>'''),
    ],
    test=[
        dict(q='Los antibióticos sirven contra…', o=[
            ('bacterias', True, 'No contra virus.'),
            ('virus', False, 'No les afectan.'),
            ('cualquier enfermedad', False, 'No.'),
            ('alergias', False, 'No.')]),
        dict(q='Los anticuerpos los producen…', o=[
            ('los linfocitos', True, 'Respuesta específica.'),
            ('los glóbulos rojos', False, 'Transportan oxígeno.'),
            ('las plaquetas', False, 'Coagulan.'),
            ('los virus', False, 'No.')]),
        dict(q='Una vacuna…', o=[
            ('genera memoria inmunitaria sin pasar la enfermedad', True, 'Prevención.'),
            ('cura una infección ya avanzada', False, 'Previene, no cura.'),
            ('es un antibiótico', False, 'No.'),
            ('solo protege a quien se la pone', False, 'También protege a otros por inmunidad de grupo.')]),
        dict(q='Según la OMS, la salud es…', o=[
            ('bienestar físico, mental y social', True, 'No solo ausencia de enfermedad.'),
            ('no estar enfermo', False, 'Es más amplio.'),
            ('estar en forma', False, 'Es solo una parte.'),
            ('no tomar medicamentos', False, 'No.')]),
    ],
    trucos=['Virus → vacunas; bacterias → antibióticos (y vacunas).', 'Lávate las manos 20 segundos.', 'Si algo te preocupa, cuéntalo.'],
    errores=['Tomar antibióticos para un catarro.', 'Pensar que las vacunas solo protegen a quien se vacuna.', 'Olvidar la salud mental.'],
    videos=[('_n8_vUWprFQ', 'Repaso del sistema inmunitario (3.º ESO)', 'BPT La eterna estudiante')],
    mas=r'''<p>Consulta tu cartilla de vacunación con tu familia: ¿qué vacunas tienes y contra qué enfermedades protegen? Investiga qué enfermedades han desaparecido o casi desaparecido en España gracias a las vacunas.</p>''',
)
