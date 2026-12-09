"""Páginas fijas de la guía de Historia de España (2.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo, pau

CHULETA = [
    ('Raíces', '01', ['227 a. C. Carthago Nova · 218 a. C. llega Roma · 19 a. C. fin de la conquista',
                      '589 Recaredo católico · 654 Liber Iudiciorum · 711 Guadalete']),
    ('Al-Ándalus y reinos cristianos', '02', ['756 emirato independiente · 929 califato · 1031 taifas · 1492 Granada',
                                              '1085 Toledo · 1212 Navas · 1243 Alcaraz · 1266 Jaime I en Murcia']),
    ('Monarquía hispánica', '03', ['1469 boda · 1479 unión dinástica · 1492 Granada, judíos, Santa Fe, Colón',
                                   '1521 Villalar · 1571 Lepanto · 1580 Portugal · 1609 moriscos · 1640 Cataluña y Portugal']),
    ('Siglo XVIII', '04', ['1713 Utrecht · 1707-1716 Nueva Planta (no Navarra ni País Vasco)',
                           'Carlos III: 1766 Esquilache · 1767 jesuitas · 1778 libre comercio · Floridablanca']),
    ('1808-1833', '05', ['1808 Aranjuez, Bayona, 2 de mayo · 1810 Cortes · 1812 Constitución',
                         '1814 absolutismo · 1820-1823 Trienio · 1823-1833 Década Ominosa · 1830 Pragmática']),
    ('Estado liberal', '06', ['1836 Mendizábal · 1837 y 1845 constituciones · 1855 Madoz',
                              '1868 Gloriosa · 1869 Constitución · 1871 Amadeo · 1873 República y Cantón']),
    ('Restauración', '07', ['1876 Constitución · turno, encasillado, caciques · 1890 sufragio masculino',
                            '1898 París · 1909 Semana Trágica · 1917 crisis · 1921 Annual · 1923 Primo de Rivera']),
    ('Economía y sociedad', '08', ['Textil catalán, siderurgia vasca, carbón asturiano, plomo y plata de La Unión',
                                   '1848 Barcelona-Mataró · 1855 Ley de Ferrocarriles · 1868 Ley de Minas · PSOE 1879, UGT 1888, CNT 1910']),
    ('II República', '09', ['14-IV-1931 · Constitución 9-XII-1931 · 1931-1933 Azaña: reformas',
                            '1933 vota la mujer · octubre 1934 · febrero 1936 Frente Popular']),
    ('Guerra Civil', '10', ['17-18 julio 1936 · Madrid · Norte (Guernica) · Teruel · Ebro · Cataluña · 1-IV-1939',
                            'Alemania e Italia / URSS y Brigadas · No Intervención · Cartagena, base republicana']),
    ('Franquismo', '11', ['Ejército, Iglesia, Movimiento · Leyes Fundamentales · 1953 Concordato y EE. UU. · 1955 ONU',
                          'Autarquía → 1959 Plan de Estabilización → desarrollismo · 1973 Carrero · 20-N-1975']),
    ('Transición', '12', ['1976 Suárez y Reforma Política · 15-VI-1977 elecciones · Moncloa',
                          '6-XII-1978 Constitución · 23-F-1981 · 1982 PSOE y Estatuto de Murcia · 1986 CEE']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=pau, chuleta=CHULETA,
                       para='Para preparar la Historia de España de 2.º de Bachillerato desde cero hasta el nivel de la PAU de la Región de Murcia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos + examen tipo PAU', '✔ Test en cada tema']))
