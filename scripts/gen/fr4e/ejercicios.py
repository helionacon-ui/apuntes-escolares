from ej import *

E = {
    1: [
        huecos('Complète : «Je [[suis]] espagnol et j\'[[ai]] quinze ans.» (être, avoir)', ['je suis / j\'ai.'], ['être → je suis.', 'avoir → j\'ai.'], sel=True, extra=['es', 'as']),
        txt('Mets à la forme négative : «Il aime le foot.»', ["il n'aime pas le foot", "Il n'aime pas le foot."], ['ne → n\' delante de vocal.'], ["Il n'aime pas le foot."]),
        txt('Conjugue <b>finir</b> avec «nous».', ['finissons', 'nous finissons'], ['Tipo finir: -issons.'], ['nous finissons.']),
    ],
    2: [
        huecos('Complète : «Hier, elle [[est]] partie à Paris et elle [[a]] visité le Louvre.»', ['partir va con être; visiter con avoir.'], ['est partie (être, concuerda).', 'a visité (avoir).'], sel=True),
        rel('Associe le participe passé.', [('faire', 'fait'), ('prendre', 'pris'), ('voir', 'vu'), ('avoir', 'eu')], ['Irregulares.'], ['fait, pris, vu, eu.']),
        txt('Négation : «J\'ai vu le film.» →', ["je n'ai pas vu le film", "Je n'ai pas vu le film."], ['ne + auxiliar + pas + participio.'], ["Je n'ai pas vu le film."]),
    ],
    3: [
        txt('Imparfait de <b>parler</b> avec «nous».', ['parlions', 'nous parlions'], ['Raíz de nous parlons + -ions.'], ['parl- + -ions: nous parlions.']),
        huecos('«Je [[regardais]] la télé quand le téléphone [[a sonné]].»', ['Fondo: imparfait. Acción puntual: passé composé.'], ['regardais (fondo).', 'a sonné (interrupción).'], sel=True, extra=['ai regardé', 'sonnait']),
        opc('L\'imparfait de <b>être</b> avec «je» :', ["j'étais", "j'êtais", 'je suis été'], 0, ['Es el único irregular.'], ["j'étais."]),
    ],
    4: [
        rel('Associe le futur simple.', [('être (je)', 'je serai'), ('avoir (tu)', 'tu auras'), ('aller (il)', 'il ira'), ('faire (nous)', 'nous ferons')], ['Raíces ser-, aur-, ir-, fer-.'], ['serai, auras, ira, ferons.']),
        txt('Futur proche : «Je ___ étudier ce soir.» (aller)', ['vais'], ['aller + infinitivo.'], ['Je vais étudier.']),
        opc('«S\'il fait beau, nous ___ à la plage.»', ['irons', 'allons aller', 'irions'], 0, ['si + presente → futuro.'], ['nous irons.']),
    ],
    5: [
        huecos('Complète : «Je mange [[du]] pain, [[de la]] confiture et je bois [[de l\']]eau.»', ['du (m.), de la (f.), de l\' (vocal).'], ['du pain, de la confiture, de l\'eau.'], sel=True, extra=['des', 'le']),
        opc('«Je n\'ai pas ___ sucre.»', ['de', 'du', 'le'], 0, ['Tras negación: de.'], ['pas de sucre.']),
        opc('à + le =', ['au', 'à le', 'aux'], 0, ['Contracción.'], ['au.']),
    ],
    6: [
        txt('Féminin de <b>heureux</b>.', ['heureuse'], ['-eux → -euse.'], ['heureuse.']),
        opc('Choisis la bonne phrase.', ['une belle maison', 'une maison belle', 'une beau maison'], 0, ['beau va delante y cambia: belle.'], ['une belle maison.']),
        opc('«C\'est le ___ restaurant de la ville.» (bon)', ['meilleur', 'plus bon', 'mieux'], 0, ['bon → meilleur.'], ['le meilleur.']),
    ],
    7: [
        rel('Remplace par le bon pronom.', [('Je parle à mes parents.', 'Je leur parle.'), ("J'achète le pain.", "Je l'achète."), ('Je vais à Murcie.', "J'y vais."), ("J'ai deux frères.", "J'en ai deux.")], ['à + persona → lui/leur; lugar → y; cantidad → en.'], ['leur, l\', y, en.']),
        opc('Impératif affirmatif : «Mange la pomme» →', ['Mange-la !', 'La mange !', 'Mange la !'], 0, ['Detrás con guion.'], ['Mange-la !']),
        opc('«Tu téléphones à Marie ?» — «Oui, je ___ téléphone.»', ['lui', 'la', 'leur'], 0, ['à + una persona.'], ['lui.']),
    ],
    8: [
        rel('Associe le mot interrogatif.', [('où', 'dónde'), ('quand', 'cuándo'), ('pourquoi', 'por qué'), ('combien', 'cuánto')], ['pourquoi → parce que.'], ['où, quand, pourquoi, combien.']),
        opc('«___ heure est-il ?»', ['Quelle', 'Quel', 'Quels'], 0, ['heure es femenino.'], ['Quelle heure est-il ?']),
        opc('«Le livre ___ je lis est génial.»', ['que', 'qui', 'où'], 0, ['Es COD de «lis».'], ['que (COD).']),
    ],
    9: [
        txt('Impératif de <b>aller</b> (tu).', ['va', 'va !'], ['-er pierde la s, también aller.'], ['Va !']),
        opc('Forme polie pour demander :', ['Je voudrais un café, s\'il vous plaît.', 'Donne un café !', 'Café !'], 0, ['Condicional de cortesía.'], ['Je voudrais…']),
        opc('«Il faut ___ ses devoirs.»', ['faire', 'fait', 'fais'], 0, ['il faut + infinitivo.'], ['Il faut faire.']),
    ],
    10: [
        rel('Associe le nombre.', [('70', 'soixante-dix'), ('80', 'quatre-vingts'), ('90', 'quatre-vingt-dix'), ('75', 'soixante-quinze')], ['70 = 60 + 10.'], ['70, 80, 90 y 75.']),
        opc('«constipé» en français signifie…', ['estreñido', 'resfriado', 'cansado'], 0, ['Falso amigo.'], ['constipé = estreñido; resfriado = enrhumé.']),
        opc('Dans «les amis», on prononce…', ['[lezami] (liaison)', '[le ami]', '[les amis] con s fuerte'], 0, ['Liaison con z.'], ['Liaison: [lezami].']),
    ],
    11: [
        num('¿Cuántos millones de francófonos hay aproximadamente (OIF, 2022)?', 320, ['Unos 300 y pico.'], ['Unos 320 millones.'], tol=20),
        opc('¿En qué continente vive más de la mitad de los francófonos?', ['África', 'Europa', 'América'], 0, ['Kinshasa.'], ['África.']),
        opc('En Francia, las notas son…', ['sobre 20', 'sobre 10', 'letras'], 0, ['Un 10 es aprobar justo.'], ['Sobre 20.']),
    ],
    12: [
        rel('Formel ou informel ?', [('Salut !', 'informel'), ('Madame, Monsieur,', 'formel'), ('Bisous', 'informel'), ('Cordialement', 'formel')], ['Bisous = besos.'], ['Salut y Bisous: informal.', 'Madame, Monsieur y Cordialement: formal.']),
        orden('Ordonne les étapes d\'écriture.', ['Idée', 'Schéma', 'Brouillon', 'Révision'], ['Brouillon = borrador.'], ['Idée → schéma → brouillon → révision.']),
        opc('Dans un récit, l\'imparfait sert à…', ['décrire le fond (descripción)', 'les actions ponctuelles', 'le futur'], 0, ['Fondo vs acciones.'], ['Fondo; passé composé para acciones.']),
    ],
}
