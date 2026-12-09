"""Páginas fijas de la guía de Literatura Universal (1.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Épica', '01', ['Gilgamesh · Homero: Ilíada y Odisea · Virgilio: Eneida', 'Epítetos, fórmulas, in medias res · viaje del héroe']),
    ('Teatro griego', '02', ['Esquilo (Orestíada) · Sófocles (Edipo rey, Antígona) · Eurípides (Medea)', 'Hybris, hamartía, peripecia, anagnórisis, catarsis · Aristófanes']),
    ('Edad Media', '03', ['Roldán, Nibelungos, Beowulf · amor cortés · Arturo', 'Dante: Divina Comedia · Boccaccio: Decamerón · Chaucer: Canterbury']),
    ('Renacimiento', '04', ['Humanismo · Petrarca: Cancionero (Laura)', 'Soneto ABBA ABBA CDE CDE · Montaigne: Ensayos']),
    ('Shakespeare', '05', ['Hamlet (duda), Otelo (celos), Macbeth (ambición), Lear', 'Mezcla géneros · sin tres unidades · El Globo']),
    ('XVII-XVIII', '06', ['Clasicismo: Molière, Racine · tres unidades', 'Ilustración: Voltaire (Cándido), Swift (Gulliver), Defoe (Robinson)']),
    ('Romanticismo', '07', ['Goethe (Werther, Fausto) · Mary Shelley (Frankenstein)', 'Byron · Victor Hugo · Poe · Pushkin']),
    ('Realismo', '08', ['Balzac · Flaubert (Madame Bovary) · Dickens', 'Tolstói · Dostoievski · Zola (naturalismo) · estilo indirecto libre']),
    ('Poesía moderna', '09', ['Baudelaire (Las flores del mal) · Verlaine · Rimbaud · Mallarmé', 'Whitman (verso libre) · Dickinson · sinestesia y símbolo']),
    ('Novela del XX', '10', ['Proust (memoria) · Kafka (absurdo) · Joyce (Ulises) · Woolf', 'Monólogo interior · flujo de conciencia · perspectivismo']),
    ('Teatro y distopías', '11', ['Ibsen · Chéjov · Pirandello · Brecht · Beckett', 'Camus · Huxley · Orwell · Bradbury']),
    ('Literatura del mundo', '12', ['Borges · Rulfo · García Márquez (realismo mágico) · Achebe', 'Maus · adaptaciones · diario e itinerario lector']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para descubrir la Literatura Universal de 1.º de Bachillerato: de la épica antigua y el teatro griego a Shakespeare, el Romanticismo, el Realismo, la novela del siglo XX y la literatura de todo el mundo.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
