"""Páginas fijas de la guía de Historia del Arte (2.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo, pau

CHULETA = [
    ('Lenguaje', '01', ['Planta, alzado, sección · sustentantes (muro, columna, pilar) / sustentados (dintel, arco, bóveda, cúpula)',
                        'Talla, modelado, fundición · fresco, temple, óleo · comentario: catalogar, analizar, significado, contexto, valorar']),
    ('Grecia', '02', ['Dórico (sin basa, equino), jónico (volutas), corintio (acanto) · Partenón 447-432 a. C.',
                      'Kurós → Mirón, Policleto (7 cabezas), Fidias → Praxíteles, Lisipo (8) → Laocoonte']),
    ('Roma', '03', ['Arco, bóvedas de cañón y arista, cúpula, hormigón · Panteón (Adriano) · Coliseo',
                    'Teatro de Cartagena (Augusto) · Augusto de Prima Porta · Ara Pacis, Columna de Trajano']),
    ('Bizancio e Islam', '04', ['Santa Sofía 532-537: cúpula sobre pechinas · San Vital de Rávena: mosaicos',
                                'Córdoba 785 · mihrab de al-Hakam II · Giralda (almohade) · Alhambra (nazarí) · Monteagudo']),
    ('Románico', '05', ['Medio punto, cañón, muros gruesos · cruz latina, tribuna, girola · Santiago, Frómista',
                        'Pantocrátor y tetramorfos · ley del marco · Taüll 1123 · Pórtico de la Gloria 1188']),
    ('Gótico', '06', ['Apuntado, crucería, arbotante, contrafuerte, vidriera · Saint-Denis h. 1140 · Burgos, León, Toledo',
                      'Giotto (Scrovegni) · Van Eyck (Arnolfini 1434) · El Bosco · Capilla de los Vélez']),
    ('Renacimiento', '07', ['Brunelleschi (cúpula 1420-36) · Masaccio (Trinidad) · Donatello · Botticelli',
                            'Leonardo (sfumato) · Miguel Ángel (David, Sixtina) · Rafael · Tiziano · Manierismo']),
    ('España s. XVI', '08', ['Plateresco (Salamanca) · purismo (Carlos V, Machuca) · herreriano (El Escorial 1563-84)',
                             'Berruguete, Juni · Sofonisba Anguissola · El Greco: Orgaz 1586-88 · torre de la catedral de Murcia']),
    ('Barroco', '09', ['Bernini (San Pedro, Éxtasis) · Borromini · Caravaggio (tenebrismo) · Rubens · Rembrandt',
                       'Ribera, Zurbarán, Murillo · Velázquez: Meninas 1656 · Salzillo · fachada de Bort']),
    ('Siglo XIX', '10', ['David (Horacios 1784) · Canova · Prado (Villanueva) · Goya: tapices, Carlos IV, 3 de mayo 1814, Pinturas negras',
                         'Géricault, Delacroix (1830), Friedrich · Courbet, Millet']),
    ('Impresionismo', '11', ['1874 · Monet, Renoir, Degas, Morisot · Cézanne, Van Gogh, Gauguin, Seurat · Rodin',
                             'Palacio de Cristal 1851 · Torre Eiffel 1889 · Chicago · Gaudí · Beltrí (Palacio Aguirre)']),
    ('Vanguardias', '12', ['Fauvismo 1905 · cubismo 1907 · futurismo 1909 · abstracción · dadá 1916 · surrealismo 1924',
                           'Guernica 1937 · Bauhaus 1919 · Le Corbusier · Mies · Wright · Pollock · Warhol · Moneo']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=pau, chuleta=CHULETA,
                       para='Para preparar la Historia del Arte de 2.º de Bachillerato desde cero hasta el nivel de la PAU de la Región de Murcia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos + 2 exámenes tipo PAU', '✔ Test en cada tema']))
