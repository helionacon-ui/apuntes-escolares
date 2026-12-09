from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(1931.3, '14 abril', C6, 0), (1931.9, 'Constitución', AC, 1), (1932.6, 'Sanjurjada · Estatuto · ley agraria', C4, 2), (1933.9, 'elecciones: gana la derecha', C3, 3),
              (1934.8, 'revolución de octubre', C5, 0), (1936.1, 'Frente Popular', C6, 1), (1936.55, '18 de julio', C4, 2)], 1931, 1936.8,
             label='Línea de tiempo de la Segunda República')
    rows = [('Agraria', 'Ley de 1932, Instituto de Reforma Agraria: asentar campesinos', C6), ('Militar', 'Azaña: reducir oficiales, lealtad a la República', C4),
            ('Religiosa', 'Estado laico, divorcio, fin de la enseñanza de órdenes religiosas', C3), ('Educativa', 'miles de escuelas, Misiones Pedagógicas', AC),
            ('Territorial', 'Estatuto de Autonomía de Cataluña (1932)', C5), ('Laboral', 'jurados mixtos, jornada de 8 h en el campo', MU),
            ('Mujeres', 'voto femenino (1931), divorcio, igualdad jurídica', C5)]
    f2 = tabla(rows, x2=110, size=11, label='Reformas del bienio reformista 1931-1933')
    return [('Cinco años intensos', f1, 'Bienio reformista, bienio radical-cedista y Frente Popular: tres etapas en cinco años.'),
            ('Las reformas', f2, 'El Gobierno de Azaña quiso modernizar el país de golpe; cada reforma tuvo defensores y enemigos.')]


T = dict(
    n=9, id='republica', titulo='La Segunda República (1931-1936)', bloque='Siglo XX', saberes=['A8', 'B1', 'A1'],
    objetivo='Explicar la proclamación de la República, la Constitución de 1931, las reformas del bienio reformista, el bienio radical-cedista, la revolución de 1934 y el Frente Popular.',
    flash=[
        '12 de abril de 1931: elecciones municipales; 14 de abril: República. Alfonso XIII se exilia.',
        'Constitución de 1931: «República democrática de trabajadores», Estado laico, voto femenino, autonomías, Cortes unicamerales.',
        'Bienio reformista (1931-1933, Azaña): reformas agraria, militar, religiosa, educativa y Estatuto catalán.',
        'Bienio radical-cedista (1933-1935, Lerroux y CEDA): freno a las reformas; revolución de octubre de 1934 en Asturias y Cataluña.',
        'Frente Popular (febrero 1936): violencia política; golpe militar del 17-18 de julio.',
    ],
    cero=[
        'En abril de 1931 los españoles votaron en unas elecciones municipales, y los republicanos ganaron en las grandes ciudades. En dos días el rey se fue y llegó la República.',
        'Fue la primera vez que las mujeres pudieron votar en España, y la primera vez que el Estado se separó de la Iglesia.',
        'Las reformas fueron muy ambiciosas, pero chocaron con una gran crisis económica, la oposición de los grupos privilegiados y la impaciencia de los obreros y campesinos.',
    ],
    fondo=[
        ('La Constitución de 1931', r'''<p>Aprobada el 9 de diciembre de 1931, definía España como «una República democrática de trabajadores de toda clase». Establecía la soberanía popular, <b>Cortes unicamerales</b>, el <b>sufragio universal</b> de hombres y mujeres desde los 23 años, un Estado <b>laico</b> (sin religión oficial, con matrimonio civil y divorcio), amplios derechos sociales y la posibilidad de <b>autonomías</b> regionales. El debate sobre el voto femenino enfrentó a Clara Campoamor, que lo defendió, con Victoria Kent.</p>'''),
        ('Las tres etapas', r'''<p><b>Bienio reformista</b> (1931-1933): Gobierno de republicanos de izquierda y socialistas presidido por <b>Azaña</b>. Reformas agraria, militar, religiosa, educativa y laboral, y Estatuto de Cataluña (1932). Tuvo oposición por la derecha (golpe de Sanjurjo, 1932) y por la izquierda anarquista (Casas Viejas, 1933). <b>Bienio radical-cedista</b> (1933-1935): tras ganar la derecha las elecciones de noviembre de 1933 (las primeras con voto femenino), gobernó el Partido Radical de <b>Lerroux</b> con apoyo de la <b>CEDA</b> de Gil Robles; se frenaron las reformas. La entrada de la CEDA en el Gobierno provocó la <b>revolución de octubre de 1934</b>, muy fuerte en Asturias, duramente reprimida. Los escándalos (estraperlo) hundieron a los radicales. <b>Frente Popular</b>: coalición de izquierdas que ganó las elecciones de febrero de 1936; aumentó la violencia política y, tras el asesinato de Calvo Sotelo, el golpe militar de julio de 1936 desencadenó la guerra.</p>
<div class="box trap"><b>Cuidado</b> Las mujeres pudieron ser elegidas desde 1931 (Campoamor, Kent), pero votaron por primera vez en las elecciones generales de 1933.</div>'''),
        ('Por qué fracasó', r'''<p>Los historiadores señalan varias causas que se combinan: la crisis económica mundial de 1929, la oposición de los grupos que perdían privilegios (grandes propietarios, parte del ejército y de la Iglesia), la impaciencia y radicalización de parte de las organizaciones obreras, la polarización política y, finalmente, el golpe de Estado de 1936. Evita explicaciones de una sola causa.</p>'''),
    ],
    reel='h-t9-republica', sim=('republica', 'La República por dentro', 'Elige una reforma o un hecho de la Segunda República: el simulador explica qué buscaba, quién la apoyó, quién se opuso y qué pasó después.'),
    ejemplos=[
        dict(t='Fuente', enun=r'''<blockquote class="texto"><p>«Art. 1. España es una República democrática de trabajadores de toda clase, que se organiza en régimen de Libertad y de Justicia. Los poderes de todos sus órganos emanan del pueblo.»</p><p class="muted">Constitución de la República española, 1931.</p></blockquote><p>Comenta brevemente el artículo.</p>''',
             sol=r'''<p>Fuente primaria jurídica. Define la forma de Estado (<b>República</b>) y su carácter <b>democrático</b>, y establece la <b>soberanía popular</b>: todos los poderes emanan del pueblo. La expresión «de trabajadores de toda clase» fue una fórmula de compromiso entre republicanos y socialistas, que daba un contenido social al régimen. Supone una ruptura con la soberanía compartida rey-Cortes de la Constitución de 1876.</p>'''),
        dict(t='Pregunta corta', enun=r'''<p>Explica la reforma agraria de la Segunda República.</p>''',
             sol=r'''<p>La Ley de Bases de la Reforma Agraria (1932) quería acabar con el latifundismo y el paro rural del sur expropiando, con indemnización, grandes fincas mal explotadas para asentar a campesinos, a través del <b>Instituto de Reforma Agraria</b>. Fue lenta por la falta de presupuesto y la complejidad legal: decepcionó a los jornaleros y provocó la hostilidad de los propietarios. El bienio radical-cedista la frenó y el Frente Popular la aceleró en 1936.</p>'''),
        dict(t='Pregunta corta', enun=r'''<p>¿Qué fue la revolución de octubre de 1934?</p>''',
             sol=r'''<p>Huelga general revolucionaria convocada por socialistas y otros grupos obreros contra la entrada de la CEDA en el Gobierno, a la que consideraban una amenaza fascista. En Asturias los mineros tomaron el control de la región durante dos semanas; en Cataluña, Companys proclamó el «Estado catalán dentro de la República federal». Fue reprimida por el ejército (con Franco coordinando las operaciones): hubo más de mil muertos y miles de detenidos, y se suspendió el Estatuto catalán.</p>'''),
    ],
    test=[
        dict(q='La Constitución de 1931 estableció…', o=[
            ('Voto femenino y Estado laico', True, 'Dos grandes novedades.'),
            ('Soberanía compartida', False, 'Eso es 1876.'),
            ('Monarquía parlamentaria', False, 'Eso es 1978.'),
            ('Senado designado por el rey', False, 'Las Cortes eran unicamerales.')]),
        dict(q='¿Quién presidió el Gobierno del bienio reformista?', o=[
            ('Manuel Azaña', True, 'Republicanos de izquierda y socialistas.'),
            ('Lerroux', False, 'Bienio radical-cedista.'),
            ('Gil Robles', False, 'Líder de la CEDA.'),
            ('Calvo Sotelo', False, 'Líder monárquico de derechas.')]),
        dict(q='Las mujeres votaron por primera vez en unas elecciones generales en…', o=[
            ('Noviembre de 1933', True, 'Ganó la derecha.'),
            ('1931', False, 'Ese año se aprobó el derecho.'),
            ('1936', False, 'Fue la segunda vez.'),
            ('1977', False, 'Primeras elecciones de la democracia actual.')]),
        dict(q='El Instituto de Reforma Agraria buscaba…', o=[
            ('Asentar campesinos en tierras expropiadas de latifundios', True, 'Contra el paro rural.'),
            ('Industrializar Cataluña', False, 'No.'),
            ('Vender tierras de la Iglesia', False, 'Eso eran las desamortizaciones.'),
            ('Crear el ferrocarril', False, 'No.')]),
    ],
    trucos=['Tres etapas: 31-33 reformas, 33-35 freno, 36 Frente Popular.', 'Para cada reforma: objetivo, medidas, oposición.', 'Causas del fracaso: siempre varias, nunca una.'],
    errores=['Decir que las mujeres votaron en 1931.', 'Confundir la CEDA (derecha católica) con el Partido Radical.', 'Atribuir el fracaso de la República a una sola causa.'],
    videos=[('qkYulkOpzTY', 'La Segunda República española (1931-1936)', 'La cuna de Halicarnaso'), ('nMhp8UFr_Ig', 'La Segunda República: resumen fundamental', 'La cuna de Halicarnaso')],
    mas=r'''<p>El <a href="https://www.congreso.es/" rel="noopener" target="_blank">Congreso de los Diputados</a> conserva los diarios de sesiones de las Cortes de 1931: puedes leer los discursos de Clara Campoamor sobre el voto femenino.</p>''',
)
