from svgs import *
from ._fig import tabla


def figs():
    b = '<rect x="170" y="50" width="200" height="90" rx="8" fill="none" stroke="' + FG + '" stroke-width="2"/>' + txt(362, 132, 'la boîte', MU, 11, 'end')
    for cx, cy, ty, t, c in [(270, 88, 112, 'dans', AC), (270, 40, 26, 'sur', C2), (270, 152, 176, 'sous', C3), (130, 95, 119, 'à gauche de', C4), (410, 95, 119, 'à droite de', C5)]:
        b += f'<circle cx="{cx}" cy="{cy}" r="7" fill="{c}"/>' + txt(cx, ty, t, c, 13, 'middle', True)
    b += txt(270, 205, 'devant · derrière · entre · à côté de · en face de', FG, 13, 'middle')
    f1 = svg(540, 218, b, 'Les prépositions de lieu')
    rows = [('La famille', 'le père, la mère, le frère, la sœur, les grands-parents', AC), ('La maison', 'la cuisine, le salon, la chambre, la salle de bains', C2),
            ('La ville', 'la place, la mairie, le marché, la gare, le port', C3), ('Possessifs', 'mon / ma / mes · ton / ta / tes · son / sa / ses', C4)]
    f2 = tabla(rows, x2=110, size=12.5, label='Vocabulaire de base')
    return [('Où est le chat ?', f1, 'Sur = encima; sous = debajo; dans = dentro.'),
            ('Vocabulaire', f2, 'Mon amie (no *ma amie): delante de vocal se usa mon.')]


T = dict(
    n=6, id='famille-ville', titulo='Ma famille, ma maison, ma ville', bloque='Lexique', saberes=['A5', 'A3', 'A4'],
    objetivo='Describir la familia, la casa y la ciudad con el vocabulario básico, usar los posesivos y las preposiciones de lugar, y explicar dónde están las cosas y cómo llegar a un sitio.',
    flash=[
        'Posesivos: mon, ma, mes; ton, ta, tes; son, sa, ses.',
        'Delante de vocal: mon amie, mon école.',
        'Il y a = hay.',
        'Lugar: dans, sur, sous, devant, derrière, à côté de, en face de.',
        'Direcciones: tout droit, à gauche, à droite.',
    ],
    cero=[
        'Hablar de casa y familia es un tema clásico de examen.',
        'Muchas palabras se parecen al español: la famille, la place.',
        'El posesivo concuerda con la cosa poseída.',
    ],
    fondo=[
        ('La famille', r'''<p><i>le père, la mère, les parents, le frère, la sœur, le grand-père, la grand-mère, l’oncle, la tante, le cousin, la cousine</i>. Posesivos: <b>mon</b> frère, <b>ma</b> sœur, <b>mes</b> parents; <b>ton</b>, <b>ta</b>, <b>tes</b>; <b>son</b>, <b>sa</b>, <b>ses</b> (de él o de ella). Ante vocal, <b>mon</b>: <i>mon amie</i>.</p>'''),
        ('La maison', r'''<p><i>la cuisine, le salon, la salle à manger, la chambre, la salle de bains, le jardin, la terrasse</i>. Para describir: <i>Il y a trois chambres. Dans ma chambre, il y a un lit, un bureau et une armoire. Le chat est sous le lit.</i> Preposiciones: <i>dans, sur, sous, devant, derrière, entre, à côté de, en face de, à gauche de, à droite de</i>.</p>'''),
        ('La ville', r'''<p><i>la place, la mairie, la gare, le port, le marché, la bibliothèque, le musée, la plage, le centre commercial</i>. Para orientar: <i>Allez tout droit, tournez à gauche, prenez la deuxième rue à droite. La gare est en face du port.</i> Ojo: <i>de + le = du</i>: <i>à côté du musée</i>.</p>
<div class="box"><b>Exemple</b> J’habite à Cartagena. C’est une ville au bord de la mer. Il y a un port, un théâtre romain et beaucoup de musées.</div>'''),
    ],
    reel='f1-t6-famille', sim=('ou', 'Où est-ce ?', 'Lee la frase y elige la preposición o el posesivo correcto.'),
    ejemplos=[
        dict(t='Possessifs', enun='Completa: ___ (mi) mère, ___ (mis) cousins, ___ (mi) amie, ___ (su) frère.',
             sol='<p>Concordancia con lo poseído y regla de la vocal.</p><p class="sol-ok">ma mère, mes cousins, mon amie, son frère.</p>'),
        dict(t='Ma chambre', enun='Describe tu habitación en tres frases.',
             sol='<p>Il y a + preposiciones.</p><p class="sol-ok">Dans ma chambre, il y a un lit et un bureau. Le bureau est à côté de la fenêtre. Mon sac est sous le lit.</p>'),
        dict(t='Itinéraire', enun='Explica cómo ir del instituto a la plaza: recto, segunda a la izquierda.',
             sol='<p>Imperativo de vous.</p><p class="sol-ok">Allez tout droit, puis prenez la deuxième rue à gauche. La place est en face de la mairie.</p>'),
    ],
    test=[
        dict(q='___ amie s’appelle Inès.', o=[
            ('Mon', True, 'Delante de vocal.'),
            ('Ma', False, 'Ante vocal se usa mon.'),
            ('Mes', False, 'Es plural.'),
            ('Me', False, 'No.')]),
        dict(q='Le chat est ___ la table (debajo).', o=[
            ('sous', True, 'Debajo.'),
            ('sur', False, 'Encima.'),
            ('dans', False, 'Dentro.'),
            ('devant', False, 'Delante.')]),
        dict(q='«La mairie» es…', o=[
            ('el ayuntamiento', True, 'Mairie = ayuntamiento.'),
            ('el mercado', False, 'Le marché.'),
            ('la estación', False, 'La gare.'),
            ('el mar', False, 'La mer.')]),
        dict(q='À côté ___ musée.', o=[
            ('du', True, 'de + le = du.'),
            ('de le', False, 'Se contrae.'),
            ('des', False, 'Plural.'),
            ('au', False, 'Es à + le.')]),
    ],
    trucos=['Ma + vocal → mon.', 'Il y a = hay.', 'Sur arriba, sous abajo.'],
    errores=['*ma amie.', '*de le.', 'Confundir sur y sous.'],
    videos=[('TpABOX4GiBI', 'La familia en francés: vocabulario y pronunciación', 'Lección Francés Fácil')],
    mas=r'''<p>Dibuja el plano de tu casa o de tu barrio y escribe debajo cinco frases en francés diciendo dónde está cada cosa.</p>''',
)
