"""Páginas fijas de la guía de Filosofía (1.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Filosofía', '01', ['Mito → logos (s. VI a. C., Mileto) · arjé', 'Ramas: lógica, epistemología, metafísica, antropología, ética, política, estética']),
    ('Lógica', '02', ['Válido: premisas V ⇒ conclusión V · modus ponens, modus tollens', 'Falacias: ad hominem, hombre de paja, falso dilema, afirmar el consecuente']),
    ('Conocimiento', '03', ['Creencia verdadera justificada · racionalismo / empirismo / Kant', 'Verdad: correspondencia, coherencia, pragmatista, consenso']),
    ('Ciencia', '04', ['Inducción (Hume) · falsación (Popper) · paradigmas (Kuhn)', 'Ciencia frente a pseudociencia']),
    ('Metafísica', '05', ['Platón: Ideas y caverna · Aristóteles: sustancia, materia y forma', 'Dios, libertad, determinismo']),
    ('Ser humano', '06', ['Darwin · naturaleza y cultura · dualismo / materialismo', 'Sartre: la existencia precede a la esencia']),
    ('IA', '07', ['Turing (1950) · habitación china (Searle, 1980)', 'Sintaxis ≠ semántica · sesgos, privacidad, responsabilidad']),
    ('Ética', '08', ['Aristóteles: virtud, término medio · Mill: mayor felicidad', 'Kant: imperativo categórico, persona como fin']),
    ('Ética aplicada', '09', ['Autonomía · beneficencia · no maleficencia · justicia', 'Jonas, Singer, Gilligan, Beauvoir · Mar Menor (2022)']),
    ('Política', '10', ['Hobbes: Leviatán · Locke: derechos naturales · Rousseau: voluntad general', 'Weber: legitimidad · Montesquieu: separación de poderes']),
    ('Justicia', '11', ['Rawls: velo de ignorancia, principio de diferencia · Nozick: Estado mínimo', 'DUDH 1948 · democracia deliberativa · Arendt']),
    ('Estética', '12', ['Mímesis · expresión · teoría institucional (Duchamp)', 'Kant: bello y sublime · Benjamin: aura · Adorno: industria cultural']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender la Filosofía de 1.º de Bachillerato desde cero: lógica, conocimiento, ciencia, metafísica, ser humano, ética, política y estética.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
