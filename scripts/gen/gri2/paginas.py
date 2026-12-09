"""Páginas fijas de la guía de Griego II (2.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo, pau

CHULETA = [
    ('Alfabeto', '01', ['θ > th > t · φ > ph > f · χ > ch > c/qu · ψ > ps · υ > y > i · αι > e · οι > e · ου > u · ῾ > h · γγ > ng',
                        'Iota suscrita = dativo sg · «;» = interrogación · «·» = dos puntos']),
    ('Nombre', '02', ['Artículo ὁ ἡ τό · τόν τήν τό · τοῦ τῆς τοῦ · τῷ τῇ τῷ · οἱ αἱ τά · τούς τάς τά · τῶν · τοῖς ταῖς',
                      '1.ª χώρα, γνώμη, πολίτης (-ου) · 2.ª λόγος, δῶρον · neutro pl. + verbo sg']),
    ('Tercera', '03', ['-ς, -α/-ν, -ος, -ι · -ες, -ας, -ων, -σι(ν) · tema del genitivo: φύλακ-ος, σώματ-ος',
                       'πόλις -εως · βασιλεύς -έως · γένος -ους · -τερος, -τατος · ἀμείνων, ἄριστος']),
    ('Pronombres', '04', ['αὐτόν «lo» · αὐτὸς ὁ «en persona» · ὁ αὐτός «el mismo» · οὗτος, ὅδε, ἐκεῖνος',
                          'ὅς ἥ ὅ relativo · τίς; ¿quién? · τις alguien · ἑαυτοῦ reflexivo · ἀλλήλων']),
    ('Verbo', '05', ['-ω -εις -ει -ομεν -ετε -ουσι · -ον -ες -ε -ομεν -ετε -ον · aumento ἐ-, α/ε > η, ο > ω',
                     'λύσω · ἔλυσα · ἔλιπον · λέλυκα · subj. ω/η · opt. -οι- · εἶπον, εἶδον, ἦλθον']),
    ('Voces', '06', ['-μαι -σαι -ται -μεθα -σθε -νται · -μην -σο -το · aor. pas. -θη- · ὑπό + G agente',
                     'τιμῶ, ποιῶ, δηλῶ · εἰμί εἶ ἐστί ἐσμέν ἐστέ εἰσί · δίδωμι, τίθημι, ἵστημι']),
    ('Participio', '07', ['λύων -οντος · λύσας -αντος · λυθείς -έντος · ὤν ὄντος · λύειν, λῦσαι, λυθῆναι',
                          'Atributivo · concertado · genitivo absoluto · predicativo · Ac + inf. · τὸ + inf. · ὥστε + inf.']),
    ('Casos', '08', ['Ac: CD, duración, relación · G: CN, partitivo, comparación, separación · D: CI, instrumento, fecha, posesión',
                     'ἐν+D · εἰς+Ac · ἐκ/ἀπό+G · διά G/Ac · μετά G/Ac · περί · πρός · παρά · ἐπί · ὑπό · κατά']),
    ('Compuesta', '09', ['καί, τε · δέ, ἀλλά · μέν… δέ · γάρ · οὖν · οὐ / μή',
                         'ὅτι, ὡς · ἵνα, ὅπως · ἐπεί, ὅτε · ὥστε · εἰ, ἐάν · ἄν + opt. (posible) / + ind. pasado (irreal)']),
    ('Léxico', '10', ['θεός, ζῷον, βίος, γράφω, λόγος, ἀρχή, κράτος, δῆμος, φωνή, ψυχή, χρόνος, ὕδωρ, φίλος',
                      'ἀ(ν)- sin · ἀντι- · ἐπι- · ὑπερ- · ὑπο- · -ίτις · -ισμός · -λογία · -γραφία']),
    ('Épica', '11', ['Ilíada: cólera de Aquiles · Odisea: regreso de Odiseo · hexámetro, epítetos, fórmulas',
                     'Hesíodo · Safo, Alceo, Anacreonte, Píndaro · Esopo: animales, prosa, moraleja']),
    ('Teatro', '12', ['Esquilo, Sófocles, Eurípides · catarsis · Aristófanes, Menandro',
                      'Heródoto, Tucídides, Jenofonte · Lisias, Demóstenes · Platón, Aristóteles · cerámica ática en Murcia']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=pau, chuleta=CHULETA,
                       para='Para preparar el Griego II de 2.º de Bachillerato desde cero hasta el nivel de la PAU de la Región de Murcia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos + 2 exámenes tipo PAU', '✔ Test en cada tema']))
