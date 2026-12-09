# -*- coding: utf-8 -*-
"""Textos de ayuda "?" del Tablero Elecciones AR (mismo formato que Macro y Energía).

Cada texto tiene cinco partes: Qué es / Qué muestra / Cómo leerlo / Comparación / Fuente.
Sin valores fijos (los números cambian con cada elección). Las definiciones que se repiten
están en DEF y se usan con la misma redacción en todos los visuales.
build_elecciones.py los pone en visualHeaderTooltip de cada visual (clave = nombre del visual).
Auditoría: python scripts/powerbi/auditar_ayuda.py powerbi/elecciones docs/ayuda_elecciones.json
"""

DEF = {
    'espacio': 'un espacio político agrupa las listas y fórmulas de distintos años en diez familias comparables en el tiempo '
               '(Peronismo, UCR y aliados, PRO-JxC, La Libertad Avanza, Terceras vías, Centroderecha, Centroizquierda, Izquierda, '
               'Provinciales y Otros), con reglas fijas que están en la página Datos.',
    'intermedia': 'las elecciones intermedias son las legislativas de la mitad del mandato presidencial (1985, 1987, 1991, 1993... hasta la última): '
                  'se renueva la mitad de la Cámara de Diputados y, desde 2001, un tercio del Senado, sin elegir presidente.',
    'presidencial': 'la elección presidencial elige la fórmula de presidente y vicepresidente; desde 1995 gana en primera vuelta quien supera el 45% '
                    'de los votos positivos, o el 40% con más de 10 puntos de ventaja; si no, hay balotaje (segunda vuelta) entre las dos más votadas.',
    'balotaje': 'el balotaje es la segunda vuelta presidencial entre las dos fórmulas más votadas; se hizo en 2015 y 2023.',
    'positivos': 'los votos positivos son los emitidos por alguna fórmula o lista; no incluyen los votos en blanco ni los nulos.',
    'margen': 'el margen es la diferencia, en puntos porcentuales (pp), entre el porcentaje del primero y el del segundo.',
    'participacion': 'la participación es la cantidad de votantes dividida por los electores habilitados del padrón (sin residentes en el exterior).',
    'blancos': 'los votos en blanco son sobres sin boleta o con boleta en blanco; los nulos, los que no se pueden atribuir (boletas mezcladas o rotas).',
    'distrito': 'cada provincia y la Ciudad de Buenos Aires son un distrito electoral: hay 24.',
    'dhondt': "las bancas de diputados de cada distrito se reparten por el sistema D'Hondt entre las listas que superan el 3% del padrón: "
              'se dividen los votos de cada lista por 1, 2, 3... y las bancas van a los cocientes más altos.',
    'senado': 'cada distrito elige 3 senadores cada seis años: 2 bancas para la lista más votada y 1 para la segunda.',
    'composicion': 'la composición de una cámara suma las bancas ganadas en las elecciones que siguen vigentes (las 2 últimas en Diputados, '
                   'las 3 últimas en el Senado), según la lista que ganó la banca y no según el bloque que el legislador integra después.',
    'gobernador': 'el gobernador es el jefe del Poder Ejecutivo de cada provincia (en la Ciudad de Buenos Aires, el jefe de Gobierno, electo desde 1996); '
                  'dura cuatro años.',
    'mapa': 'cada provincia se pinta según un valor de la elección elegida; hacer clic en una provincia filtra el resto de la página.',
    'provincia': 'el segmentador "Provincia" vale para todas las páginas: vacío muestra el total del país; con una provincia elegida, los datos son de esa provincia.',
}

F_PRES = 'Atlas Electoral de Andy Tow vía PolAr (1983-2019, escrutinio definitivo) y Cámara Nacional Electoral (2023); PASO: Dirección Nacional Electoral (provisorio).'
F_DIP = 'Dirección Nacional Electoral (2011 en adelante, escrutinio provisorio), PolAr/Andy Tow (2003-2009) y base de Ernesto Calvo (1983-1999), compiladas en 257arg.'
F_ELEC = 'Dirección Nacional Electoral, Cámara Nacional Electoral y Atlas Electoral de Andy Tow (PolAr), compilados en 257arg; espacios asignados por el tablero.'
F_GOB = 'Atlas Electoral de Andy Tow vía PolAr y 257arg; lo que falta sale de informes oficiales provinciales y prensa (data/elecciones/manual).'
F_BANCAS = "cálculo del tablero con los votos de la Dirección Nacional Electoral, PolAr/Andy Tow y 257arg (D'Hondt con piso del 3% del padrón; Senado 2 + 1)."


def _t(que_es, que_muestra, como, comp, fuente, objeto='este gráfico'):
    return ('Qué es: %s\nQué muestra %s: %s\nCómo leerlo: %s\nComparación: %s\nFuente: %s'
            % (que_es, objeto, que_muestra, como, comp, fuente))


TJ, GR, TB, MP, PN = 'esta tarjeta', 'este gráfico', 'esta tabla', 'este mapa', 'este panel'

AYUDA = {
    # ------------------------------------------------------------------ Resumen
    'resumen_k0': _t(DEF['balotaje'], 'la fórmula que ganó la última elección presidencial definida en las urnas (balotaje o primera vuelta).',
                     'el año y la instancia figuran en el título de la tarjeta.', 'contra la fórmula que salió segunda en esa misma elección.', F_PRES, TJ),
    'resumen_k1': _t(DEF['positivos'], 'el porcentaje de votos positivos que sacó la fórmula ganadora de la última elección presidencial.',
                     'en un balotaje, más de 50% es obligatorio para ganar; cuanto más lejos de 50%, más holgado el triunfo.',
                     'contra el resto de los votos positivos, que fueron para la otra fórmula.', F_PRES, TJ),
    'resumen_k2': _t(DEF['intermedia'], 'el espacio político más votado para diputados nacionales en la última elección intermedia, sumando el país.',
                     'es la suma de las listas de ese espacio en los 24 distritos; el año figura en el título.',
                     'contra el resto de los espacios en la misma elección (gráfico de barras de abajo).', F_DIP, TJ),
    'resumen_k3': _t(DEF['espacio'], 'el porcentaje de votos positivos para diputados que sacó el espacio más votado en la última intermedia, en todo el país.',
                     'por encima de 40% es una elección muy fuerte para una intermedia; por debajo de 30%, un triunfo con el voto repartido.',
                     'contra los demás espacios en la misma elección.', F_DIP, TJ),
    'resumen_k4': _t(DEF['participacion'], 'qué parte del padrón fue a votar en la última elección intermedia.',
                     'más alta = más gente votó; en las intermedias suele ser más baja que en las presidenciales.',
                     'contra las elecciones anteriores en la página Participación.', F_DIP, TJ),
    'res_mapa': _t(DEF['mapa'], 'el espacio de la lista más votada para diputados en cada provincia en la última elección intermedia.',
                   'cada color es un espacio (los colores son los mismos en todo el tablero).',
                   'contra el ganador nacional de la tarjeta de arriba: muestra dónde ganó y dónde perdió.', F_DIP, MP),
    'res_evol': _t(DEF['intermedia'], 'el porcentaje de votos para diputados de cada espacio en todo el país, en cada elección intermedia desde 1985.',
                   'cada línea es un espacio; los cortes son años sin ese espacio (por ejemplo, LLA aparece desde 2021).',
                   'una intermedia contra las anteriores; no incluye los diputados elegidos en años presidenciales.', F_DIP, GR),
    'res_barras': _t(DEF['espacio'], 'el porcentaje nacional de votos para diputados de cada espacio en la última elección intermedia.',
                     'la barra más larga es el espacio más votado del país.', 'entre espacios de la misma elección.', F_DIP, GR),
    'res_lectura': _t('un resumen en palabras que arma el ETL con los resultados cargados en la planilla.',
                      'los datos principales de la última presidencial, la última intermedia y la participación, en frases cortas.',
                      'se lee de arriba hacia abajo; se actualiza solo cuando se suma una elección nueva.',
                      'contra la elección anterior del mismo tipo cuando el texto lo indica.', F_ELEC, PN),
    'res_tabla': _t(DEF['margen'], 'por provincia, el espacio que ganó la última intermedia para diputados, su porcentaje y el margen sobre el segundo.',
                    'margen chico (menos de 5 pp) = elección reñida en esa provincia.', 'entre provincias de la misma elección.', F_DIP, TB),
    # ------------------------------------------------------------------ Mapa
    'mapa_k0': _t(DEF['provincia'], 'quién ganó la elección elegida en el ámbito elegido: espacio a nivel país, lista o fórmula en una provincia.',
                  'el título dice si es el total del país o una provincia.', 'contra el segundo (tarjeta de margen).', F_ELEC, TJ),
    'mapa_k1': _t(DEF['positivos'], 'el porcentaje de votos positivos del ganador de la elección elegida, en el país o en la provincia elegida.',
                  'más de 50% = ganó con mayoría absoluta.', 'contra el porcentaje del segundo.', F_ELEC, TJ),
    'mapa_k2': _t(DEF['margen'], 'la ventaja del ganador sobre el segundo en la elección elegida.',
                  'menos de 5 pp = elección reñida; más de 20 pp = triunfo amplio.', 'primero contra segundo en el mismo ámbito.', F_ELEC, TJ),
    'mapa_k3': _t(DEF['participacion'], 'qué parte del padrón votó en la elección elegida, en el país o en la provincia elegida.',
                  'más alta = más gente fue a votar; el voto es obligatorio de 18 a 70 años.', 'contra otras elecciones en la página Participación.', F_ELEC, TJ),
    'map_lectura': _t('un texto automático armado con las medidas del tablero.', 'en una frase, quién ganó, con cuánto, a quién le ganó, por cuánto y con qué participación.',
                      'cambia al elegir otra elección o provincia.', 'primero contra segundo en el mismo ámbito.', F_ELEC, PN),
    'map_mapa': _t(DEF['mapa'], 'el espacio que ganó en cada provincia en la elección elegida; al pasar el mouse aparece el detalle de la provincia.',
                   'cada color es un espacio; clic en una provincia para ver su resultado en toda la página (Ctrl + clic para sumar).',
                   'entre provincias de la misma elección.', F_ELEC, MP),
    'map_barras': _t(DEF['espacio'], 'el porcentaje de votos positivos de cada espacio en la elección y el ámbito elegidos.',
                     'la barra más larga es el más votado; sigue al clic en el mapa.', 'entre espacios de la misma elección.', F_ELEC, GR),
    'map_tabla': _t(DEF['margen'], 'para cada provincia, el espacio ganador, su porcentaje, el margen y la participación en la elección elegida.',
                    'se puede ordenar por cualquier columna con un clic en el encabezado.', 'entre provincias de la misma elección.', F_ELEC, TB),
    # ------------------------------------------------------------------ Por espacio
    'fue_mapa': _t(DEF['espacio'], 'el porcentaje de votos del espacio elegido en cada provincia, en la elección elegida.',
                   'más oscuro = más votos, en escalones de 10 puntos; gris = el espacio no compitió o no hay datos.',
                   'entre provincias para el mismo espacio y la misma elección.', F_ELEC, MP),
    'fue_barras': _t(DEF['espacio'], 'las provincias ordenadas según el porcentaje de votos del espacio elegido.',
                     'arriba están sus bastiones; abajo, donde es más débil.', 'entre provincias para el mismo espacio.', F_ELEC, GR),
    # ------------------------------------------------------------------ Presidenciales
    'presidenciales_k0': _t(DEF['presidencial'], 'la fórmula ganadora de la elección elegida, en el país o en la provincia elegida.',
                            'en una provincia es la fórmula más votada ahí, que puede no ser la que ganó en el país.', 'contra la segunda fórmula.', F_PRES, TJ),
    'presidenciales_k1': _t(DEF['positivos'], 'el porcentaje de votos positivos de la fórmula ganadora.',
                            'en primera vuelta, 45% (o 40% con 10 puntos de ventaja) alcanza para ganar sin balotaje.', 'contra el porcentaje de la segunda fórmula.', F_PRES, TJ),
    'presidenciales_k2': _t(DEF['presidencial'], 'la fórmula que salió segunda en la elección elegida.',
                            'en una primera vuelta sin ganador, es la que pasa al balotaje.', 'contra la ganadora (tarjeta de margen).', F_PRES, TJ),
    'presidenciales_k3': _t(DEF['margen'], 'la diferencia entre la fórmula ganadora y la segunda.',
                            'menos de 5 pp = elección reñida.', 'primera contra segunda fórmula en el mismo ámbito.', F_PRES, TJ),
    'presidenciales_k4': _t(DEF['distrito'], 'en cuántos de los 24 distritos fue más votada la fórmula que ganó en el país.',
                            'más distritos = triunfo más extendido en el territorio.', 'sobre el total de 24 distritos.', F_PRES, TJ),
    'pre_barras': _t(DEF['presidencial'], 'el porcentaje de votos positivos de las ocho fórmulas más votadas en la elección y el ámbito elegidos.',
                     'la barra más larga es la ganadora; sigue al clic en el mapa.', 'entre fórmulas de la misma elección.', F_PRES, GR),
    'pre_mapa': _t(DEF['mapa'], 'el espacio de la fórmula más votada en cada provincia en la elección presidencial elegida.',
                   'cada color es un espacio; al pasar el mouse aparece el detalle de la provincia.', 'entre provincias de la misma elección.', F_PRES, MP),
    'pre_tabla': _t(DEF['margen'], 'por provincia, la fórmula ganadora, la segunda, sus porcentajes y el margen en la elección elegida.',
                    'clic en un encabezado para ordenar; margen chico = provincia reñida.', 'entre provincias de la misma elección.', F_PRES, TB),
    'pre_hist': _t(DEF['espacio'], 'el porcentaje de votos de cada espacio en la primera vuelta presidencial de cada año desde 1983, en el país o en la provincia elegida.',
                   'cada línea es un espacio; un corte significa que ese espacio no presentó fórmula.', 'una elección contra las anteriores.', F_PRES, GR),
    # ------------------------------------------------------------------ Intermedias
    'intermedias_k0': _t(DEF['intermedia'], 'en el país, el espacio más votado para diputados; en una provincia, la lista más votada.',
                         'en el total del país se suman las listas de cada espacio en los 24 distritos.', 'contra el segundo.', F_DIP, TJ),
    'intermedias_k1': _t(DEF['positivos'], 'el porcentaje de votos positivos para diputados del más votado.',
                         'en una intermedia el voto suele estar más repartido que en una presidencial.', 'contra el porcentaje del segundo.', F_DIP, TJ),
    'intermedias_k2': _t(DEF['espacio'], 'el segundo espacio (país) o la segunda lista (provincia) en la elección elegida.',
                         'es el principal competidor del ganador.', 'contra el más votado.', F_DIP, TJ),
    'intermedias_k3': _t(DEF['distrito'], 'en cuántos de los 24 distritos fue más votado el espacio que ganó en el país.',
                         'un espacio puede ganar el total con pocos distritos si gana en los más grandes (Buenos Aires, Córdoba, Santa Fe, CABA).',
                         'sobre el total de 24 distritos.', F_DIP, TJ),
    'intermedias_k4': _t(DEF['participacion'], 'qué parte del padrón votó en la elección legislativa elegida.',
                         'en las intermedias suele ser más baja que en las presidenciales.', 'contra otras elecciones en la página Participación.', F_DIP, TJ),
    'int_barras': _t(DEF['espacio'], 'el porcentaje de votos para diputados de cada espacio en la elección y el ámbito elegidos.',
                     'la barra más larga es el más votado; sigue al clic en el mapa.', 'entre espacios de la misma elección.', F_DIP, GR),
    'int_mapa': _t(DEF['mapa'], 'el espacio de la lista de diputados más votada en cada provincia.',
                   'cada color es un espacio; al pasar el mouse aparece el detalle de la provincia.', 'entre provincias de la misma elección.', F_DIP, MP),
    'int_tabla': _t(DEF['margen'], 'por provincia, la lista ganadora, su espacio, su porcentaje, el margen y si cambió el espacio ganador.',
                    '"Cambia" = ganó un espacio distinto al de la elección anterior de diputados en esa provincia.',
                    'contra la elección anterior de diputados de la misma provincia.', F_DIP, TB),
    'int_hist': _t(DEF['intermedia'], 'el porcentaje de votos para diputados de cada espacio en cada intermedia desde 1985, en el país o en la provincia elegida.',
                   'cada línea es un espacio; un corte significa que ese espacio no compitió.', 'una intermedia contra las anteriores.', F_DIP, GR),
    # ------------------------------------------------------------------ Evolución
    'evo_matriz': _t(DEF['espacio'], 'el espacio ganador en cada provincia (filas) y cada elección (columnas) de los tipos elegidos.',
                     'cada celda tiene el color del espacio ganador; una fila de un solo color es una provincia que nunca cambió.',
                     'cada elección contra la anterior del mismo tipo en la misma provincia.', F_ELEC, 'esta matriz'),
    'evo_cambios': _t('un cambio de ganador ocurre cuando en una provincia gana un espacio distinto al de la elección anterior del mismo tipo.',
                      'por provincia, cuántas veces cambió el espacio ganador y cuántas elecciones ganó el peronismo, con los tipos elegidos.',
                      'muchos cambios = provincia competitiva; pocos = provincia con un espacio dominante.', 'entre provincias.', F_ELEC, TB),
    # ------------------------------------------------------------------ Participación
    'par_hist': _t(DEF['participacion'], 'la participación en cada primera vuelta presidencial y cada intermedia desde 1983, en el país o en la provincia elegida.',
                   'dos líneas: presidenciales e intermedias; la de intermedias suele quedar abajo.', 'una elección contra las anteriores del mismo tipo.', F_ELEC, GR),
    'par_blancos': _t(DEF['blancos'], 'el porcentaje de votos en blanco y nulos sobre el total de votantes en cada elección.',
                      'más alto = más votantes que no eligieron ninguna opción; suele subir en momentos de enojo con la política.',
                      'entre elecciones presidenciales e intermedias.', F_ELEC, GR),
    'par_k0': _t(DEF['participacion'], 'la participación de la elección elegida, en el país o en la provincia elegida.',
                 'el voto es obligatorio de 18 a 70 años; lo que falta para 100% son los que no votaron.', 'contra el gráfico de evolución.', F_ELEC, TJ),
    'par_mapa': _t(DEF['participacion'], 'la participación de cada provincia en la elección elegida.',
                   'más oscuro = más participación; al pasar el mouse se ven también los blancos y nulos.', 'entre provincias de la misma elección.', F_ELEC, MP),
    'par_tabla': _t(DEF['blancos'], 'la participación y los votos en blanco y nulos de cada provincia en la elección elegida.',
                    'ordenada de mayor a menor participación.', 'entre provincias de la misma elección.', F_ELEC, TB),
    # ------------------------------------------------------------------ Datos
    'dat_control': _t('el control compara el porcentaje del ganador que calcula el tablero con el resultado oficial publicado.',
                      'cada elección presidencial con el porcentaje oficial, el del tablero y la diferencia en puntos.',
                      'diferencia 0 = coincide; las diferencias se explican en la columna Estado y en la nota de cada elección.',
                      'tablero contra resultado oficial.', 'Dirección Nacional Electoral, Cámara Nacional Electoral y hoja control de la planilla.', TB),
    'dat_espacios': _t(DEF['espacio'], 'los diez espacios y qué partidos y frentes incluye cada uno.',
                       'sirve para saber en qué espacio se contó cada lista; las reglas completas están en data/elecciones/reglas_espacios.csv.',
                       'los mismos espacios se usan en todas las páginas y en todos los años.', 'clasificación del tablero (hoja espacios de la planilla).', TB),
    # ------------------------------------------------------------------ Provincia
    'provincia_k0': _t(DEF['gobernador'], 'quién gobierna hoy la provincia elegida.',
                       'sin provincia elegida no muestra un nombre: elegí una en el segmentador o en el mapa.', 'contra la historia de gobernadores de la tabla.', F_GOB, TJ),
    'provincia_k1': _t(DEF['espacio'], 'el espacio del gobernador actual y los años de su mandato.',
                       'los frentes de Cambiemos/JxC cuentan como PRO-JxC aunque el gobernador sea radical.', 'contra el espacio que ganó la última elección nacional en la provincia.', F_GOB, TJ),
    'provincia_k2': _t(DEF['balotaje'], 'la fórmula más votada en el último balotaje en la provincia elegida (o en el país) y su porcentaje.',
                       'muestra cómo votó la provincia en la última definición presidencial.', 'contra el resultado nacional.', F_PRES, TJ),
    'provincia_k3': _t(DEF['intermedia'], 'la lista más votada en la última elección de diputados en la provincia elegida (o el espacio, en el país) y su porcentaje.',
                       'es la foto electoral más reciente de la provincia.', 'contra el gobernador actual y el último balotaje.', F_DIP, TJ),
    'provincia_k4': _t(DEF['composicion'], 'cuántos diputados nacionales en ejercicio tiene cada espacio por la provincia elegida (o en toda la Cámara).',
                       'se muestran los espacios de más a menos bancas; en el total del país, los tres primeros y el resto como "otros".',
                       'entre espacios; es por lista, puede diferir del conteo de bloques.', F_BANCAS, TJ),
    'provincia_k5': _t(DEF['senado'], 'cuántos senadores nacionales en ejercicio tiene cada espacio por la provincia elegida (o en todo el Senado).',
                       'por provincia siempre suman 3; en el total del país se muestran los tres primeros y el resto como "otros".',
                       'entre espacios; es por lista, puede diferir del conteo de bloques.', F_BANCAS, TJ),
    'pro_mapa': _t(DEF['mapa'], 'el espacio del gobernador actual de cada provincia.',
                   'clic en una provincia para elegirla: el resto de la página y las otras páginas pasan a mostrar esa provincia.',
                   'entre provincias.', F_GOB, MP),
    'pro_dip': _t(DEF['espacio'], 'el porcentaje de votos para diputados de cada espacio en cada elección desde 1983, en la provincia elegida.',
                  'cada línea es un espacio; incluye diputados de años presidenciales e intermedios.', 'una elección contra las anteriores en la misma provincia.', F_DIP, GR),
    'pro_pres': _t(DEF['presidencial'], 'el porcentaje de votos de cada espacio en la primera vuelta presidencial de cada año, en la provincia elegida.',
                   'cada línea es un espacio; un corte = no presentó fórmula.', 'la provincia contra sí misma en el tiempo.', F_PRES, GR),
    'pro_gob': _t(DEF['gobernador'], 'cada elección a gobernador de la provincia elegida: año, gobernador electo, espacio, porcentaje y margen.',
                  'ordenada de la más nueva a la más vieja; el círculo muestra las iniciales (o la foto, si se cargó foto_url).',
                  'cada elección contra las anteriores de la provincia.', F_GOB, TB),
    'pro_gob_ult': _t(DEF['positivos'], 'el porcentaje de las seis listas más votadas en la última elección a gobernador de la provincia elegida.',
                      'la barra más larga es la del gobernador electo.', 'entre listas de la misma elección.', F_GOB, GR),
    # ------------------------------------------------------------------ Congreso
    'con_lectura': _t(DEF['composicion'], 'en palabras, cuántas bancas ganó cada espacio en la elección elegida y cómo queda la cámara.',
                      'cambia con la cámara, el año y la provincia elegidos.', 'contra la mayoría necesaria para tener quórum propio (mitad más uno).', F_BANCAS, PN),
    'con_hemiciclo': _t(DEF['composicion'], 'la cámara elegida como un hemiciclo: cada punto es una banca, con el color del espacio de la lista que la ganó.',
                        'los espacios van de izquierda a derecha según la cantidad de bancas; la mitad más uno es la mayoría propia.',
                        'contra el total de bancas de la cámara (257 diputados, 72 senadores).', F_BANCAS, 'este gráfico'),
    'con_hist': _t(DEF['composicion'], 'cuántas bancas tuvo cada espacio en la cámara elegida después de cada elección.',
                   'cada línea es un espacio; la composición de Diputados arranca en 1987 y la del Senado en 2007.',
                   'una elección contra las anteriores.', F_BANCAS, GR),
    'con_mapa': _t(DEF['dhondt'], 'el espacio que más bancas ganó en cada distrito en la elección elegida.',
                   'al pasar el mouse se ve el reparto de bancas entre las listas y cuántas había en juego.', 'entre distritos de la misma elección.', F_BANCAS, MP),
    'con_barras': _t(DEF['dhondt'], 'cuántas bancas ganó cada espacio en la elección elegida (no la composición total de la cámara).',
                     'la barra más larga es el espacio que más bancas sumó.', 'entre espacios de la misma elección.', F_BANCAS, GR),
    'con_tabla': _t(DEF['dhondt'], 'por distrito, cada lista que consiguió bancas, su espacio, su porcentaje de votos y cuántas bancas ganó.',
                    'una lista sin bancas no figura (no llegó al 3% del padrón o a un cociente alto).', 'entre listas del mismo distrito.', F_BANCAS, TB),
    # ------------------------------------------------------------------ Gobernadores
    'gob_lectura': _t(DEF['gobernador'], 'en palabras, cuántas provincias gobernaba cada espacio a fin del año elegido (o quién gobernaba la provincia elegida).',
                      'cambia con el año y la provincia.', 'entre espacios en el mismo año.', F_GOB, PN),
    'gob_mapa': _t(DEF['gobernador'], 'quién gobernaba cada provincia a fin del año elegido, pintada con el color de su espacio.',
                   'al pasar el mouse se ve el gobernador y su mandato; clic para ver la historia de esa provincia.', 'entre provincias en el mismo año.', F_GOB, MP),
    'gob_barras': _t(DEF['espacio'], 'cuántas provincias gobernaba cada espacio a fin del año elegido.',
                     'suman 24 cuando todas las provincias tienen gobernador electo (antes de 1996 la Ciudad tenía intendente designado).',
                     'entre espacios en el mismo año.', F_GOB, GR),
    'gob_actuales': _t(DEF['gobernador'], 'la lista de gobernadores en ejercicio a fin del año elegido, con su espacio.',
                       'ordenada por provincia; el círculo muestra las iniciales (o la foto, si se cargó foto_url).', 'entre provincias en el mismo año.', F_GOB, TB),
    'gob_historia': _t(DEF['margen'], 'cada elección a gobernador: año, provincia, gobernador electo, espacio, porcentaje, segundo y margen.',
                       'ordenada de la más nueva a la más vieja; con una provincia elegida muestra solo esa.', 'cada elección contra las anteriores de la provincia.', F_GOB, TB),
    'gob_tendencia': _t(DEF['espacio'], 'cuántas provincias gobernó cada espacio a fin de cada año desde 1983.',
                        'cada línea es un espacio; subidas y bajadas siguen los ciclos de elecciones provinciales.', 'un año contra los anteriores.', F_GOB, GR),
    # ------------------------------------------------------------------ Presidentes
    'prs_tarjetas': _t(DEF['presidencial'], 'los mandatos presidenciales surgidos de las urnas desde 1983, cada uno con el color de su espacio.',
                       'cada tarjeta muestra presidente, años de mandato y porcentaje con el que ganó (iniciales o foto, si se cargó foto_url).',
                       'entre mandatos.', F_PRES, PN),
    'prs_tabla': _t(DEF['presidencial'], 'el detalle de cada mandato: presidente, fórmula, espacio, porcentaje, instancia en la que se definió y notas.',
                    '"Definida en" dice si ganó en primera vuelta o en balotaje.', 'entre mandatos.', F_PRES, TB),
    'prs_barras': _t(DEF['espacio'], 'cuántos años gobernó cada espacio con presidentes electos desde 1983 (el mandato en curso se cuenta hasta hoy).',
                     'no incluye los presidentes elegidos por la Asamblea Legislativa en 2001-2002.', 'entre espacios.', F_PRES, GR),
}
