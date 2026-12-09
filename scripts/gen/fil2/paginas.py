"""Páginas fijas de la guía de Historia de la Filosofía (2.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo, pau

CHULETA = [
    ('Presocráticos, sofistas, Sócrates', '01', ['Arjé · Heráclito: todo fluye, logos · Parménides: el ser es, el cambio es apariencia · Demócrito: átomos',
                                                 'Protágoras: relativismo, nomos/physis · Sócrates: ironía, mayéutica, intelectualismo moral']),
    ('Platón', '02', ['Dos mundos: Ideas (Bien) / sensible · participación, imitación · línea: eikasía, pístis, diánoia, nóesis',
                      'Caverna · reminiscencia · alma tripartita (carro alado) · ciudad: filósofos, guardianes, productores']),
    ('Aristóteles', '03', ['Sustancia = materia + forma · potencia/acto · 4 causas · motor inmóvil · abstracción',
                           'Eudaimonía · virtud = hábito del término medio (prudencia) · zoon politikón · politeia']),
    ('Agustín de Hipona', '04', ['Cree para comprender · si me engaño, existo · iluminación · interioridad',
                                 'Mal = privación de bien · libre albedrío y gracia · dos ciudades, historia lineal']),
    ('Tomás de Aquino', '05', ['Fe y razón distintas y compatibles · preámbulos de la fe · esencia/existencia',
                               '5 vías a posteriori · ley eterna → natural (vida, prole, verdad, sociedad) → positiva']),
    ('Descartes', '06', ['Método: evidencia, análisis, síntesis, enumeración · duda: sentidos, sueño, genio maligno',
                         'Cogito · claridad y distinción · ideas innatas · Dios garante · res cogitans/extensa/infinita']),
    ('Hume', '07', ['Impresiones e ideas · principio de copia · relaciones de ideas / cuestiones de hecho',
                    'Causalidad = costumbre · yo = haz de percepciones · emotivismo · del «es» no se sigue «debe»']),
    ('Ilustración, Rousseau y Kant', '08', ['Sapere aude · Rousseau: contrato social, voluntad general',
                                            'Juicios sintéticos a priori · giro copernicano · fenómeno/noúmeno · imperativo categórico · autonomía']),
    ('Marx', '09', ['Hegel invertido · Feuerbach · alienación (religiosa, económica) · plusvalía',
                    'Infraestructura/superestructura · ideología · lucha de clases · revolución · sociedad sin clases']),
    ('Nietzsche', '10', ['Apolíneo/dionisíaco · crítica a metafísica, moral y conocimiento · verdad = metáforas',
                         'Señores/esclavos · Dios ha muerto · nihilismo · voluntad de poder · eterno retorno · superhombre']),
    ('Ortega y Arendt', '11', ['Ortega: yo y mi circunstancia · vida = realidad radical · perspectivismo · razón vital e histórica',
                               'Arendt: labor, trabajo, acción · pluralidad · totalitarismo · banalidad del mal']),
    ('Feminismo', '12', ['De Gouges 1791 · Wollstonecraft 1792: igual razón, igual educación · Mill 1869 · Campoamor 1931',
                         'Beauvoir 1949: no se nace mujer, se llega a serlo · la Otra · inmanencia/trascendencia']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=pau, chuleta=CHULETA,
                       para='Para preparar la Historia de la Filosofía de 2.º de Bachillerato desde cero hasta el nivel de la PAU de la Región de Murcia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos + 2 exámenes tipo PAU', '✔ Test en cada tema']))
