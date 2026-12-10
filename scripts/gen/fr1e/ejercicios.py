from ej import *

E = {
    1: [
        huecos('Complète : «Nous [[sommes]] espagnols. Ils [[ont]] treize ans.»', ['être: nous sommes; avoir: ils ont.'], ['sommes, ont.'], sel=True, extra=['avons', 'sont']),
        opc('«Tengo 12 años» en français :', ["J'ai douze ans.", 'Je suis douze ans.', 'Je douze ans.'], 0, ['L\'âge va avec avoir.'], ["J'ai douze ans."]),
        rel('Associe.', [("Je m'appelle…", 'Me llamo…'), ("J'habite à…", 'Vivo en…'), ('Salut !', '¡Hola! (informal)'), ('Au revoir', 'Adiós')], ['habiter = vivir.'], ["Je m'appelle, j'habite, salut, au revoir."]),
    ],
    6: [
        huecos('«[[Ma]] mère, [[mon]] père et [[mes]] frères.»', ['ma (f.), mon (m.), mes (pl.).'], ['ma mère, mon père, mes frères.'], sel=True, extra=['ta', 'ses']),
        opc('«Mi amiga» se dice…', ['mon amie', 'ma amie', 'mes amie'], 0, ['Delante de vocal: mon.'], ['mon amie.']),
        rel('Associe la préposition.', [('sur', 'encima de'), ('sous', 'debajo de'), ('devant', 'delante de'), ('derrière', 'detrás de')], ['sous = debajo.'], ['sur, sous, devant, derrière.']),
    ],
}
