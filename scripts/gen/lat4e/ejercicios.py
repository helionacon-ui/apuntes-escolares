from ej import *

E = {
    1: [
        vf('¿Es una lengua romance?', [('rumano', True), ('italiano', True), ('inglés', False), ('gallego', True), ('euskera', False)], ['Romance = viene del latín.'], ['Rumano, italiano y gallego vienen del latín.', 'El inglés es germánico; el euskera, preindoeuropeo.']),
        opc('En la pronunciación clásica, <b>Cicero</b> se lee…', ['Kíkero', 'Thíthero', 'Chíchero'], 0, ['c = /k/.'], ['c siempre como /k/: Kíkero.']),
        opc('¿Dónde va el acento en <b>dominus</b> (penúltima breve)?', ['DO-mi-nus', 'do-MI-nus', 'do-mi-NUS'], 0, ['Si la penúltima es breve, acento en la antepenúltima.'], ['Antepenúltima: DÓ-mi-nus.']),
    ],
    2: [
        rel('Une cada caso con su función principal.', [('nominativo', 'sujeto'), ('acusativo', 'complemento directo'), ('genitivo', 'complemento del nombre'), ('dativo', 'complemento indirecto')], ['Genitivo: «de».'], ['Nom: sujeto.', 'Ac: CD.', 'Gen: CN.', 'Dat: CI.']),
        txt('Escribe el acusativo singular de <b>puella, -ae</b>.', ['puellam'], ['Acusativo singular de la 1.ª: -am.'], ['puell- + -am = puellam.']),
        opc('<b>Puellae rosam dant</b>. ¿Qué es «puellae»?', ['sujeto (nominativo plural)', 'CD', 'vocativo'], 0, ['dant es plural; busca el sujeto.'], ['Puellae, nominativo plural: «las niñas dan una rosa».']),
    ],
    3: [
        txt('Escribe el genitivo singular de <b>dominus</b>.', ['domini'], ['Segunda declinación: -i.'], ['dominus, domini.']),
        opc('El nominativo plural de <b>templum</b> es…', ['templa', 'templi', 'templos'], 0, ['Regla del neutro: plural en -a.'], ['templa.']),
        huecos('Concierta: «puella [[bona]]» y «templum [[bonum]]».', ['bonus, bona, bonum.'], ['puella es femenino: bona.', 'templum es neutro: bonum.'], sel=True, extra=['bonus']),
    ],
    4: [
        orden('Ordena el presente de <b>sum</b>.', ['sum', 'es', 'est', 'sumus', 'estis', 'sunt'], ['yo soy, tú eres…'], ['sum, es, est, sumus, estis, sunt.']),
        txt('Traduce <b>amant</b>.', ['aman', 'ellos aman', 'ellas aman'], ['-nt = 3.ª persona plural.'], ['ama- + -nt: ellos aman.']),
        rel('Une cada infinitivo con su conjugación.', [('amare', '1.ª'), ('habere', '2.ª'), ('legere', '3.ª'), ('audire', '4.ª')], ['-āre, -ēre, -ĕre, -īre.'], ['amāre 1.ª; habēre 2.ª; legĕre 3.ª; audīre 4.ª.']),
    ],
    5: [
        txt('¿Cuál es el tema de <b>rex, regis</b>?', ['reg', 'reg-'], ['Genitivo sin -is.'], ['regis → reg-.']),
        opc('¿Qué palabra es de la tercera declinación?', ['miles, militis', 'rosa, rosae', 'dominus, domini'], 0, ['Genitivo en -is.'], ['militis acaba en -is.']),
        opc('El acusativo plural de <b>nomen</b> (neutro) es…', ['nomina', 'nomines', 'nomenes'], 0, ['Neutro: N = V = Ac; plural en -a.'], ['nomina.']),
    ],
    6: [
        rel('Une cada expresión con su traducción.', [('in urbem', 'a la ciudad'), ('in urbe', 'en la ciudad'), ('cum amicis', 'con los amigos'), ('Romam', 'a Roma')], ['in + acusativo: movimiento.'], ['in urbem: hacia.', 'in urbe: en.', 'cum + ablativo: con.', 'Romam: a Roma, sin preposición.']),
        opc('La preposición <b>sine</b> (sin) rige…', ['ablativo', 'acusativo', 'genitivo'], 0, ['a/ab, cum, de, e/ex, sine, pro.'], ['Ablativo.']),
        opc('<b>res, rei</b> es de la…', ['quinta declinación', 'cuarta', 'primera'], 0, ['Genitivo en -ei.'], ['Quinta.']),
    ],
    7: [
        rel('Une cada forma con su tiempo.', [('amabam', 'imperfecto: amaba'), ('amabo', 'futuro: amaré'), ('amavi', 'perfecto: amé'), ('legam', 'futuro: leeré')], ['-ba- es imperfecto.'], ['amabam: imperfecto.', 'amabo: futuro.', 'amavi: perfecto.', 'legam: futuro (3.ª).']),
        txt('Traduce <b>laudaverunt</b> (laudo, -are: alabar).', ['alabaron', 'ellos alabaron', 'han alabado'], ['-erunt: 3.ª plural del perfecto.'], ['laudav- + -erunt: alabaron.']),
        opc('<b>ego</b> significa…', ['yo', 'tú', 'él'], 0, ['Como «ego».'], ['ego = yo; tu = tú; is = él.']),
    ],
    8: [
        orden('Ordena el método de traducción.', ['Buscar el verbo', 'Buscar el sujeto en nominativo', 'Analizar los complementos por su caso', 'Reordenar en castellano'], ['Primero el verbo.'], ['Verbo, sujeto, complementos, reordenar.']),
        txt('Traduce: <b>Marcus rosam puellae dat</b>.', ['Marco da una rosa a la niña', 'Marco da la rosa a la niña', 'marco da una rosa a la nina'], ['dat: verbo. rosam: CD. puellae: CI (dativo).'], ['Marcus (suj.) dat (verbo) rosam (CD) puellae (CI).', 'Marco da una rosa a la niña.']),
        rel('Une cada conjunción con su tipo.', [('et', 'copulativa'), ('sed', 'adversativa'), ('aut', 'disyuntiva'), ('nam', 'explicativa')], ['sed = pero.'], ['et: y.', 'sed: pero.', 'aut: o.', 'nam: pues.']),
    ],
    9: [
        rel('¿Patrimonial o cultismo?', [('ojo', 'patrimonial'), ('ocular', 'cultismo'), ('llave', 'patrimonial'), ('clave', 'cultismo')], ['Los cultismos cambian poco.'], ['ojo y llave: patrimoniales.', 'ocular y clave: cultismos.']),
        opc('<b>filium</b> evolucionó a «hijo». ¿Qué regla se ve?', ['f- > h- y pérdida de -m', 'diptongación', 'sonorización'], 0, ['Mira la primera letra.'], ['f- inicial > h-; la -m final se pierde.']),
        opc('¿Qué latinismo está bien usado?', ['grosso modo', 'a grosso modo', 'groso modo'], 0, ['Sin «a».'], ['grosso modo.']),
    ],
    10: [
        orden('Ordena las etapas de Roma.', ['Monarquía', 'República', 'Imperio'], ['753, 509, 27 a. C.'], ['Monarquía → República → Imperio.']),
        num('¿En qué año cayó el Imperio romano de Occidente?', 476, ['Siglo V d. C.'], ['476.']),
        opc('En la República, el poder ejecutivo lo tenían…', ['dos cónsules', 'un emperador', 'siete reyes'], 0, ['Elegidos cada año.'], ['Dos cónsules anuales.']),
    ],
    11: [
        rel('Une cada dios romano.', [('Júpiter', 'rey de los dioses'), ('Neptuno', 'mar'), ('Marte', 'guerra'), ('Venus', 'amor')], ['Equivale a Zeus.'], ['Júpiter: rey.', 'Neptuno: mar.', 'Marte: guerra.', 'Venus: amor.']),
        rel('Une cada autor con su obra.', [('Virgilio', 'Eneida'), ('Ovidio', 'Metamorfosis'), ('César', 'La guerra de las Galias')], ['Ovidio cuenta transformaciones.'], ['Virgilio: Eneida.', 'Ovidio: Metamorfosis.', 'César: Galias.']),
        opc('Una <b>insula</b> era…', ['un bloque de pisos', 'una isla de recreo', 'una casa de lujo'], 0, ['La domus era la casa de los ricos.'], ['Bloque de viviendas.']),
    ],
    12: [
        orden('Ordena la historia de Cartagena.', ['Fundación de Qart Hadasht por Asdrúbal', 'Toma por Escipión', 'Carthago Nova, capital de la Carthaginense'], ['h. 227, 209 a. C. y época de Diocleciano.'], ['Fundación púnica → conquista romana → capital provincial.']),
        num('¿En qué año (a. C.) llegaron los romanos a Hispania?', 218, ['Segunda guerra púnica.'], ['218 a. C.']),
        vf('Patrimonio romano de Cartagena…', [('Teatro Romano', True), ('Casa de la Fortuna', True), ('Augusteum', True), ('Alhambra', False)], ['La Alhambra es nazarí, en Granada.'], ['Teatro, Casa de la Fortuna y Augusteum.']),
    ],
}
