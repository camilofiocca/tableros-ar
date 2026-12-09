# -*- coding: utf-8 -*-
"""Glosario del Tablero Elecciones AR: tabla calculada `Glosario` (DATATABLE) y página Glosario.

Mismo formato que el Glosario de Macro (columnas Orden, Bloque, Término, Significado). Vive solo en el modelo:
si se agrega o cambia un término, actualizar esta lista, los "?" que lo usan (elecciones_ayuda.py) y docs/elecciones.md.
Los espacios políticos se leen de data/elecciones/espacios.csv para que la descripción sea la misma que en la página Datos.
"""
import csv, os

AQUI = os.path.dirname(os.path.abspath(__file__))
ESPACIOS_CSV = os.path.join(AQUI, '..', '..', 'data', 'elecciones', 'espacios.csv')

B1, B2, B3, B4, B5 = ('1. Elecciones y cargos', '2. Votos y resultados', '3. Bancas y Congreso',
                      '4. Espacios políticos', '5. Cómo leer el tablero')

TERMINOS = [
    (B1, 'Elección presidencial', 'Elige la fórmula de presidente y vicepresidente cada cuatro años. Desde la reforma de 1994 es por voto directo; '
                                  'en 1983 y 1989 votaba un colegio electoral, y el tablero muestra los votos populares.'),
    (B1, 'Primera vuelta', 'Primera ronda de la elección presidencial. Gana quien supera el 45% de los votos positivos, o el 40% con más de 10 puntos de ventaja sobre el segundo.'),
    (B1, 'Balotaje (segunda vuelta)', 'Si nadie gana en primera vuelta, compiten solo las dos fórmulas más votadas. Hubo balotaje en 2015 y 2023.'),
    (B1, 'PASO', 'Primarias Abiertas, Simultáneas y Obligatorias (2011-2023): definen qué listas compiten en la general y quiénes las integran. '
                 'Para pasar, una agrupación necesita el 1,5% de los votos válidos.'),
    (B1, 'Elección intermedia', 'Elección legislativa en la mitad del mandato presidencial (1985, 1987, 1991, 1993...): se renueva la mitad de Diputados y un tercio del Senado.'),
    (B1, 'Diputados nacionales', 'Cámara de 257 bancas repartidas entre los 24 distritos según su población. Mandato de cuatro años; se renueva por mitades cada dos.'),
    (B1, 'Senadores nacionales', 'Cámara de 72 bancas: 3 por distrito. Mandato de seis años; se renueva por tercios cada dos. Elección directa desde 2001.'),
    (B1, 'Gobernador', 'Jefe del Poder Ejecutivo de una provincia, por cuatro años. En la Ciudad de Buenos Aires es el jefe de Gobierno, electo desde 1996 (antes, intendente designado).'),
    (B1, 'Distrito electoral', 'Cada una de las 23 provincias y la Ciudad de Buenos Aires: 24 distritos. Las listas de diputados y senadores se votan por distrito.'),
    (B2, 'Padrón (electores habilitados)', 'Personas habilitadas para votar en un distrito. El tablero no incluye a los residentes en el exterior.'),
    (B2, 'Participación', 'Votantes sobre electores habilitados. El voto es obligatorio de 18 a 70 años y optativo de 16 a 18 y después de los 70.'),
    (B2, 'Votos positivos', 'Votos emitidos por alguna fórmula o lista. Los porcentajes del tablero se calculan sobre los votos positivos.'),
    (B2, 'Votos en blanco y nulos', 'En blanco: sobre vacío o boleta en blanco. Nulos: votos que no se pueden atribuir (boletas de distintos partidos, rotas o con objetos). '
                                    'El tablero los muestra como porcentaje de los votantes.'),
    (B2, 'Margen (pp)', 'Diferencia en puntos porcentuales entre el primero y el segundo. Menos de 5 pp se considera una elección reñida.'),
    (B2, 'Lista y fórmula', 'Lista: candidatos de un partido o frente a diputados, senadores o gobernador en un distrito. Fórmula: el par presidente y vicepresidente.'),
    (B2, 'Escrutinio provisorio', 'Conteo rápido de la noche de la elección, a cargo de la Dirección Nacional Electoral (DINE). No tiene valor legal y suele quedar 1 a 4% debajo del definitivo.'),
    (B2, 'Escrutinio definitivo', 'Conteo oficial que hacen las juntas electorales y publica la Cámara Nacional Electoral (CNE). Es el que vale para asignar cargos.'),
    (B2, 'Distritos ganados', 'En cuántos de los 24 distritos fue más votado el ganador nacional.'),
    (B2, 'Cambio de ganador', 'Cuando en una provincia gana un espacio distinto al de la elección anterior del mismo tipo.'),
    (B3, "Sistema D'Hondt", 'Método para repartir las bancas de diputados de cada distrito: los votos de cada lista se dividen por 1, 2, 3... '
                            'y las bancas van a los cocientes más altos. Favorece levemente a las listas grandes.'),
    (B3, 'Piso del 3% del padrón', 'Para entrar en el reparto de bancas de diputados, una lista necesita votos iguales al 3% de los electores del distrito (Ley 19.945, art. 160).'),
    (B3, 'Mitades de la Cámara', 'Diputados se renueva en dos mitades: una de 127 bancas (1989, 1993... 2025) y otra de 130 (1987, 1991... 2023). 1983 renovó la Cámara entera.'),
    (B3, 'Senado 2 + 1', 'En cada distrito que elige senadores, 2 bancas son para la lista más votada y 1 para la segunda.'),
    (B3, 'Bancas en juego', 'Bancas que se eligen en una elección en un distrito o en todo el país.'),
    (B3, 'Composición por lista', 'Bancas vigentes de cada espacio según la lista con la que se ganó la banca. Puede diferir del conteo oficial por bloques, '
                                  'porque los legisladores cambian de bloque después de asumir.'),
    (B3, 'Bloque parlamentario', 'Grupo de legisladores que actúa en conjunto dentro de una cámara. El tablero no usa bloques: usa la lista que ganó la banca.'),
    (B3, 'Quórum y mayoría propia', 'Para sesionar hace falta la mitad más uno de los miembros (129 diputados, 37 senadores). Un espacio con esa cantidad tiene mayoría propia.'),
    (B3, 'Hemiciclo', 'Dibujo de la cámara en semicírculo: cada punto es una banca, con el color del espacio de la lista que la ganó.'),
    (B4, 'Espacio político', 'Familia de partidos y frentes comparable en el tiempo. Cada lista o fórmula se asigna a uno de diez espacios con reglas fijas '
                             '(data/elecciones/reglas_espacios.csv); gana la primera regla que coincide.'),
    # los diez espacios se agregan desde espacios.csv
    (B5, 'Total del país y provincia', 'El segmentador "Provincia" vale en todas las páginas. Vacío: total del país (en diputados, se suman las listas de cada espacio). '
                                       'Con una provincia elegida, todo se refiere a esa provincia.'),
    (B5, 'Clic en el mapa', 'Un clic en una provincia filtra el resto de la página; Ctrl + clic suma varias. Para volver: clic en la misma provincia o en un lugar vacío del mapa.'),
    (B5, 'Intensidad (escalones de 10 puntos)', 'En la página Por espacio, el tono es más oscuro cuanto más votos sacó el espacio: menos de 10%, 10-20%, 20-30%, 30-40% y 40% o más.'),
    (B5, 'Gobernador a fin de año', 'La página Gobernadores muestra quién gobernaba cada provincia al 31 de diciembre del año elegido.'),
    (B5, 'Años de gobierno', 'Suma de los años de mandato de los presidentes electos de cada espacio desde 1983; el mandato en curso se cuenta hasta hoy.'),
    (B5, 'Iniciales y fotos', 'El tablero no trae fotos de personas: muestra un círculo con las iniciales. Si se completa la columna foto_url de la planilla, muestra esa imagen.'),
    (B5, 'Huecos de datos', 'No hay datos por provincia de las legislativas de 2001; faltan Tierra del Fuego 1987, San Luis 1997 y 1999, Santa Cruz 1999 y La Pampa 2003.'),
    (B5, 'Botón Restablecer', 'En Power BI web, "Restablecer valores predeterminados" (arriba a la derecha) vuelve todos los segmentadores y filtros a como vienen guardados.'),
]


def terminos():
    filas = []
    for b, t, s in TERMINOS:
        filas.append((b, t, s))
        if t == 'Espacio político':
            with open(ESPACIOS_CSV, encoding='utf-8') as f:
                for r in csv.DictReader(f):
                    filas.append((B4, '%s (%s)' % (r['espacio_corto'], r['espacio']) if r['espacio_corto'] != r['espacio'] else r['espacio'],
                                  r['descripcion']))
    return [(i + 1, b, t, s) for i, (b, t, s) in enumerate(filas)]


def _dax(s):
    return '"' + s.replace('"', '""') + '"'


def glosario_tmdl(tag):
    cols = [('Orden', 'int64', True), ('Bloque', 'string', False), ('Término', 'string', False), ('Significado', 'string', False)]
    out = ['table Glosario', '\tlineageTag: %s' % tag('tabla:Glosario'), '']
    for c, tipo, oculto in cols:
        out.append('\tcolumn %s' % c)
        out.append('\t\tdataType: %s' % tipo)
        if oculto:
            out.append('\t\tisHidden')
        out += ['\t\tlineageTag: %s' % tag('col:Glosario.' + c), '\t\tsummarizeBy: none', '\t\tsourceColumn: [%s]' % c]
        if c == 'Término':
            out.append('\t\tsortByColumn: Orden')
        out.append('')
    filas = terminos()
    out += ['\tpartition Glosario = calculated', '\t\tmode: import', '\t\tsource =',
            '\t\t\t\tDATATABLE("Orden", INTEGER, "Bloque", STRING, "Término", STRING, "Significado", STRING,', '\t\t\t\t{']
    for k, (o, b, t, s) in enumerate(filas):
        out.append('\t\t\t\t{%d, %s, %s, %s}%s' % (o, _dax(b), _dax(t), _dax(s), ',' if k < len(filas) - 1 else ''))
    out += ['\t\t\t\t})', '', '\tannotation PBI_Id = %s' % tag('pbiid:Glosario').replace('-', ''), '']
    return '\n'.join(out)
