from svgs import *


def caja(b, x1, x2, y, lab, c):
    return b + f'<path d="M{x1} {y - 6} V{y} H{x2} V{y - 6}" fill="none" stroke="{c}" stroke-width="2"/>' + txt((x1 + x2) / 2, y + 16, lab, c, 12, bold=True)


def figs():
    pal = ['Los', 'vecinos', 'entregaron', 'ayer', 'sus', 'quejas', 'al', 'alcalde']
    xs, x = [], 6
    for p in pal:
        w = 7.6 * len(p) + 6
        xs.append((x, x + w))
        x += w + 6
    b = ''.join(txt((a + c) / 2, 26, p, FG, 13, bold=True) for p, (a, c) in zip(pal, xs))
    b = caja(b, xs[0][0], xs[0][1], 42, 'Det', MU)
    b = caja(b, xs[1][0], xs[1][1], 42, 'N', MU)
    b = caja(b, xs[2][0], xs[2][1], 42, 'N (V)', C4)
    b = caja(b, xs[3][0], xs[3][1], 42, 'CCT', C3)
    b = caja(b, xs[4][0], xs[5][1], 42, 'CD (SN)', AC)
    b = caja(b, xs[6][0], xs[7][1], 42, 'CI (SPrep)', C6)
    b = caja(b, xs[0][0], xs[1][1], 82, 'SUJETO (SN)', C5)
    b = caja(b, xs[2][0], xs[7][1], 82, 'PREDICADO VERBAL (SV)', C4)
    b += txt(210, 140, 'CD → «las entregaron» · CI → «les entregaron»', MU, 12)
    b += txt(210, 162, 'Sujeto: concuerda con el verbo (vecinos → entregaron)', MU, 12)
    f1 = svg(420, 175, b, 'Análisis sintáctico por cajas de la oración Los vecinos entregaron ayer sus quejas al alcalde')
    rows = [('CD', 'pronombre lo, la, los, las; pasiva', AC), ('CI', 'pronombre le, les', C6), ('Atributo', 'con ser, estar, parecer → «lo»', C4), ('C. régimen', 'preposición exigida: «confío en»', C3), ('C. predicativo', 'concuerda con S o CD: «llegó cansada»', C5), ('C. agente', 'en pasiva: «por + SN»', C2), ('CC', 'tiempo, lugar, modo, causa…: suprimible', MU)]
    b = ''
    for k, (n, t, c) in enumerate(rows):
        y = 8 + k * 30
        b += f'<rect x="8" y="{y}" width="404" height="25" rx="5" fill="{c}" opacity=".1" stroke="{c}"/>' + txt(16, y + 17, n, c, 12.5, 'start', True) + txt(130, y + 17, t, FG, 12, 'start')
    f2 = svg(420, 222, b, 'Pruebas para reconocer cada complemento del verbo')
    return [('Análisis por cajas', f1, 'Primero el verbo, después el sujeto (concordancia) y por último los complementos del predicado.'),
            ('Pruebas de cada función', f2, 'Las sustituciones por pronombres son la forma más segura de distinguir CD, CI y atributo.')]


T = dict(
    n=7, id='oracion-simple', titulo='Sintaxis de la oración simple', bloque='Reflexión sobre la lengua', saberes=['D4'],
    objetivo='Analizar oraciones simples identificando sintagmas y funciones (sujeto, CD, CI, atributo, complemento de régimen, predicativo, agente y circunstanciales), clasificar la oración y reconocer los valores de «se».',
    flash=[
        'Paso 1: el verbo. Paso 2: el sujeto (concuerda en número y persona). Paso 3: los complementos.',
        'Predicado nominal: ser, estar, parecer + atributo. Predicado verbal: el resto.',
        'CD → lo/la/los/las. CI → le/les. CRég → preposición fija. CPvo → concuerda con S o CD.',
        'Oraciones: activas/pasivas, transitivas/intransitivas, reflexivas, recíprocas, impersonales.',
        '«Se»: pronombre (CD o CI reflexivo/recíproco, variante de «le»), pasiva refleja, impersonal, morfema de verbo pronominal.',
    ],
    cero=[
        'Analizar una oración es ver qué papel hace cada parte: quién hace la acción, qué se hace, a quién, cuándo…',
        'El verbo es el centro. El sujeto es quien concuerda con él: si cambias el sujeto a plural, el verbo cambia también.',
        'Para cada complemento hay una prueba: si lo puedes cambiar por «lo», es complemento directo; si por «le», indirecto. Con estas pruebas casi no hay dudas.',
    ],
    fondo=[
        ('Sujeto y predicado', r'''<p>El sujeto puede estar omitido (elíptico): «Llegamos tarde» (S: nosotros). Algunas oraciones no tienen sujeto: impersonales de fenómenos naturales («llueve»), con «haber» («hay problemas»: «problemas» es CD) o con «se» («se vive bien aquí»).</p>'''),
        ('Complementos del verbo', r'''<ul><li><b>Atributo</b>: «La laguna está <u>enferma</u>» → «lo está».</li><li><b>CD</b>: «Vimos <u>los peces</u>» → «los vimos».</li><li><b>CI</b>: «Escribió <u>al alcalde</u>» → «le escribió».</li><li><b>CRég</b>: «Se acuerda <u>de su infancia</u>» → «se acuerda de ella».</li><li><b>CPvo</b>: «Los vecinos llegaron <u>indignados</u>».</li><li><b>CAg</b>: «Fue aprobada <u>por el Congreso</u>».</li></ul>'''),
        ('Valores de «se»', r'''<p>Reflexivo («Ana <u>se</u> lava»: CD), recíproco («<u>se</u> saludaron»), variante de «le» («<u>se</u> lo di»: CI), pasiva refleja («<u>se</u> venden pisos»: «pisos» es sujeto), impersonal («<u>se</u> busca a los culpables»), y pronominal («<u>se</u> arrepintió»: forma parte del verbo).</p>
<div class="box trap"><b>Cuidado</b> En la pasiva refleja el verbo concuerda con el sujeto (se venden pisos); en la impersonal, va en singular (se busca a los culpables).</div>'''),
    ],
    reel='l-t7-oracion', sim=('funciones', 'Analiza paso a paso', 'Elige una oración y avanza: el simulador marca el verbo, el sujeto y cada complemento con la prueba que lo demuestra.'),
    ejemplos=[
        dict(t='Predicado verbal', enun=r'Analiza: «El ayuntamiento de Cartagena concedió el premio a dos alumnas del instituto».',
             sol=r'''<p>S: «El ayuntamiento de Cartagena» (SN; N: ayuntamiento; CN: de Cartagena). PV: N «concedió»; CD «el premio» (→ lo concedió); CI «a dos alumnas del instituto» (→ les concedió; CN: del instituto).</p><p class="sol-ok">Oración simple, activa, transitiva, enunciativa afirmativa.</p>'''),
        dict(t='Predicado nominal y predicativo', enun=r'Analiza: «Mis abuelos parecían cansados» y «Mis abuelos volvieron cansados».',
             sol=r'''<p>1) PN: «parecían» (verbo copulativo) + Atributo «cansados» (→ lo parecían). 2) PV: «volvieron» + CPvo «cansados» (concuerda con el sujeto y no se sustituye por «lo»).</p>'''),
        dict(t='Pasiva refleja e impersonal', enun=r'Clasifica: «Se alquilan apartamentos en La Manga» y «Se ayudó a los afectados».',
             sol=r'''<p>1) Pasiva refleja: sujeto «apartamentos» (concuerda: alquilan); «se» marca de pasiva; CCL «en La Manga». 2) Impersonal refleja: sin sujeto; «a los afectados» es CD de persona; el verbo va en singular.</p>'''),
    ],
    test=[
        dict(q='En «Hay muchas dudas», «muchas dudas» es…', o=[
            ('CD (impersonal con haber)', True, '→ «las hay».'),
            ('Sujeto', False, 'Haber impersonal no tiene sujeto.'),
            ('Atributo', False, 'No es copulativo.'),
            ('CRég', False, 'No hay preposición.')]),
        dict(q='En «Confío en tu criterio», «en tu criterio» es…', o=[
            ('Complemento de régimen', True, 'La preposición la exige el verbo.'),
            ('CCL', False, 'No indica lugar.'),
            ('CI', False, 'No se sustituye por «le».'),
            ('CD', False, 'Lleva preposición exigida.')]),
        dict(q='«Se lo conté» — «se» es…', o=[
            ('Variante de «le» (CI)', True, 'Le + lo → se lo.'),
            ('Reflexivo', False, 'No es sobre uno mismo.'),
            ('Pasiva refleja', False, 'Hay sujeto agente (yo).'),
            ('Impersonal', False, 'No.')]),
        dict(q='En «La ley fue aprobada por el Congreso», «por el Congreso» es…', o=[
            ('Complemento agente', True, 'Pasiva perifrástica.'),
            ('CCCausa', False, 'Es quien realiza la acción.'),
            ('Sujeto', False, 'El sujeto es «la ley».'),
            ('CRég', False, 'No.')]),
    ],
    trucos=['Pasa el sujeto a plural: lo que cambia en el verbo confirma la concordancia.', 'Lo que se sustituye por «lo» con ser/estar/parecer es atributo.', 'Escribe siempre la prueba junto a la función en el examen.'],
    errores=['Tomar el CD de «haber» por sujeto.', 'Confundir CPvo con atributo.', 'Llamar CI a cualquier «a + persona» (puede ser CD).'],
    videos=[('bK-VW-rpED0', 'Análisis de 8 oraciones simples con todos los complementos', 'Profe hazte youtuber'),
            ('RgGVn93bCNg', 'Análisis sintáctico de oraciones simples', 'Clases Particulares en Ávila')],
    mas=r'''<p>La RAE explica la terminología gramatical en el <a href="https://www.rae.es/gtg/" rel="noopener" target="_blank">Glosario de términos gramaticales</a>, que usan como referencia muchos correctores de la PAU.</p>''',
)
