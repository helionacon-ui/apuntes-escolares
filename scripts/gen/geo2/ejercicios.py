from ej import *

E = {
    1: [
        num('Número de municipios de la Región de Murcia.', 45, ['Uniprovincial.'], ['45.']),
        num('Número de comunidades autónomas de España.', 17, ['Más Ceuta y Melilla.'], ['17 (y 2 ciudades autónomas).']),
        num('Año de entrada de España en las Comunidades Europeas.', 1986, ['1 de enero.'], ['1986.']),
    ],
    2: [
        rel('Tipo de roquedo.', [('oeste peninsular (Galicia, Extremadura)', 'silíceo'), ('Z invertida (Pirineos, Ibérico, Béticas)', 'calizo'), ('depresiones del Ebro y del Guadalquivir', 'arcilloso'), ('Canarias', 'volcánico')], ['Silíceo: granito y pizarra.'], ['Silíceo, calizo, arcilloso y volcánico.']),
        opc('Pirineos y Béticas se levantan en…', ['la orogenia alpina (Terciario)', 'la orogenia herciniana', 'el Cuaternario'], 0, ['Cordilleras jóvenes.'], ['Orogenia alpina.']),
        opc('La Región de Murcia se sitúa en…', ['las Cordilleras Béticas', 'la Meseta', 'el Sistema Ibérico'], 0, ['Sierra Espuña.'], ['Las Cordilleras Béticas.']),
    ],
    3: [
        rel('Dominio climático.', [('más de 1 000 mm y temperaturas suaves', 'oceánico'), ('menos de 300 mm y aridez', 'mediterráneo seco del sureste'), ('inviernos fríos y gran amplitud en el interior', 'mediterráneo continentalizado')], ['Murcia: sureste.'], ['Oceánico, seco del sureste y continentalizado.']),
        num('Un mes con T = 25 °C y P = 10 mm. ¿Cuál es el doble de T para comparar?', 50, ['Mes seco si P < 2T.'], ['2 · 25 = 50; 10 < 50: mes seco.']),
        opc('El tiempo estable y seco del verano se debe sobre todo al…', ['anticiclón de las Azores', 'frente polar', 'monzón'], 0, ['Altas presiones subtropicales.'], ['Anticiclón de las Azores.']),
    ],
    4: [
        rel('Ríos de cada vertiente.', [('cantábrica', 'cortos, caudalosos y regulares'), ('atlántica', 'largos y de gran cuenca'), ('mediterránea', 'irregulares, con estiaje y crecidas')], ['El Segura es mediterráneo.'], ['Cantábrica, atlántica y mediterránea.']),
        opc('El trasvase Tajo-Segura lleva agua…', ['de la cabecera del Tajo a la cuenca del Segura', 'del Ebro a Murcia', 'del mar a Cartagena'], 0, ['Desde Entrepeñas y Buendía.'], ['Del Tajo al Segura.']),
        num('Año en que el Mar Menor recibió personalidad jurídica.', 2022, ['Ley 19/2022.'], ['2022.']),
    ],
    5: [
        rel('Vegetación de cada dominio.', [('oceánico', 'bosque caducifolio (haya, roble)'), ('mediterráneo', 'bosque perennifolio (encina, alcornoque)'), ('sureste árido', 'pino carrasco, esparto, palmito'), ('Canarias', 'laurisilva')], ['Haya: hoja caduca.'], ['Caducifolio, perennifolio, estepa y laurisilva.']),
        num('Número de parques nacionales en España.', 16, ['Desde 2021.'], ['16.']),
        opc('Los pisos de vegetación en la montaña dependen sobre todo de…', ['la altitud', 'la longitud', 'la población'], 0, ['Cliserie.'], ['La altitud.']),
    ],
    6: [
        num('Año del Informe Brundtland (desarrollo sostenible).', 1987, ['Finales de los 80.'], ['1987.']),
        rel('¿Mitigación o adaptación?', [('energías renovables', 'mitigación'), ('no construir en ramblas', 'adaptación'), ('reducir el uso del coche', 'mitigación'), ('desaladoras ante la sequía', 'adaptación')], ['Mitigar: reducir emisiones.'], ['Renovables y menos coche: mitigación; ramblas y desaladoras: adaptación.']),
        opc('Riesgo = peligro × exposición × …', ['vulnerabilidad', 'densidad', 'altitud'], 0, ['Fragilidad de lo expuesto.'], ['Vulnerabilidad.']),
    ],
    7: [
        num('TBN = 7 ‰ y TBM = 9 ‰. Crecimiento natural (‰).', -2, ['TBN − TBM.'], ['7 − 9 = −2 ‰.'], u='‰'),
        num('ICF necesario para el relevo generacional.', 2.1, ['Hijos por mujer.'], ['2,1.'], tol=0.01),
        opc('La pirámide de población española actual es…', ['regresiva, envejecida', 'progresiva', 'estacionaria y joven'], 0, ['ICF muy bajo.'], ['Regresiva.']),
    ],
    8: [
        num('Una región de 1,5 millones de habitantes y 11 300 km². Densidad (hab/km², sin decimales).', 133, ['Población / superficie.'], ['1 500 000 / 11 300 ≈ 133 hab/km².'], tol=1, u='hab/km²'),
        rel('Etapa migratoria.', [('emigración a América', 'hasta 1930'), ('emigración a Europa', '1960-1975'), ('éxodo rural', '1950-1975'), ('llegada masiva de inmigrantes', 'desde finales del siglo XX')], ['El éxodo rural coincide con el desarrollismo.'], ['América, Europa, éxodo rural e inmigración.']),
        opc('La «España vaciada» se concentra en…', ['el interior (Soria, Teruel, Cuenca)', 'el litoral mediterráneo', 'Madrid'], 0, ['Densidades muy bajas.'], ['El interior peninsular.']),
    ],
    9: [
        num('Población mínima para considerar ciudad en España (criterio estadístico).', 10000, ['Más de…'], ['10 000 habitantes.']),
        rel('Tipo de plano.', [('casco medieval', 'irregular'), ('ensanche de Barcelona', 'ortogonal'), ('calles que salen de un centro', 'radiocéntrico'), ('ciudad a lo largo de una carretera', 'lineal')], ['Ortogonal: cuadrícula.'], ['Irregular, ortogonal, radiocéntrico y lineal.']),
        opc('En la cima de la jerarquía urbana española están…', ['Madrid y Barcelona', 'Murcia y Cartagena', 'Sevilla y Bilbao'], 0, ['Metrópolis nacionales.'], ['Madrid y Barcelona.']),
    ],
    10: [
        rel('Une cada concepto del paisaje agrario.', [('openfield', 'parcelas abiertas sin cercas'), ('bocage', 'parcelas cercadas con setos'), ('latifundio', 'gran propiedad'), ('minifundio', 'propiedad muy pequeña')], ['Bocage: Galicia.'], ['Openfield, bocage, latifundio y minifundio.']),
        num('Año en que España empieza a aplicar la PAC.', 1986, ['Entrada en la CEE.'], ['1986.']),
        opc('El paisaje agrario del litoral murciano se caracteriza por…', ['el regadío intensivo, con invernaderos y riego por goteo', 'prados para el ganado', 'cereal de secano'], 0, ['Huerta de Europa.'], ['Regadío intensivo.']),
    ],
    11: [
        orden('Ordena las etapas de la industria española.', ['Industrialización tardía (siglo XIX)', 'Autarquía', 'Desarrollismo (1959-1975)', 'Reconversión industrial'], ['Reconversión: años 80.'], ['Siglo XIX → autarquía → desarrollismo → reconversión.']),
        opc('El complejo químico y energético de Escombreras está en…', ['Cartagena', 'Yecla', 'Lorca'], 0, ['Valle de Escombreras.'], ['Cartagena.']),
        opc('La transición energética española se basa sobre todo en…', ['eólica y solar', 'carbón', 'petróleo nacional'], 0, ['Renovables.'], ['Eólica y solar.']),
    ],
    12: [
        num('Turistas internacionales en España en 2024 (millones, aprox.).', 94, ['Récord.'], ['≈ 94 millones.'], tol=2, u='millones'),
        opc('La red de transporte española es sobre todo…', ['radial, con centro en Madrid', 'en cuadrícula', 'circular'], 0, ['Herencia histórica.'], ['Radial.']),
        num('Porcentaje aproximado del empleo en el sector servicios (%).', 75, ['Unas tres cuartas partes.'], ['≈ 75 %.'], tol=5, u='%'),
    ],
}
