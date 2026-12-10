from svgs import *
from ._fig import tabla


def figs():
    rows0 = [('aller / venir', 'je suis allé(e), il est venu', AC), ('arriver / partir', 'elle est arrivée, ils sont partis', C2), ('entrer / sortir', 'nous sommes sortis', C3),
             ('monter / descendre', 'tu es descendu(e)', C4), ('naître / mourir', 'elle est née en 2011', C5), ('rester / tomber', 'il est tombé', AC),
             ('pronominales', 'je me suis levé(e), elle s’est lavée', C2), ('todos los demás', 'avoir: j’ai mangé, nous avons vu', MU)]
    f1 = tabla(rows0, x2=160, size=12.5, label='Verbos que forman el passé composé con être')
    rows = [('-er → -é', 'parler → parlé, aller → allé', AC), ('-ir → -i', 'finir → fini, partir → parti', C2), ('-u', 'avoir → eu, lire → lu, voir → vu, venir → venu', C3),
            ('-is / -it', 'prendre → pris, mettre → mis, écrire → écrit', C4), ('Especiales', 'être → été, faire → fait, naître → né', C5)]
    f2 = tabla(rows, x2=120, size=12.5, label='Participios pasados')
    return [('Avoir o être', f1, 'La mayoría usa avoir. Con être van unos 15 verbos de movimiento o cambio de estado y los pronominales.'),
            ('Participios', f2, 'Los participios regulares se forman con la raíz; los irregulares hay que memorizarlos.')]


T = dict(
    n=2, id='passe', titulo='Le passé composé', bloque='Grammaire', saberes=['A4', 'A3'],
    objetivo='Formar el passé composé con avoir y con être, conocer los participios irregulares más frecuentes y hacer la concordancia del participio con être.',
    flash=[
        'passé composé = auxiliar (avoir o être) en presente + participio.',
        'Participios: -er → -é, -ir → -i, y muchos irregulares (fait, pris, vu, eu, été).',
        'Con être: aller, venir, arriver, partir, entrer, sortir, monter, descendre, naître, mourir, rester, tomber, retourner… y los pronominales.',
        'Con être, el participio concuerda con el sujeto: elle est partie, ils sont venus.',
        'Negación: ne + auxiliar + pas + participio: je n’ai pas vu.',
    ],
    cero=[
        'Equivale al pretérito perfecto y al indefinido del español: «he comido» y «comí» son j’ai mangé.',
        'Primero elige el auxiliar; luego pon el participio.',
        'Si el auxiliar es être, mira quién es el sujeto para la terminación (-e, -s, -es).',
    ],
    fondo=[
        ('Con avoir', r'''<p>Es lo más frecuente: <i>Hier, j’<b>ai visité</b> le Musée national d’archéologie subaquatique (ARQVA) à Carthagène. Nous <b>avons pris</b> le bus et nous <b>avons vu</b> des amphores romaines.</i> El participio no concuerda con el sujeto.</p>'''),
        ('Con être', r'''<p>Lo usan los verbos de <b>movimiento o cambio de estado</b>, que pueden recordarse con la «casa de être»: aller/venir, arriver/partir, entrer/sortir, monter/descendre, naître/mourir, rester, tomber, retourner, devenir, revenir. También los <b>pronominales</b>: <i>je me suis levé(e)</i>. El participio concuerda como un adjetivo: <i>Marta <b>est allée</b> à Águilas. Mes cousins <b>sont arrivés</b> hier.</i></p>'''),
        ('Orden de las palabras', r'''<p>La negación rodea al auxiliar: <i>Je <b>n’ai pas</b> fini</i>. Los adverbios cortos van entre auxiliar y participio: <i>J’ai <b>déjà</b> mangé, il a <b>bien</b> dormi</i>. Los pronombres van delante del auxiliar: <i>Je <b>l’</b>ai vu</i>.</p>
<div class="box trap"><b>Cuidado</b> passer y monter pueden llevar avoir si tienen complemento directo: J’ai monté les valises.</div>'''),
    ],
    reel='f3-t2-passe', sim=('auxiliaire', 'Avoir ou être ?', 'Lee la frase, elige el auxiliar y la terminación del participio: verás la explicación.'),
    ejemplos=[
        dict(t='Elegir auxiliar', enun='Complète : «Samedi, nous ___ (aller) à la plage de Calblanque et nous ___ (nager) toute la matinée.»',
             sol='<p>aller va con être (sujeto nous, masculino o mixto: -s). nager va con avoir.</p><p class="sol-ok">sommes allés / avons nagé.</p>'),
        dict(t='Concordancia', enun='Complète : «Ma sœur ___ (naître) en 2012.»',
             sol='<p>naître → être; sujeto femenino singular → -e.</p><p class="sol-ok">est née.</p>'),
        dict(t='Negar', enun='Mets à la forme négative : «Ils ont compris l’exercice.»',
             sol='<p>ne… pas rodea al auxiliar.</p><p class="sol-ok">Ils n’ont pas compris l’exercice.</p>'),
    ],
    test=[
        dict(q='Elle ___ à 7 heures.', o=[
            ('est partie', True, 'partir → être; femenino → -e.'),
            ('a parti', False, 'partir lleva être.'),
            ('est parti', False, 'Falta la concordancia.'),
            ('a partie', False, 'Auxiliar incorrecto.')]),
        dict(q='Participio de «prendre»:', o=[
            ('pris', True, 'prendre → pris.'),
            ('prendu', False, 'No existe.'),
            ('prené', False, 'No existe.'),
            ('prit', False, 'Es otra forma verbal.')]),
        dict(q='Hier, j’___ un film.', o=[
            ('ai vu', True, 'voir → avoir + vu.'),
            ('suis vu', False, 'voir lleva avoir.'),
            ('ai voir', False, 'Hace falta el participio.'),
            ('ai vois', False, 'vois es presente.')]),
        dict(q='Je ___ (se lever) tôt.', o=[
            ('me suis levé', True, 'Los pronominales llevan être.'),
            ('m’ai levé', False, 'Los pronominales no usan avoir.'),
            ('suis me levé', False, 'El pronombre va delante del auxiliar.'),
            ('me lève', False, 'Es presente.')]),
    ],
    trucos=['Dibuja la «casa de être»: subir, bajar, entrar, salir, nacer, morir…', 'Con être, trata el participio como un adjetivo.', 'Los participios irregulares más útiles: eu, été, fait, pris, mis, vu, lu, dit, écrit.'],
    errores=['*J’ai allé → Je suis allé(e).', '*Elle est parti → Elle est partie.', '*Je n’ai vu pas → Je n’ai pas vu.'],
    videos=[('5UmayP5AfFU', 'Le passé composé: explicación en español con ejemplos', 'Kristof Callier')],
    mas=r'''<p>Cuenta en diez frases lo que hiciste el fin de semana pasado. Marca en otro color los verbos con être y comprueba la concordancia.</p>''',
)
