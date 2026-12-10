"""Genera curriculo.json (etapas → cursos → materias) para el portal.

Uso: python3 scripts/gen/genera_portal.py
Las listas de materias siguen la LOMLOE en la Región de Murcia (Decretos 209/2022, 235/2022 y 251/2022);
son orientativas y se revisan con el texto del BORM al preparar cada guía."""
import json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, AQUI)

# misma materia = mismo color e icono en todos los cursos
MATERIAS = {
    'matematicas': ('Matemáticas', '#5b3fd6', '➗'),
    'matematicas-ccss': ('Matemáticas Aplicadas a las CC. SS.', '#7a4fd6', '📊'),
    'lengua': ('Lengua Castellana y Literatura', '#c2410c', '📖'),
    'ingles': ('Lengua Extranjera: Inglés', '#0e7490', '🇬🇧'),
    'frances': ('Segunda Lengua Extranjera: Francés', '#1d4ed8', '🇫🇷'),
    'conocimiento-medio': ('Conocimiento del Medio Natural, Social y Cultural', '#15803d', '🌍'),
    'biologia': ('Biología y Geología', '#16a34a', '🧬'),
    'fisica-quimica': ('Física y Química', '#0369a1', '⚗️'),
    'fisica': ('Física', '#0284c7', '🧲'),
    'quimica': ('Química', '#0891b2', '🧪'),
    'geografia-historia': ('Geografía e Historia', '#a16207', '🗺️'),
    'historia-espana': ('Historia de España', '#b45309', '🏛️'),
    'historia-mundo': ('Historia del Mundo Contemporáneo', '#92400e', '🕰️'),
    'geografia': ('Geografía', '#a16207', '⛰️'),
    'historia-arte': ('Historia del Arte', '#9d174d', '🎨'),
    'filosofia': ('Filosofía', '#6b21a8', '💭'),
    'historia-filosofia': ('Historia de la Filosofía', '#7e22ce', '🦉'),
    'tecnologia': ('Tecnología y Digitalización', '#475569', '⚙️'),
    'tecnologia-ingenieria': ('Tecnología e Ingeniería', '#334155', '🛠️'),
    'dibujo-tecnico': ('Dibujo Técnico', '#57534e', '📐'),
    'economia': ('Economía', '#047857', '💶'),
    'empresa': ('Empresa y Diseño de Modelos de Negocio', '#065f46', '🏢'),
    'latin': ('Latín', '#9f1239', '🏺'),
    'griego': ('Griego', '#be123c', '🏛'),
    'musica': ('Música', '#db2777', '🎵'),
    'plastica': ('Educación Plástica, Visual y Audiovisual', '#e11d48', '🖌️'),
    'artistica': ('Educación Artística', '#e11d48', '🎨'),
    'ed-fisica': ('Educación Física', '#ea580c', '🏃'),
    'valores': ('Educación en Valores Cívicos y Éticos', '#0f766e', '🤝'),
    'literatura-universal': ('Literatura Universal', '#b91c1c', '✒️'),
}

P_COM = ['lengua', 'matematicas', 'conocimiento-medio', 'ingles', 'artistica', 'ed-fisica']
ESTRUCTURA = [
    ('primaria', 'Primaria', '#1f9d55', 'Decreto 209/2022 (BORM n.º 267, 18/11/2022)', 'https://www.borm.es/eli/es-mc/d/2022/11/17/209/dof/spa/pdf', [
        (1, 'p12', P_COM), (2, 'p12', P_COM), (3, 'p34', P_COM), (4, 'p34', P_COM),
        (5, 'p56', P_COM + ['valores']), (6, 'p56', P_COM)]),
    ('eso', 'ESO', '#d97706', 'Decreto 235/2022 (BORM n.º 283, 09/12/2022)', 'https://www.borm.es/services/anuncio/ano/2022/numero/6346/pdf', [
        (1, 'eso12', ['lengua', 'matematicas', 'ingles', 'biologia', 'geografia-historia', 'musica', 'plastica', 'tecnologia', 'ed-fisica', 'frances']),
        (2, 'eso12', ['lengua', 'matematicas', 'ingles', 'fisica-quimica', 'geografia-historia', 'musica', 'tecnologia', 'ed-fisica', 'frances']),
        (3, 'eso34', ['lengua', 'matematicas', 'ingles', 'biologia', 'fisica-quimica', 'geografia-historia', 'plastica', 'tecnologia', 'ed-fisica', 'valores', 'frances']),
        (4, 'eso34', ['lengua', 'matematicas', 'ingles', 'geografia-historia', 'biologia', 'fisica-quimica', 'economia', 'latin', 'tecnologia', 'musica', 'plastica', 'ed-fisica', 'frances'])]),
    ('bachillerato', 'Bachillerato', '#1f4fd1', 'Decreto 251/2022 (BORM n.º 296, 24/12/2022)', 'https://www.borm.es/eli/es-mc/d/2022/12/22/251/dof/spa/pdf', [
        (1, 'bach', ['matematicas', 'matematicas-ccss', 'lengua', 'ingles', 'filosofia', 'fisica-quimica', 'biologia', 'dibujo-tecnico', 'tecnologia-ingenieria', 'economia', 'historia-mundo', 'latin', 'griego', 'literatura-universal', 'ed-fisica']),
        (2, 'bach', ['matematicas', 'matematicas-ccss', 'lengua', 'ingles', 'historia-espana', 'historia-filosofia', 'fisica', 'quimica', 'biologia', 'dibujo-tecnico', 'tecnologia-ingenieria', 'empresa', 'geografia', 'historia-arte', 'latin', 'griego'])]),
]
NOMBRE_CURSO = {'primaria': '{n}º de Primaria', 'eso': '{n}º de ESO', 'bachillerato': '{n}º de Bachillerato'}
PAU = {'matematicas', 'matematicas-ccss', 'lengua', 'ingles', 'historia-espana', 'historia-filosofia', 'fisica', 'quimica', 'biologia', 'dibujo-tecnico',
       'tecnologia-ingenieria', 'empresa', 'geografia', 'historia-arte', 'latin', 'griego'}
INSTRUMENTAL = {'matematicas', 'lengua', 'ingles'}

# guías publicadas: (etapa, curso, materia) → módulo del generador
GUIAS = {('bachillerato', 2, 'matematicas'): 'mat2', ('bachillerato', 2, 'matematicas-ccss'): 'mccss2', ('bachillerato', 2, 'fisica'): 'fis2', ('bachillerato', 2, 'quimica'): 'qui2', ('bachillerato', 2, 'lengua'): 'lcl2', ('bachillerato', 2, 'ingles'): 'ing2', ('bachillerato', 2, 'historia-espana'): 'his2', ('bachillerato', 2, 'biologia'): 'bio2', ('bachillerato', 2, 'historia-filosofia'): 'fil2', ('bachillerato', 2, 'dibujo-tecnico'): 'dt2', ('bachillerato', 2, 'empresa'): 'emp2', ('bachillerato', 2, 'geografia'): 'geo2', ('bachillerato', 2, 'historia-arte'): 'arte2', ('bachillerato', 2, 'latin'): 'lat2', ('bachillerato', 2, 'griego'): 'gri2', ('bachillerato', 2, 'tecnologia-ingenieria'): 'tec2', ('bachillerato', 1, 'matematicas'): 'mat1', ('bachillerato', 1, 'matematicas-ccss'): 'mccss1', ('bachillerato', 1, 'fisica-quimica'): 'fq1', ('bachillerato', 1, 'lengua'): 'lcl1', ('bachillerato', 1, 'ingles'): 'ing1', ('bachillerato', 1, 'filosofia'): 'fil1', ('bachillerato', 1, 'historia-mundo'): 'hmc1', ('bachillerato', 1, 'biologia'): 'bgca1', ('bachillerato', 1, 'dibujo-tecnico'): 'dt1', ('bachillerato', 1, 'tecnologia-ingenieria'): 'tec1', ('bachillerato', 1, 'economia'): 'eco1', ('bachillerato', 1, 'latin'): 'lat1', ('bachillerato', 1, 'griego'): 'gri1', ('bachillerato', 1, 'literatura-universal'): 'lit1', ('bachillerato', 1, 'ed-fisica'): 'ef1', ('eso', 4, 'matematicas'): 'mat4e', ('eso', 4, 'lengua'): 'lcl4e', ('eso', 4, 'ingles'): 'ing4e', ('eso', 4, 'geografia-historia'): 'gh4e', ('eso', 4, 'biologia'): 'bg4e', ('eso', 4, 'fisica-quimica'): 'fq4e', ('eso', 4, 'economia'): 'eco4e', ('eso', 4, 'latin'): 'lat4e', ('eso', 4, 'tecnologia'): 'tec4e', ('eso', 4, 'musica'): 'mus4e', ('eso', 4, 'plastica'): 'epv4e', ('eso', 4, 'ed-fisica'): 'ef4e', ('eso', 4, 'frances'): 'fr4e', ('eso', 3, 'matematicas'): 'mat3e', ('eso', 3, 'lengua'): 'lcl3e', ('eso', 3, 'ingles'): 'ing3e', ('eso', 3, 'ed-fisica'): 'ef3e', ('eso', 3, 'frances'): 'fr3e', ('eso', 3, 'tecnologia'): 'tec3e', ('eso', 3, 'plastica'): 'epv3e', ('eso', 3, 'biologia'): 'bg3e', ('eso', 3, 'fisica-quimica'): 'fq3e', ('eso', 3, 'geografia-historia'): 'gh3e', ('eso', 3, 'valores'): 'val3e', ('eso', 2, 'matematicas'): 'mat2e', ('eso', 2, 'tecnologia'): 'tec2e', ('eso', 2, 'fisica-quimica'): 'fq2e', ('eso', 2, 'ed-fisica'): 'ef2e', ('eso', 2, 'geografia-historia'): 'gh2e', ('eso', 2, 'ingles'): 'ing2e', ('eso', 2, 'lengua'): 'lcl2e', ('eso', 2, 'frances'): 'fr2e', ('eso', 2, 'musica'): 'mus2e', ('eso', 1, 'lengua'): 'lcl1e', ('eso', 1, 'ingles'): 'ing1e', ('eso', 1, 'frances'): 'fr1e', ('eso', 1, 'musica'): 'mus1e', ('eso', 1, 'ed-fisica'): 'ef1e', ('eso', 1, 'tecnologia'): 'tec1e', ('eso', 1, 'matematicas'): 'mat1e', ('eso', 1, 'plastica'): 'epv1e', ('eso', 1, 'biologia'): 'bg1e', ('eso', 1, 'geografia-historia'): 'gh1e', ('primaria', 6, 'matematicas'): 'mat6p', ('primaria', 6, 'lengua'): 'lcl6p', ('primaria', 6, 'ingles'): 'ing6p', ('primaria', 6, 'conocimiento-medio'): 'cmn6p', ('primaria', 6, 'artistica'): 'art6p', ('primaria', 6, 'ed-fisica'): 'ef6p', ('primaria', 5, 'matematicas'): 'mat5p', ('primaria', 5, 'lengua'): 'lcl5p', ('primaria', 5, 'ingles'): 'ing5p', ('primaria', 5, 'conocimiento-medio'): 'cmn5p', ('primaria', 5, 'artistica'): 'art5p', ('primaria', 5, 'ed-fisica'): 'ef5p', ('primaria', 5, 'valores'): 'val5p', ('primaria', 4, 'matematicas'): 'mat4p', ('primaria', 4, 'lengua'): 'lcl4p', ('primaria', 4, 'ingles'): 'ing4p', ('primaria', 4, 'conocimiento-medio'): 'cmn4p', ('primaria', 4, 'artistica'): 'art4p', ('primaria', 4, 'ed-fisica'): 'ef4p', ('primaria', 3, 'matematicas'): 'mat3p', ('primaria', 3, 'lengua'): 'lcl3p', ('primaria', 3, 'ingles'): 'ing3p', ('primaria', 3, 'conocimiento-medio'): 'cmn3p', ('primaria', 3, 'artistica'): 'art3p', ('primaria', 3, 'ed-fisica'): 'ef3p', ('primaria', 2, 'matematicas'): 'mat2p', ('primaria', 2, 'lengua'): 'lcl2p', ('primaria', 2, 'ingles'): 'ing2p', ('primaria', 2, 'conocimiento-medio'): 'cmn2p', ('primaria', 2, 'artistica'): 'art2p', ('primaria', 2, 'ed-fisica'): 'ef2p', ('primaria', 1, 'matematicas'): 'mat1p', ('primaria', 1, 'lengua'): 'lcl1p', ('primaria', 1, 'ingles'): 'ing1p', ('primaria', 1, 'conocimiento-medio'): 'cmn1p', ('primaria', 1, 'artistica'): 'art1p', ('primaria', 1, 'ed-fisica'): 'ef1p'}

# del cole a la uni: itinerarios de cada materia por etapas
MAPA = [
    ('Matemáticas', ['Matemáticas (Primaria)', 'Matemáticas (ESO)', 'Matemáticas I y II', 'Grados de Matemáticas, Ingeniería, Física, Economía…']),
    ('Lengua', ['Lengua (Primaria)', 'Lengua y Literatura (ESO)', 'Lengua I y II', 'Filología, Periodismo, Derecho, Magisterio…']),
    ('Ciencias', ['Conocimiento del Medio', 'Biología y Geología · Física y Química', 'Física, Química, Biología', 'Medicina, Biología, Química, Ingenierías…']),
    ('Humanidades', ['Conocimiento del Medio', 'Geografía e Historia', 'Historia, Filosofía, Latín, Griego, Arte', 'Historia, Filosofía, Bellas Artes, Arqueología…']),
    ('Tecnología', ['Conocimiento del Medio', 'Tecnología y Digitalización', 'Tecnología e Ingeniería, Dibujo Técnico', 'Ingenierías, Arquitectura, Informática…']),
]


def main():
    import importlib
    etapas = []
    for eid, enom, ecol, dec, decu, cursos in ESTRUCTURA:
        E = {'id': eid, 'nombre': enom, 'color': ecol, 'decreto': dec, 'decreto_url': decu, 'cursos': []}
        for n, nivel, mats in cursos:
            C = {'id': f'{eid}-{n}', 'n': n, 'nombre': NOMBRE_CURSO[eid].format(n=n), 'nivel': nivel, 'materias': []}
            for m in mats:
                nom, col, ico = MATERIAS[m]
                if eid == 'bachillerato' and m in ('matematicas', 'matematicas-ccss', 'lengua', 'ingles', 'dibujo-tecnico', 'tecnologia-ingenieria', 'latin', 'griego'):
                    nom = nom + (' I' if n == 1 else ' II')
                if eid == 'bachillerato' and m == 'biologia':
                    nom = 'Biología, Geología y Ciencias Ambientales' if n == 1 else 'Biología'
                ent = {'id': m, 'nombre': nom, 'color': col, 'icono': ico, 'estado': 'pendiente'}
                if eid == 'bachillerato' and n == 2 and m in PAU:
                    ent['pau'] = True
                if m in INSTRUMENTAL:
                    ent['instrumental'] = True
                mod = GUIAS.get((eid, n, m))
                if mod:
                    G = importlib.import_module(f'{mod}.guia').G
                    temas = [importlib.import_module(f'{mod}.t{i:02d}').T for i in range(1, G['n_temas'] + 1)]
                    cur = importlib.import_module(f'{mod}.curriculo')
                    ent.update({'estado': 'lista', 'url': G['dir'], 'clave': G['clave'], 'temas': len(temas),
                                'recursos': ['reels', 'simuladores', 'ejemplos', 'test', 'pau', 'chuleta', 'pdf'],
                                'saberes': {c: [T['n'] for T in temas if c in T['saberes']] for c in cur.SABERES}})
                C['materias'].append(ent)
            E['cursos'].append(C)
        etapas.append(E)
    out = {'nombre': 'Apuntes Escolares', 'base': 'Currículo LOMLOE de la Región de Murcia', 'etapas': etapas,
           'mapa': [{'rama': r, 'pasos': p} for r, p in MAPA]}
    with open(os.path.join(RAIZ, 'curriculo.json'), 'w', encoding='utf-8') as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    lista = sum(1 for E in etapas for C in E['cursos'] for M in C['materias'] if M['estado'] == 'lista')
    total = sum(len(C['materias']) for E in etapas for C in E['cursos'])
    print(f'curriculo.json: {len(etapas)} etapas, {total} materias-curso, {lista} guía(s) lista(s)')


if __name__ == '__main__':
    main()
