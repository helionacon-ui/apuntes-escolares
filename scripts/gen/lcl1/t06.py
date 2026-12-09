from svgs import *
from ._fig import tabla


def figs():
    b = ''
    words = [('Mi hermana', 'S', C2), ('regaló', 'N', AC), ('un libro', 'CD', C3), ('a su amiga', 'CI', C4), ('en Cartagena', 'CCL', C6)]
    x = 14
    for w, f, c in words:
        ww = 18 + 9.5 * len(w)
        b += f'<rect x="{x}" y="30" width="{ww}" height="34" rx="6" fill="{c}" opacity=".15" stroke="{c}"/>' + txt(x + ww / 2, 52, w, FG, 14, 'middle', True) + txt(x + ww / 2, 86, f, c, 13, 'middle', True)
        x += ww + 6
    b += line(122, 104, 526, 104, AC, 2) + txt(324, 124, 'Predicado verbal (SV)', AC, 13, 'middle', True)
    b += line(14, 104, 116, 104, C2, 2) + txt(65, 124, 'Sujeto (SN)', C2, 13, 'middle', True)
    b += txt(270, 160, 'Pruebas: CD → lo/la · CI → le · S → concuerda con el verbo', FG, 12.5, 'middle')
    f1 = svg(540, 175, b, 'Análisis de una oración simple')
    rows = [('Atributo', 'con ser, estar, parecer; → lo: Es alto → Lo es', AC), ('C. predicativo', 'con verbo pleno, concuerda: Llegó cansada', C2), ('C. de régimen', 'preposición exigida: Confío en ti', C3),
            ('C. agente', 'en pasiva, «por»: fue escrito por Cervantes', C4), ('C. circunstancial', 'tiempo, lugar, modo, causa…', C6)]
    f2 = tabla(rows, x2=130, size=12.5, label='Otros complementos del verbo')
    return [('Funciones', f1, 'Primero el verbo, luego el sujeto por concordancia, después los complementos.'),
            ('Complementos', f2, 'Las pruebas de sustitución ayudan a no confundir funciones.')]


T = dict(
    n=6, id='oracion-simple', titulo='La oración simple', bloque='Reflexión sobre la lengua', saberes=['D3'],
    objetivo='Analizar oraciones simples: sintagmas, sujeto y predicado, complementos del verbo y valores de «se», y clasificar las oraciones según la modalidad y la estructura del predicado.',
    flash=[
        'Sujeto: concuerda en número y persona con el verbo.',
        'CD → lo, la, los, las; CI → le, les; Atributo → lo (con ser, estar, parecer).',
        'C. de régimen: preposición exigida por el verbo (hablar de, confiar en).',
        'Oraciones: copulativas / predicativas (transitivas, intransitivas, reflexivas, recíprocas, pasivas, impersonales).',
        'Modalidad: enunciativa, interrogativa, exclamativa, imperativa, desiderativa, dubitativa.',
    ],
    cero=[
        'Una oración tiene un verbo conjugado y expresa una idea con sentido completo.',
        'Para encontrar el sujeto, pregunta quién hace la acción y comprueba la concordancia.',
        'Los complementos completan el significado del verbo.',
    ],
    fondo=[
        ('Sintagmas', r'''<p>Un <b>sintagma</b> es un grupo de palabras con un núcleo: nominal (SN: «la playa de Calblanque»), adjetival (SAdj: «muy limpia»), adverbial (SAdv: «bastante lejos»), preposicional (SPrep: «en verano») y verbal (SV: el predicado). Dentro del SN pueden aparecer determinantes, complementos del nombre y aposiciones.</p>'''),
        ('Sujeto y predicado', r'''<p>El <b>sujeto</b> concuerda con el verbo: si cambias el número del verbo, cambia el del sujeto. Puede estar <b>omitido</b> (elíptico): «Llegamos tarde» (nosotros). Hay oraciones <b>impersonales</b> sin sujeto: «Llueve», «Hay dos sillas», «Se vive bien aquí». El <b>predicado</b> es <b>nominal</b> si el verbo es copulativo y lleva atributo, y <b>verbal</b> en los demás casos.</p>'''),
        ('Complementos', r'''<p><b>CD</b>: «Compré <i>pan</i>» → Lo compré. <b>CI</b>: «Di el regalo <i>a Lucía</i>» → Le di. <b>Atributo</b>: «Está <i>cansado</i>» → Lo está. <b>C. predicativo</b>: «Las chicas llegaron <i>agotadas</i>». <b>C. de régimen</b>: «Se acordó <i>de ti</i>». <b>C. agente</b>: «Fue construido <i>por los romanos</i>». <b>CC</b>: tiempo, lugar, modo, cantidad, causa, finalidad, compañía, instrumento.</p>'''),
        ('Valores de «se»', r'''<p>Pronombre personal: <b>reflexivo</b> (Se lava; CD), <b>recíproco</b> (Se saludan), variante de <b>le</b> (Se lo di = le di eso). Sin función: <b>pronominal</b> (Se arrepintió), <b>pasiva refleja</b> (Se venden pisos: «pisos» es sujeto), <b>impersonal</b> (Se busca a los culpables) y <b>dativo ético o aspectual</b> (Se comió el bocadillo).</p>
<div class="box trap"><b>Cuidado</b> En la pasiva refleja el verbo concuerda con el sujeto: «Se venden pisos», no «Se vende pisos».</div>'''),
    ],
    reel='l1-t6-oracion', sim=('funciones', 'Analiza paso a paso', 'Elige una oración y avanza: verbo, sujeto, complementos y clasificación, con la prueba que justifica cada función.'),
    ejemplos=[
        dict(t='Análisis completo', enun='Analiza: «Mi hermana regaló un libro a su amiga en Cartagena».',
             sol=r'''<p>Verbo: regaló. Sujeto: mi hermana (concuerda). CD: un libro (→ lo regaló). CI: a su amiga (→ le regaló). CCL: en Cartagena.</p><p class="sol-ok">Oración simple, enunciativa afirmativa, predicativa, activa, transitiva.</p>'''),
        dict(t='Atributo o predicativo', enun='Distingue la función de «contentos» en: a) «Los alumnos están contentos». b) «Los alumnos salieron contentos».',
             sol=r'''<p>a) Verbo copulativo: «Lo están» → atributo. b) Verbo pleno: no se puede sustituir por «lo» → predicativo del sujeto.</p><p class="sol-ok">a) Atributo; b) C. predicativo.</p>'''),
        dict(t='Valores de «se»', enun='Clasifica el «se»: a) «Se alquila apartamento en La Manga». b) «Juan se peina». c) «Se lo conté ayer».',
             sol=r'''<p class="sol-ok">a) pasiva refleja (sujeto: apartamento); b) reflexivo, CD; c) variante de «le», CI.</p>'''),
    ],
    test=[
        dict(q='En «Me gustan las fresas», el sujeto es…', o=[('las fresas', True, 'Concuerda con «gustan».'), ('me', False, 'Es CI.'), ('yo (omitido)', False, 'No.'), ('no tiene', False, 'Sí tiene.')]),
        dict(q='En «Confío en ti», «en ti» es…', o=[('complemento de régimen', True, 'Preposición exigida.'), ('CCL', False, 'No es lugar.'), ('CI', False, 'No.'), ('CD', False, 'No.')]),
        dict(q='«Hay muchas personas» es una oración…', o=[('impersonal', True, '«Haber» existencial.'), ('pasiva', False, 'No.'), ('copulativa', False, 'No.'), ('reflexiva', False, 'No.')]),
        dict(q='En «El cuadro fue pintado por Goya», «por Goya» es…', o=[('complemento agente', True, 'Pasiva perifrástica.'), ('CC de causa', False, 'No.'), ('sujeto', False, 'El sujeto es «el cuadro».'), ('CI', False, 'No.')]),
    ],
    trucos=['Empieza siempre por el verbo.', 'Cambia el número del verbo para encontrar el sujeto.', 'Sustituye por lo/le para distinguir CD y CI.'],
    errores=['Tomar el CI por sujeto en verbos como «gustar».', 'Confundir CRég con CC.', 'Decir que la pasiva refleja es impersonal.'],
    videos=[('05kVG3IV4bI', 'Oración simple: análisis sintáctico en 10 pasos', 'academia JAF')],
    mas=r'''<p>La Nueva gramática básica de la RAE explica cada función con ejemplos. Busca en ella los «verbos de régimen» y apunta diez de uso frecuente.</p>''',
)
