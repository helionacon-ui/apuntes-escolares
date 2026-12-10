from ej import *

E = {
    2: [
        orden('Ordena las notas de grave a agudo.', ['do', 're', 'mi', 'fa', 'sol', 'la', 'si'], ['La escala de do.'], ['do, re, mi, fa, sol, la, si.']),
        num('¿Qué intervalo (número) hay de do a sol, subiendo?', 5, ['Cuenta las dos notas: do, re, mi, fa, sol.'], ['5 notas: es una 5.ª.']),
        rel('Une cada signo con lo que hace.', [('sostenido ♯', 'sube medio tono'), ('bemol ♭', 'baja medio tono'), ('becuadro ♮', 'anula la alteración')], ['El becuadro devuelve la nota natural.'], ['♯ sube, ♭ baja, ♮ anula.']),
    ],
    7: [
        vf('Rasgos del canto gregoriano:', [('monódico (una sola melodía)', True), ('a capela', True), ('en latín', True), ('acompañado por orquesta', False)], ['Música litúrgica medieval.'], ['Monódico, a capela, en latín y ritmo libre.']),
        rel('Une cada autor u obra.', [('Cantigas de Santa María', 'Alfonso X'), ('Polifonía renacentista española', 'Tomás Luis de Victoria'), ('Canciones profanas de amor', 'trovadores')], ['Alfonso X, el Sabio.'], ['Alfonso X, Victoria y trovadores.']),
        opc('Varias melodías sonando a la vez es…', ['polifonía', 'monodia', 'unísono'], 0, ['poli = muchas.'], ['Polifonía.']),
    ],
    8: [
        num('¿En qué año se suele situar el final del Barroco musical (muerte de Bach)?', 1750, ['Va de 1600 a…'], ['1750.']),
        rel('Une cada compositor.', [('Vivaldi', 'Las cuatro estaciones (concierto)'), ('Monteverdi', 'primeras óperas (1607)'), ('Händel', 'El Mesías'), ('Bach', 'Conciertos de Brandeburgo')], ['El Mesías es un oratorio.'], ['Vivaldi, Monteverdi, Händel y Bach.']),
        opc('El bajo continuo es…', ['una base armónica que acompaña toda la obra', 'un instrumento de viento', 'una danza'], 0, ['Clave + violonchelo, por ejemplo.'], ['La base armónica del Barroco.']),
    ],
    9: [
        rel('Clasifica cada instrumento en su familia.', [('violín', 'cuerda'), ('flauta', 'madera'), ('trompeta', 'metal'), ('timbal', 'percusión')], ['La flauta es de madera aunque sea de metal.'], ['Cuerda, madera, metal y percusión.']),
        vf('¿Compositor del Clasicismo vienés?', [('Mozart', True), ('Haydn', True), ('Beethoven', True), ('Vivaldi', False)], ['Vivaldi es barroco.'], ['Haydn, Mozart y Beethoven.']),
        opc('Rasgo del Clasicismo:', ['melodías claras y frases simétricas', 'bajo continuo y mucho adorno', 'atonalidad'], 0, ['Equilibrio.'], ['Melodías claras, equilibrio.']),
    ],
    10: [
        rel('Une cada compositor con su corriente.', [('Falla', 'nacionalismo español'), ('Wagner', 'ópera romántica alemana'), ('Verdi', 'ópera romántica italiana'), ('Debussy', 'impresionismo')], ['Debussy es del cambio de siglo.'], ['Falla, Wagner, Verdi y Debussy.']),
        opc('El lied es…', ['una canción para voz y piano', 'una danza popular', 'una sinfonía'], 0, ['Schubert.'], ['Canción con piano (Romanticismo).']),
        orden('Ordena los periodos.', ['Barroco', 'Clasicismo', 'Romanticismo', 'Siglo XX'], ['1600, 1750, 1820, 1900.'], ['Barroco → Clasicismo → Romanticismo → siglo XX.']),
    ],
}
