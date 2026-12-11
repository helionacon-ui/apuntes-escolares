from ej import *

E = {
    1: [
        vf('Rasgos del Antiguo Régimen:', [('sociedad estamental', True), ('monarquía absoluta', True), ('economía agraria de subsistencia', True), ('sufragio universal', False)], ['Privilegios.'], ['Estamentos, absolutismo y economía agraria.']),
        rel('Une cada pensador ilustrado con su idea.', [('Montesquieu', 'división de poderes'), ('Rousseau', 'soberanía popular, contrato social'), ('Voltaire', 'tolerancia religiosa'), ('Locke', 'derechos naturales: vida, libertad, propiedad')], ['El espíritu de las leyes.'], ['Montesquieu, Rousseau, Voltaire y Locke.']),
        opc('«Todo para el pueblo, pero sin el pueblo» resume…', ['el despotismo ilustrado', 'la democracia', 'el liberalismo'], 0, ['Reyes reformistas absolutos.'], ['El despotismo ilustrado.']),
    ],
    2: [
        orden('Ordena.', ['Declaración de Independencia de EE. UU. (1776)', 'Toma de la Bastilla (1789)', 'El Terror (1793-1794)', 'Código Civil napoleónico (1804)'], ['EE. UU. es anterior.'], ['1776 → 1789 → 1793 → 1804.']),
        num('Día y mes de la toma de la Bastilla: escribe el día (julio de 1789).', 14, ['Fiesta nacional francesa.'], ['14 de julio.']),
        opc('El Terror está asociado a…', ['Robespierre', 'Napoleón', 'Luis XVI'], 0, ['Convención jacobina.'], ['Robespierre.']),
    ],
    3: [
        num('Año de la unificación de Alemania (Imperio).', 1871, ['Tras la guerra franco-prusiana.'], ['1871.']),
        rel('Une cada personaje con su unificación.', [('Cavour', 'Italia'), ('Garibaldi', 'Italia'), ('Bismarck', 'Alemania')], ['«Sangre y hierro».'], ['Cavour y Garibaldi: Italia; Bismarck: Alemania.']),
        opc('El Congreso de Viena (1815) quiso…', ['restaurar las monarquías absolutas', 'extender la revolución', 'unificar Italia'], 0, ['Santa Alianza.'], ['Restaurar el absolutismo.']),
    ],
    4: [
        opc('La Revolución industrial empieza en…', ['Gran Bretaña, finales del siglo XVIII', 'Francia, 1789', 'EE. UU., 1900'], 0, ['Carbón y vapor.'], ['Gran Bretaña.']),
        num('Año del ferrocarril Liverpool-Mánchester.', 1830, ['Primera línea de pasajeros.'], ['1830.']),
        rel('¿Primera o segunda Revolución industrial?', [('máquina de vapor', 'primera'), ('electricidad', 'segunda'), ('carbón y textil', 'primera'), ('petróleo y química', 'segunda')], ['La segunda, desde 1870.'], ['Vapor y textil: primera; electricidad y petróleo: segunda.']),
    ],
    5: [
        orden('Ordena la evolución del movimiento obrero.', ['Ludismo', 'Cartismo', 'Sindicatos', 'Partidos obreros'], ['El ludismo rompía máquinas.'], ['Ludismo → cartismo → sindicatos → partidos.']),
        rel('¿Marx o Bakunin?', [('dictadura del proletariado', 'Marx'), ('abolición inmediata del Estado', 'Bakunin'), ('plusvalía', 'Marx')], ['Bakunin, anarquista.'], ['Marx: proletariado y plusvalía; Bakunin: abolir el Estado.']),
        num('Año en que Nueva Zelanda concede el voto a las mujeres.', 1893, ['Finales del XIX.'], ['1893.']),
    ],
    6: [
        opc('La Conferencia de Berlín (1884-1885) sirvió para…', ['fijar reglas del reparto de África', 'terminar la Primera Guerra Mundial', 'crear la ONU'], 0, ['Imperialismo.'], ['Repartir África.']),
        rel('Forma de dominio colonial.', [('colonia', 'gobierno directo de la metrópoli'), ('protectorado', 'se mantiene el gobierno local bajo control exterior'), ('dominio', 'autogobierno con colonos de origen europeo (Canadá)')], ['Marruecos fue protectorado.'], ['Colonia, protectorado y dominio.']),
        vf('Consecuencias del imperialismo:', [('explotación de recursos', True), ('fronteras artificiales', True), ('rivalidad entre potencias', True), ('fin de las guerras', False)], ['Causa de la IGM.'], ['Explotación, fronteras artificiales, rivalidades.']),
    ],
    7: [
        vf('Causas de la Primera Guerra Mundial:', [('imperialismo', True), ('nacionalismos', True), ('sistema de alianzas', True), ('crac de 1929', False)], ['El crac es posterior.'], ['Imperialismo, nacionalismos, armamento y alianzas.']),
        num('Año de 1917 en que… ¿en qué año entra EE. UU. en la guerra?', 1917, ['El mismo año en que sale Rusia.'], ['1917.']),
        orden('Ordena.', ['Sarajevo (1914)', 'Revolución de Octubre (1917)', 'Tratado de Versalles (1919)', 'Creación de la URSS (1922)'], ['Versalles tras el armisticio.'], ['1914 → 1917 → 1919 → 1922.']),
    ],
    8: [
        num('Año del crac de Wall Street.', 1929, ['Jueves negro.'], ['1929.']),
        orden('Ordena.', ['Mussolini en el poder (1922)', 'Crac de Wall Street (1929)', 'Hitler canciller (1933)'], ['Mussolini fue el primero.'], ['1922 → 1929 → 1933.']),
        opc('El New Deal de Roosevelt se basaba en…', ['la intervención del Estado en la economía', 'el liberalismo puro', 'la planificación soviética'], 0, ['Keynes.'], ['Intervención estatal.']),
    ],
    9: [
        num('Año del inicio de la Segunda Guerra Mundial (invasión de Polonia).', 1939, ['1 de septiembre.'], ['1939.']),
        vf('Batallas del giro de la guerra (1942-1943):', [('Stalingrado', True), ('Midway', True), ('El Alamein', True), ('Verdún', False)], ['Verdún es de la IGM.'], ['Stalingrado, Midway y El Alamein.']),
        num('Millones de judíos asesinados en el Holocausto (aprox.).', 6, ['Genocidio planificado.'], ['Unos 6 millones.'], u='millones'),
    ],
    10: [
        rel('¿Bloque occidental u oriental?', [('OTAN (1949)', 'occidental'), ('Pacto de Varsovia (1955)', 'oriental'), ('Plan Marshall', 'occidental')], ['Varsovia: URSS.'], ['OTAN y Plan Marshall occidentales; Varsovia oriental.']),
        num('Año de la crisis de los misiles de Cuba.', 1962, ['Kennedy y Jruschov.'], ['1962.']),
        opc('La Conferencia de Bandung (1955) dio origen a…', ['los países no alineados', 'la OTAN', 'la ONU'], 0, ['Tercer Mundo.'], ['Los no alineados.']),
    ],
    11: [
        orden('Ordena.', ['Tratados de Roma (1957)', 'Perestroika (1985)', 'Caída del muro de Berlín (1989)', 'Tratado de Maastricht (1992)'], ['El muro cae antes de Maastricht.'], ['1957 → 1985 → 1989 → 1992.']),
        num('Año de la disolución de la URSS.', 1991, ['Dos años tras el muro.'], ['1991.']),
        opc('La CECA (1951) agrupaba la producción de…', ['carbón y acero', 'trigo', 'petróleo'], 0, ['Germen de la UE.'], ['Carbón y acero.']),
    ],
    12: [
        num('¿Cuántos ODS tiene la Agenda 2030?', 17, ['ONU, 2015.'], ['17.']),
        num('Año del Acuerdo de París sobre el clima.', 2015, ['El mismo año que la Agenda 2030.'], ['2015.']),
        orden('Ante una noticia histórica dudosa en redes…', ['Identificar la fuente', 'Contrastar con otras fuentes fiables', 'Comprobar fecha y contexto', 'Decidir si es fiable'], ['Método del historiador.'], ['Fuente → contraste → contexto → valoración.']),
    ],
}
