"""Páginas fijas de la guía de Griego I (1.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Alfabeto', '01', ['24 letras · η e larga, ω o larga · θ th, φ ph, χ ch, ψ ps', 'Espíritu áspero = h · ; = ? · · = punto y coma']),
    ('Transcripción', '02', ['θ > t · φ > f · χ > c/qu · υ > i · αι, οι > e · ει > i · ου > u', 'Espíritu áspero > h · ῥ > r · -ος > -o']),
    ('Artículo y 1.ª-2.ª', '03', ['ὁ, ἡ, τό · τόν, τήν, τό · τοῦ, τῆς, τοῦ · τῷ, τῇ, τῷ', 'χώρα, -ας · γνώμη, -ης · λόγος, -ου · δῶρον, -ου']),
    ('Adjetivos', '04', ['ἀγαθός, -ή, -όν · ἄδικος, -ον', 'Dentro del bloque: atributivo · fuera: predicativo («es»)']),
    ('Presente y εἰμί', '05', ['-ω, -εις, -ει, -ομεν, -ετε, -ουσι(ν) · inf. -ειν', 'εἰμί, εἶ, ἐστί, ἐσμέν, ἐστέ, εἰσί · inf. εἶναι']),
    ('Aumento y sigma', '06', ['Imperfecto ἔλυον · futuro λύσω · aoristo ἔλυσα', 'κ/γ/χ + σ = ξ · π/β/φ + σ = ψ · dental + σ = σ']),
    ('Tercera', '07', ['-, -α/-ν, -ος, -ι | -ες, -ας, -ων, -σι(ν)', 'πόλις, -εως · βασιλεύς, -έως · γένος, -ους']),
    ('Pronombres', '08', ['ἐγώ, σύ, ἡμεῖς, ὑμεῖς · αὐτός: mismo / el mismo / él', 'οὗτος este · ἐκεῖνος aquel · ὅς, ἥ, ὅ relativo']),
    ('Sintaxis', '09', ['εἰς + Ac · ἐν + D · ἐκ, ἀπό + G · ὑπό + G agente', 'καί · ἀλλά · δέ · γάρ · μέν… δέ']),
    ('Léxico', '10', ['bio, geo, grafo, logo, fono, crono, psico, demo, cracia', 'a(n)-, anti-, hiper-, hipo-, syn-, dys- · -itis, -osis, -logía']),
    ('Historia', '11', ['776 Juegos · 508/507 Clístenes · 490 Maratón · 480 Salamina', '431-404 Peloponeso · 323 Alejandro · 146 Roma']),
    ('Legado', '12', ['Zeus-Júpiter · Atenea-Minerva · Afrodita-Venus · Hermes-Mercurio', 'Emporion h. 575 a. C. · cerámica griega en El Cigarralejo y Coimbra']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender el Griego I de 1.º de Bachillerato desde cero: alfabeto, declinaciones, verbo, pronombres, sintaxis, traducción, helenismos, historia de Grecia, mitos y legado.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
