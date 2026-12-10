from ej import *

E = {
    1: [
        orden('Ordena las etapas de la Edad Media.', ['Alta Edad Media', 'Plena Edad Media', 'Baja Edad Media'], ['La Baja es la última.'], ['Alta → Plena → Baja.']),
        rel('Une cada rey visigodo con su obra.', [('Leovigildo', 'unificación territorial'), ('Recaredo', 'unificación religiosa (589)')], ['Recaredo se convirtió al catolicismo.'], ['Leovigildo: territorio; Recaredo: religión.']),
        num('¿En qué año termina el reino visigodo (batalla de Guadalete)?', 711, ['Comienzo del siglo VIII.'], ['711.']),
    ],
    2: [
        num('¿En qué año fue coronado emperador Carlomagno?', 800, ['Un año redondo.'], ['En el 800.']),
        rel('¿Bizancio o Imperio carolingio?', [('Justiniano', 'Bizancio'), ('Constantinopla', 'Bizancio'), ('missi dominici', 'Imperio carolingio'), ('marcas y condados', 'Imperio carolingio')], ['Bizancio: Imperio romano de Oriente.'], ['Justiniano y Constantinopla: Bizancio; missi y marcas: carolingios.']),
        opc('El Cisma de 1054 separó a…', ['ortodoxos y católicos', 'musulmanes y cristianos', 'francos y visigodos'], 0, ['Oriente y Occidente.'], ['Ortodoxos y católicos.']),
    ],
    3: [
        num('¿En qué año fue la Hégira, inicio del calendario musulmán?', 622, ['Siglo VII.'], ['622.']),
        vf('¿Aportación del mundo islámico?', [('numeración (cifras «arábigas»)', True), ('álgebra', True), ('papel en Occidente', True), ('imprenta', False)], ['La imprenta es europea, s. XV.'], ['Numeración, álgebra, medicina, papel.']),
        rel('Une cada dinastía con su capital.', [('omeyas', 'Damasco'), ('abasíes', 'Bagdad')], ['Los abasíes fundaron Bagdad.'], ['Omeyas Damasco, abasíes Bagdad.']),
    ],
    4: [
        orden('Ordena cronológicamente.', ['Llegada de los musulmanes (711)', 'Fundación de Murcia (825)', 'Califato de Córdoba (929)', 'Fin del reino nazarí (1492)'], ['Murcia se funda en el siglo IX.'], ['711 → 825 → 929 → 1492.']),
        rel('Une cada grupo de al-Ándalus.', [('muladíes', 'hispanos convertidos al islam'), ('mozárabes', 'cristianos en al-Ándalus'), ('bereberes', 'musulmanes del norte de África')], ['Mozárabes: cristianos.'], ['Muladíes, mozárabes y bereberes.']),
        opc('¿Qué legado andalusí sigue vivo en la huerta de Murcia?', ['el regadío con acequias y norias', 'las catedrales góticas', 'los castillos de hierro'], 0, ['Agua para cultivar.'], ['El regadío (acequias, norias, azudes).']),
    ],
    5: [
        rel('¿Qué da cada parte en el vasallaje?', [('el señor', 'protección y un feudo'), ('el vasallo', 'fidelidad y ayuda militar')], ['Contrato personal.'], ['Señor: protección y feudo; vasallo: fidelidad y ayuda.']),
        rel('¿Privilegiado o no privilegiado?', [('nobleza', 'privilegiado'), ('clero', 'privilegiado'), ('campesinos', 'no privilegiado')], ['Los privilegiados no pagaban impuestos.'], ['Nobleza y clero privilegiados; campesinos no.']),
        opc('La rotación trienal dividía las tierras en…', ['tres hojas, una en barbecho', 'dos hojas', 'cuatro hojas sin descanso'], 0, ['trienal = tres.'], ['Tres partes; una descansa cada año.']),
    ],
    6: [
        orden('Ordena las conquistas cristianas.', ['Toledo (1085)', 'Navas de Tolosa (1212)', 'Córdoba (1236)', 'Sevilla (1248)'], ['Toledo es la más antigua.'], ['1085 → 1212 → 1236 → 1248.']),
        rel('Une cada forma de repoblación.', [('presura', 'ocupar tierras vacías'), ('órdenes militares', 'grandes territorios para monjes-guerreros'), ('repartimientos', 'reparto de tierras conquistadas')], ['Presura: la primera.'], ['Presura, órdenes militares y repartimientos.']),
        opc('Las Cortes medievales eran…', ['asambleas de los estamentos convocadas por el rey', 'tribunales de justicia', 'palacios'], 0, ['Votaban impuestos.'], ['Asambleas de los estamentos.']),
    ],
    7: [
        num('¿En qué año se firma el Tratado de Alcaraz?', 1243, ['Mediados del siglo XIII.'], ['1243.']),
        opc('¿Quién sofocó la revuelta mudéjar de Murcia (1264-1266)?', ['Jaime I de Aragón', 'Fernando III', 'Abderramán III'], 0, ['Ayudó a su yerno Alfonso X.'], ['Jaime I.']),
        opc('Hasta 1492 el reino de Murcia fue…', ['frontera con el reino nazarí de Granada', 'parte de Portugal', 'independiente'], 0, ['Sociedad de frontera.'], ['Frontera con Granada.']),
    ],
    8: [
        orden('Ordena los grados de un gremio.', ['Aprendiz', 'Oficial', 'Maestro'], ['El maestro es dueño del taller.'], ['Aprendiz → oficial → maestro.']),
        opc('La burguesía estaba formada por…', ['comerciantes y artesanos de las ciudades', 'nobles', 'campesinos'], 0, ['Burgo = ciudad.'], ['Comerciantes y artesanos.']),
        rel('Une cada ruta con sus ciudades.', [('Mediterráneo', 'Venecia, Génova, Barcelona'), ('Báltico', 'la Hansa')], ['Hansa: norte de Europa.'], ['Mediterráneo y Báltico.']),
    ],
    9: [
        num('¿En qué año se fundó la Universidad de Salamanca?', 1218, ['Siglo XIII.'], ['1218.']),
        opc('«Ora et labora» resume la vida…', ['en los monasterios', 'en los castillos', 'en los gremios'], 0, ['Reza y trabaja.'], ['Monástica.']),
        opc('El Camino de Santiago fue…', ['una ruta de peregrinación e intercambio cultural', 'una calzada romana militar', 'una ruta comercial con Asia'], 0, ['Tumba del apóstol.'], ['Peregrinación e intercambio.']),
    ],
    10: [
        vf('¿Rasgo románico?', [('arco de medio punto', True), ('bóveda de cañón', True), ('muros gruesos', True), ('grandes vidrieras', False)], ['Las vidrieras son góticas.'], ['Medio punto, cañón, muros gruesos.']),
        opc('La figura de Cristo en majestad de las portadas románicas es el…', ['Pantocrátor', 'Partenón', 'arbotante'], 0, ['Dentro de una mandorla.'], ['Pantocrátor.']),
        opc('La planta típica de una iglesia románica es…', ['de cruz latina', 'circular', 'cuadrada'], 0, ['Un brazo más largo.'], ['Cruz latina.']),
    ],
    11: [
        rel('¿Románico o gótico?', [('arco apuntado', 'gótico'), ('arco de medio punto', 'románico'), ('arbotante', 'gótico'), ('bóveda de cañón', 'románico')], ['Gótico: más alto y luminoso.'], ['Apuntado y arbotante: gótico; medio punto y cañón: románico.']),
        num('¿En qué año se empezó la catedral de Murcia?', 1394, ['Finales del siglo XIV.'], ['1394.']),
        opc('El arte mudéjar usa…', ['técnicas islámicas (ladrillo, yeso, madera) en edificios cristianos', 'piedra y mármol romanos', 'hormigón'], 0, ['Mudéjares: musulmanes en reinos cristianos.'], ['Técnicas islámicas en edificios cristianos.']),
    ],
    12: [
        vf('Causas de la crisis del siglo XIV:', [('hambre', True), ('peste', True), ('guerra', True), ('descubrimiento de América', False)], ['América es de 1492.'], ['Hambre, peste y guerra.']),
        opc('La peste negra (1347-1351) mató a…', ['entre un tercio y la mitad de la población europea', 'un 1 %', 'casi nadie'], 0, ['Enorme mortalidad.'], ['Entre un tercio y la mitad.']),
        num('¿Cuántos años duró la guerra de los Cien Años (1337-1453)?', 116, ['Resta.'], ['1453 − 1337 = 116 años.']),
    ],
}
