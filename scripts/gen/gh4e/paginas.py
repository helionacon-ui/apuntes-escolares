"""Páginas fijas de la guía de Geografía e Historia (4.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Antiguo Régimen', '01', ['Estamentos: nobleza, clero / tercer estado · absolutismo', 'Ilustración: Locke, Montesquieu, Voltaire, Rousseau']),
    ('Revoluciones', '02', ['EE. UU.: 1776 independencia · Francia: 1789 Bastilla', '1793 Terror · 1799 Napoleón · 1815 Viena']),
    ('España 1808-1874', '03', ['1808 guerra de la Independencia · 1812 Constitución de Cádiz', 'Isabel II · 1868 Gloriosa · 1873 I República · Cantón de Cartagena']),
    ('Industria', '04', ['1.ª: carbón, vapor, textil, ferrocarril', '2.ª: electricidad, petróleo · obreros: sindicatos, Marx, Bakunin']),
    ('Imperialismo', '05', ['Causas: económicas, demográficas, políticas, ideológicas, técnicas', 'Conferencia de Berlín 1884-1885 · colonia y protectorado']),
    ('Restauración', '06', ['1876 Constitución · turno pacífico · caciquismo', '1898 · 1909 · 1917 · 1921 · 1923 Primo de Rivera']),
    ('1914-1918', '07', ['Sarajevo 1914 · trincheras · 1917 EE. UU. entra', 'Versalles 1919 · Rusia: febrero y octubre 1917 · URSS 1922']),
    ('Entreguerras', '08', ['Crac octubre 1929 · New Deal 1933', 'Mussolini 1922 · Hitler 1933 · Stalin']),
    ('1931-1939', '09', ['14-4-1931 República · Constitución 1931 · voto femenino 1933', 'Golpe 18-7-1936 · guerra hasta 1-4-1939']),
    ('1939-1945', '10', ['Polonia 1939 · Pearl Harbor 1941 · Stalingrado 1943', 'Normandía 1944 · Hiroshima 1945 · Holocausto · ONU']),
    ('Guerra Fría y Franco', '11', ['OTAN 1949 · Varsovia 1955 · Cuba 1962 · Muro 1961-1989', 'Autarquía · Plan de Estabilización 1959 · desarrollismo']),
    ('Democracia', '12', ['1975 · elecciones 1977 · Constitución 1978 · 23-F 1981', 'Estatuto de Murcia 1982 · CEE 1986 · euro 2002 · ODS']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender la Geografía e Historia de 4.º de ESO desde cero: del Antiguo Régimen a los retos del mundo actual.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
