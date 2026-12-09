"""Páginas fijas de la guía de Historia del Mundo Contemporáneo (1.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Antiguo Régimen', '01', ['Estamentos: nobleza, clero / tercer estado · absolutismo', 'Ilustración: Locke, Montesquieu, Voltaire, Rousseau, Smith']),
    ('Revoluciones', '02', ['EE. UU.: 1776 independencia, 1787 constitución', 'Francia: 1789 Bastilla · 1791 · 1793 Terror · 1799 Napoleón · 1815 Waterloo']),
    ('1815-1871', '03', ['Viena 1815 · oleadas 1820, 1830, 1848', 'Italia 1861 (Cavour, Garibaldi) · Alemania 1871 (Bismarck)']),
    ('Industria', '04', ['1.ª: carbón, vapor, textil, ferrocarril (1830)', '2.ª (desde 1870): electricidad, petróleo, química, Ford']),
    ('Obreros', '05', ['Ludismo · cartismo · I Internacional 1864 · II 1889', 'Marx (partido) frente a Bakunin (sin Estado) · sufragistas']),
    ('Imperialismo', '06', ['Causas: económicas, demográficas, políticas, ideológicas', 'Berlín 1884-1885 · colonia, protectorado, dominio']),
    ('1914-1918', '07', ['Sarajevo 28-6-1914 · trincheras · 1917 EE. UU.', 'Versalles 1919 · Rusia: febrero y octubre 1917 · URSS 1922']),
    ('Entreguerras', '08', ['Crac octubre 1929 · New Deal 1933 (Keynes)', 'Mussolini 1922 · Hitler canciller enero 1933']),
    ('1939-1945', '09', ['Polonia 1-9-1939 · Pearl Harbor 1941 · Stalingrado 1943', 'Normandía 6-6-1944 · Hiroshima 1945 · Holocausto · ONU 1945']),
    ('Guerra Fría', '10', ['Marshall 1947 · OTAN 1949 · Varsovia 1955', 'Muro 1961 · Cuba 1962 · India 1947 · Bandung 1955']),
    ('Mundo global', '11', ['Gorbachov 1985 · Muro cae 1989 · URSS fin 1991', 'CECA 1951 · Roma 1957 · España 1986 · Maastricht 1992 · euro 2002']),
    ('Retos', '12', ['Agenda 2030: 17 ODS · Acuerdo de París 2015', 'Fuentes primarias y secundarias · memoria democrática']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender la Historia del Mundo Contemporáneo de 1.º de Bachillerato desde cero: del Antiguo Régimen a los retos del mundo actual.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
