from svgs import *
from ._fig import tabla


def figs():
    rows = [('Futur proche', 'aller (présent) + infinitif: je vais partir', AC), ('Futur simple', 'infinitif + -ai, -as, -a, -ons, -ez, -ont', C2),
            ('-re', 'pierde la e: prendre → je prendrai', C3), ('Passé récent', 'venir de + infinitif: je viens de manger', C4)]
    f1 = tabla(rows, x2=135, size=12.5, label='Futuros y pasado reciente')
    rows2 = [('être', 'je serai', AC), ('avoir', 'j’aurai', C2), ('aller', 'j’irai', C3), ('faire', 'je ferai', C4),
             ('venir', 'je viendrai', C5), ('pouvoir', 'je pourrai', AC), ('vouloir', 'je voudrai', C2), ('voir', 'je verrai', C3)]
    f2 = tabla(rows2, x2=110, size=12.5, label='Futuros irregulares')
    return [('Formas de futuro', f1, 'El futur proche es muy oral; el futur simple sirve para predicciones, promesas y planes más lejanos.'),
            ('Raíces irregulares', f2, 'Las terminaciones son siempre las mismas; solo cambia la raíz.')]


T = dict(
    n=4, id='futur', titulo='Le futur proche et le futur simple', bloque='Grammaire', saberes=['A4', 'A3'],
    objetivo='Hablar de planes y predicciones con el futur proche y el futur simple, conocer las raíces irregulares y usar el passé récent (venir de).',
    flash=[
        'futur proche: aller + infinitivo (je vais étudier).',
        'futur simple: infinitivo + -ai, -as, -a, -ons, -ez, -ont.',
        'Raíces irregulares: ser-, aur-, ir-, fer-, viendr-, pourr-, voudr-, verr-, devr-, saur-.',
        'si + presente, futuro: S’il fait beau, nous irons à la plage.',
        'passé récent: venir de + infinitivo = «acabar de».',
    ],
    cero=[
        'El futur proche es como «voy a + infinitivo»: je vais manger.',
        'El futur simple es como «comeré»: je mangerai.',
        'Las terminaciones del futur simple recuerdan al verbo avoir: ai, as, a, (av)ons, (av)ez, ont.',
    ],
    fondo=[
        ('Futur proche', r'''<p>Se forma con <b>aller</b> en presente + infinitivo: <i>Ce soir, je <b>vais regarder</b> le match. Nous <b>allons visiter</b> le château de Lorca.</i> Expresa algo cercano o ya decidido. Negación: <i>je <b>ne vais pas</b> sortir</i>.</p>'''),
        ('Futur simple', r'''<p>Se añade al <b>infinitivo</b> -ai, -as, -a, -ons, -ez, -ont: <i>je parlerai, tu finiras</i>. Los verbos en -re pierden la e: <i>prendre → je prendrai</i>. Las raíces irregulares hay que memorizarlas: <i>être → ser-, avoir → aur-, aller → ir-, faire → fer-, venir → viendr-, voir → verr-, pouvoir → pourr-</i>. Se usa para predicciones y promesas: <i>En 2050, il <b>fera</b> plus chaud à Murcie. Je te <b>téléphonerai</b> demain.</i></p>'''),
        ('Condiciones y passé récent', r'''<p>Con <b>si</b> + presente, la consecuencia va en futuro: <i>Si tu étudies, tu <b>réussiras</b></i>. Nunca futuro después de si. Para algo recién terminado: <b>venir de</b> + infinitivo: <i>Le bus <b>vient de partir</b></i> (el autobús acaba de salir).</p>
<div class="box trap"><b>Cuidado</b> Detrás de quand se usa futuro, no presente como en español: Quand je serai grand… (cuando sea mayor).</div>'''),
    ],
    reel='f4-t4-futur', sim=('futur', 'Machine à futur', 'Elige un verbo y una persona: el simulador construye el futur proche y el futur simple y avisa si la raíz es irregular.'),
    ejemplos=[
        dict(t='Futur proche', enun='Écris au futur proche : «Nous partons à Murcie.»',
             sol='<p>aller en presente (nous allons) + infinitivo.</p><p class="sol-ok">Nous allons partir à Murcie.</p>'),
        dict(t='Futur simple', enun='Complète : «L’été prochain, je ___ (aller) en France et j’___ (avoir) seize ans.»',
             sol='<p>Raíces irregulares: ir- y aur-.</p><p class="sol-ok">j’irai / j’aurai.</p>'),
        dict(t='Condición', enun='Complète : «S’il ___ (pleuvoir), nous ___ (rester) à la maison.»',
             sol='<p>si + presente; consecuencia en futuro.</p><p class="sol-ok">pleut / resterons.</p>'),
    ],
    test=[
        dict(q='Futur simple de «être», je:', o=[
            ('je serai', True, 'Raíz ser-.'),
            ('je être', False, 'Falta conjugar.'),
            ('j’étrai', False, 'No existe.'),
            ('je suis', False, 'Es presente.')]),
        dict(q='Demain, nous ___ un examen.', o=[
            ('allons faire', True, 'aller + infinitivo.'),
            ('allons fait', False, 'Tras aller va infinitivo.'),
            ('faisons allé', False, 'Orden incorrecto.'),
            ('vont faire', False, 'vont es de ils.')]),
        dict(q='Si tu viens, je ___ content.', o=[
            ('serai', True, 'si + presente → futuro.'),
            ('serais', False, 'Es condicional.'),
            ('suis été', False, 'No existe.'),
            ('étais', False, 'Es imparfait.')]),
        dict(q='«Acabo de llegar» en francés:', o=[
            ('Je viens d’arriver.', True, 'venir de + infinitivo.'),
            ('Je finis d’arriver.', False, 'finir de no se usa así.'),
            ('Je vais arriver.', False, 'Es futuro.'),
            ('J’arrive juste.', False, 'Cambia el sentido.')]),
    ],
    trucos=['Futur simple: piensa en el infinitivo + avoir.', 'Repite la lista de raíces: ser, aur, ir, fer, pourr, voudr.', 'demain, l’année prochaine, dans deux ans: marcadores de futuro.'],
    errores=['*Si tu viendras → Si tu viens.', '*je prendreai → je prendrai.', '*Je vais à partir → Je vais partir.'],
    videos=[('7DDYeilRsXQ', 'El futuro en francés: futuro simple y próximo', 'Clases de Francés Fácil con Nelson')],
    mas=r'''<p>Escribe cómo imaginas tu vida en 2040 (diez frases en futur simple): dónde vivirás, en qué trabajarás, cómo será Cartagena.</p>''',
)
