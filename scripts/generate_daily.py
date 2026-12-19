#!/usr/bin/env python3
"""Genera un notebook Jupyter por fecha, sin dependencias ni servicios externos."""
import argparse
from datetime import date, datetime, timedelta, timezone
import json
from pathlib import Path
import random
import re
import uuid

ROOT = Path(__file__).resolve().parents[1]
PATTERN = re.compile(r"dia_(\d+)_(\d{4}-\d{2}-\d{2})\.ipynb$")
NAMES = ["ventas", "inventario", "clientes", "pedidos", "pagos", "productos"]
CITIES = ["Bogota", "Cali", "Medellin", "Pereira", "Barranquilla"]

def ex(title, instruction, starter, condition, hint):
    return dict(title=title, instruction=instruction, starter=starter,
                condition=condition, hint=hint)

def fundamentals(r):
    source = r.choice(NAMES)
    rows = r.randint(100, 900)
    rate = round(r.uniform(1, 9), 2)
    extra = r.randint(3, 30)
    phrase = f"Iniciando carga de {source}"
    return "Variables, tipos de datos y operaciones", """
- `print()` muestra información en pantalla.
- `str` representa texto; `int`, enteros; `float`, decimales; `bool`, verdadero o falso.
- Una asignación con `=` guarda o actualiza un valor.
- Los comentarios empiezan con `#` y explican el código.
- Los operadores aritméticos son `+`, `-`, `*` y `/`.
- `type()` permite consultar su tipo.

Ejemplo: `archivo = "reporte.csv"` guarda un nombre como texto.
""", [
        ex("Primer mensaje", f'Crea la variable `message` con el texto exacto "{phrase}". Luego muestra su contenido con `print()`.',
           "message = None  # TODO: escribe el texto\n# TODO: muestra el mensaje",
           f"message == {phrase!r} and type(message) is str",
           "El texto debe ir entre comillas."),
        ex("Registrar una carga", f"Guarda el nombre `{source}` en `dataset`, el número de filas {rows} en `row_count` y la duración {rate} en `duration`. Usa texto, entero y decimal respectivamente.",
           "dataset = None\nrow_count = None\nduration = None",
           f"(dataset, row_count, duration) == ({source!r}, {rows}, {rate!r}) and type(dataset) is str and type(row_count) is int and type(duration) is float",
           "No pongas comillas alrededor de los números."),
        ex("Actualizar registros", f"Una nueva carga tiene {extra} filas adicionales. Actualiza `total_rows` sumando las filas nuevas al valor inicial, sin escribir directamente el resultado.",
           f"total_rows = {rows}\n# TODO: actualiza total_rows",
           f"total_rows == {rows+extra} and type(total_rows) is int",
           "Puedes reasignar una variable usando su propio valor."),
        ex("Estado y tipos", f"Crea `is_loaded` con el booleano verdadero; luego guarda en `loaded_type` su tipo usando type().",
           "is_loaded = None\nloaded_type = None",
           "is_loaded is True and loaded_type is bool",
           "True no lleva comillas."),
        ex("Cálculo de procesamiento", f"Se procesan {rows} registros en {extra} segundos. Calcula los registros por segundo y guarda el resultado en `rows_per_second`.",
           f"records = {rows}\nseconds = {extra}\nrows_per_second = None",
           f"type(rows_per_second) is float and abs(rows_per_second - {rows/extra!r}) < 1e-9",
           "Usa el operador de división /."),
        ex("Calcular filas pendientes", "Calcula en projected el doble de records, y en pending_rows la diferencia entre projected y records. Añade un comentario que explique el cálculo.",
           f"records = {rows}\nprojected = None\npending_rows = None",
           f"projected == {2*rows} and pending_rows == {rows}", "Usa * y -, y empieza el comentario con #.")
    ]

def strings(r):
    source = r.choice(NAMES)
    code = r.randint(100,999)
    filename = f"{source}_{code}.txt"
    return "Strings: texto, reemplazo y minúsculas", """
- `lower()` transforma texto a minúsculas y `upper()` a mayúsculas.
- Usa comillas simples o dobles. Si el texto contiene un apóstrofo, las dobles son cómodas.
- `+` concatena strings y `*` repite un string.
- `replace()` sustituye un fragmento de texto por otro.
- Las comillas triples permiten guardar texto en varias líneas.
- El resultado de un método de texto puede guardarse en una variable.

Ejemplo: `"REPORTE".lower()` devuelve `"reporte"`.
""", [
        ex("Estandarizar un nombre", "Convierte el nombre de la fuente a minúsculas. Guarda el resultado en clean_source.",
           f"raw_source = {source.upper()!r}\nclean_source = None",
           f"clean_source == {source!r}", "Usa lower() sobre raw_source."),
        ex("Cambiar una extensión", "Cambia la extensión .txt por .csv y guarda el resultado en csv_file.",
           f"raw_file = {filename!r}\ncsv_file = None",
           f"csv_file == {filename[:-4]+'.csv'!r}", "Usa replace() sobre raw_file."),
        ex("Mensaje de seguimiento", "Crea report con exactamente tres líneas: Inicio, En proceso y Fin; sin líneas vacías adicionales.",
           "report = None",
           "report == 'Inicio\\nEn proceso\\nFin'", "Usa comillas triples o saltos de línea."),
        ex("Dos transformaciones", "Reemplaza el texto OLD por NEW en label y convierte el resultado a minúsculas en clean_label.",
           f"label = {f'OLD_{source.upper()}_{code}'!r}\nclean_label = None",
           f"clean_label == {f'new_{source}_{code}'!r}", "Combina replace() y lower()."),
        ex("Mayúsculas y concatenación", "Convierte el nombre de la fuente a mayúsculas y concatena el sufijo _PRD. Guarda el resultado en upper_label.",
           f"source = {source!r}\nupper_label = None",
           f"upper_label == {source.upper()+'_PRD'!r}", "Combina upper() con el operador +."),
        ex("Comillas y repetición", "Guarda el texto Data team's report en message y crea separator repitiendo el carácter - cuatro veces.",
           "message = None\nseparator = None",
           "message == \"Data team's report\" and separator == '----'", "Usa comillas dobles y el operador *.")
    ]

def lists(r):
    names=r.sample(NAMES,4)
    vals=r.sample(range(10,100),6)
    return "Listas, índices y slicing", """
- Las listas usan corchetes y almacenan elementos ordenados.
- La primera posición es 0; la última puede consultarse con -1.
- `lista[inicio:fin]` excluye la posición final.
- `lista[inicio:fin:paso]` permite seleccionar elementos a intervalos.

Ejemplo: `[2, 4, 6][1:]` devuelve `[4, 6]`.
""", [
        ex("Construir una lista", f"Crea sources con estos nombres en orden: {', '.join(names)}.",
           "sources = None", f"sources == {names!r}", "Usa corchetes y comillas para cada nombre."),
        ex("Registrar cantidades", f"Crea counts con los números {', '.join(map(str, vals))} en ese orden.",
           "counts = None", f"counts == {vals!r}", "Separa los enteros con comas."),
        ex("Consultar posiciones", "Guarda el segundo valor en second (un entero) y el último en last_item usando slicing (una lista de un elemento).",
           f"counts = {vals!r}\nsecond = None\nlast_item = None",
           f"second == {vals[1]} and last_item == {vals[-1:]!r}", "Usa [1] y un slice con posición negativa."),
        ex("Seleccionar elementos alternos", "Guarda en alternate los elementos de counts en las posiciones 0, 2 y 4.",
           f"counts = {vals!r}\nalternate = None",
           f"alternate == {vals[::2]!r}", "El tercer componente del slice indica el paso.")
    ]

def dictionaries(r):
    names=r.sample(NAMES,4)
    vals=r.sample(range(100,999),4)
    base=dict(zip(names[:3],vals[:3]))
    final={**base,names[3]:vals[3]}
    return "Diccionarios: claves y valores", """
- Un diccionario relaciona claves con valores.
- `d[clave]` consulta el valor de una clave.
- `d[clave] = valor` agrega una clave o actualiza su valor. Una clave repetida conserva el último valor.
- `keys()`, `values()` e `items()` permiten consultar su contenido.

Ejemplo: `{"archivo": "ventas.csv"}["archivo"]` devuelve `"ventas.csv"`.
""", [
        ex("Crear un diccionario", "Crea metrics con estas parejas fuente → filas: " + ", ".join(f"{k} → {v}" for k,v in base.items()) + ".",
           "metrics = None", f"metrics == {base!r} and type(metrics) is dict", "Usa llaves y dos puntos entre cada clave y valor."),
        ex("Agregar una nueva clave", f"Añade la fuente {names[3]} con {vals[3]} filas a registry.",
           f"registry = {base!r}\n# TODO: agrega la clave",
           f"registry == {final!r}", "Asigna un valor a una clave nueva."),
        ex("Consultar claves y valores", "Usa los métodos correspondientes y guarda las claves en source_names y los valores en source_counts.",
           f"registry = {base!r}\nsource_names = None\nsource_counts = None",
           f"list(source_names) == {list(base)!r} and list(source_counts) == {list(base.values())!r}",
           "Usa keys() y values()."),
        ex("Consultar parejas", "Obtén todas las parejas clave-valor del diccionario y guárdalas en source_items.",
           f"registry = {base!r}\nsource_items = None",
           f"list(source_items) == {list(base.items())!r}", "Usa items()."),
        ex("Acceder y actualizar una clave", f"Consulta el valor de {names[0]} en previous_count y actualiza esa misma clave, sumando 10 al valor anterior.",
           f"registry = {base!r}\nprevious_count = None",
           f"previous_count == {vals[0]} and registry == { {**base,names[0]:vals[0]+10}!r}", "Accede con corchetes, guarda el valor y después reasigna la clave.")
    ]

def tuples_sets(r):
    names=r.sample(NAMES,4)
    duplicates=[names[0],names[1],names[0],names[2],names[1]]
    pair=(r.choice(CITIES),r.randint(100,999))
    return "Tuplas, conjuntos y datos únicos", """
- Una tupla conserva elementos ordenados y no permite reemplazar sus posiciones.
- Un set almacena elementos únicos, sin orden definido ni índices.
- Una tupla sí permite consultar sus elementos mediante índices.
- `sorted()` devuelve una lista ordenada.

Ejemplo: `set([1, 1, 2])` contiene solo 1 y 2.
""", [
        ex("Par de identificación", f"Crea location_key como una tupla con {pair[0]} y {pair[1]}, en ese orden.",
           "location_key = None", f"location_key == {pair!r} and type(location_key) is tuple",
           "Los elementos de una tupla se separan con comas."),
        ex("Comprobar un tipo", "Guarda en conversion_type el tipo de la variable conversion usando type().",
           "conversion = (1, 1000)\nconversion_type = None",
           "conversion_type is tuple", "Aplica type() a conversion."),
        ex("Eliminar duplicados", "Convierte input_sources en un conjunto de nombres únicos llamado unique_sources.",
           f"input_sources = {duplicates!r}\nunique_sources = None",
           f"unique_sources == {set(duplicates)!r} and type(unique_sources) is set", "Usa set()."),
        ex("Ordenar elementos únicos", "Obtén una lista alfabética sin duplicados llamada ordered_sources.",
           f"repeated_sources = {duplicates!r}\nordered_sources = None",
           f"ordered_sources == {sorted(set(duplicates))!r}", "Combina set() y sorted()."),
        ex("Acceder a una tupla", "Guarda el segundo elemento de location en location_id sin cambiar la tupla original.",
           f"location = {pair!r}\nlocation_id = None",
           f"location_id == {pair[1]}", "El índice 1 corresponde al segundo elemento.")
    ]

def review(r):
    a=fundamentals(r)
    b=strings(r)
    c=lists(r)
    d=dictionaries(r)
    return "Repaso: variables, strings, listas y diccionarios", """
Vuelve a utilizar lo aprendido en los primeros días. Resuelve los ejercicios
sin consultar tus notebooks anteriores si puedes.
""",[a[2][2],b[2][3],c[2][2],d[2][1]]

def final_review(r):
    source=r.choice(NAMES)
    names=r.sample(NAMES,3)
    counts=r.sample(range(10,100),3)
    metrics=dict(zip(names,counts))
    return "Caso integrado: preparar un reporte de datos", """
Combina variables, operaciones, strings, listas, diccionarios, tuplas y sets.
No necesitas funciones propias, condicionales ni bucles para resolver estos retos.
""", [
        ex("Preparar nombre de archivo", "Convierte raw_name a minúsculas y sustituye .txt por .csv. Guarda el resultado en filename.",
           f"raw_name = {source.upper()+'.txt'!r}\nfilename = None",
           f"filename == {source+'.csv'!r}", "Encadena lower() y replace()."),
        ex("Muestra de registros", "Guarda las dos primeras cantidades en preview y la última cantidad en last_count (entero).",
           f"daily_counts = {counts!r}\npreview = None\nlast_count = None",
           f"preview == {counts[:2]!r} and last_count == {counts[-1]}", "Usa slicing e índices."),
        ex("Crear el catálogo", "Construye catalog con estas parejas fuente → filas: " + ", ".join(f"{k} → {v}" for k,v in metrics.items()) + ".",
           "catalog = None", f"catalog == {metrics!r}", "Usa un diccionario."),
        ex("Catálogo sin duplicados", "Convierte repeated en un set llamado unique y produce una lista alfabética llamada ordered.",
           f"repeated = {(names+names[:2])!r}\nunique = None\nordered = None",
           f"unique == {set(names)!r} and type(unique) is set and ordered == {sorted(names)!r}",
           "Puedes utilizar set() y sorted().")
    ]

def conditionals(r):
    limit=r.randint(100,300)
    actual=r.choice([limit-1,limit,limit+1])
    low=limit//2
    count=r.choice([low-1,low,limit,limit+1])
    return "Comparaciones y condicionales", """
- `==` comprueba igualdad; `!=`, desigualdad.
- `>`, `>=`, `<`, `<=` comparan valores.
- `if`, `elif`, `else` eligen una rama según la condición.
- El código dentro de cada rama debe tener sangría.

Ejemplo: si `temperature >= 30`, asigna una alerta; de lo contrario, un estado normal.
""", [
        ex("Comparar dos conteos", "Guarda en exact_match si source_count y target_count son iguales. Guarda en different si son distintos.",
           f"source_count = {limit}\ntarget_count = {actual}\nexact_match = None\ndifferent = None",
           f"exact_match is {limit==actual} and different is {limit!=actual}", "Usa == y !=; ambos resultados son booleanos."),
        ex("Validar un mínimo", "Usa if: si available alcanza o supera required asigna True a ready; de lo contrario quedará False.",
           f"available = {limit+5}\nrequired = {limit}\nready = False\n# TODO: if",
           "ready is True", "Comprueba si available es mayor o igual a required."),
        ex("Clasificar procesamiento", "Usa if/elif/else: status será 'COMPLETO' si count alcanza required; 'PARCIAL' si alcanza minimum pero no required; y 'PENDIENTE' en otro caso.",
           f"count = {count}\nrequired = {limit}\nminimum = {low}\nstatus = None",
           f"status == {('COMPLETO' if count>=limit else 'PARCIAL' if count>=low else 'PENDIENTE')!r}", "Comprueba primero el umbral más alto."),
        ex("Comparaciones adicionales", "Guarda si source_count es menor que target_count en smaller, si es menor o igual en at_most y si es mayor en greater.",
           f"source_count = {actual}\ntarget_count = {limit}\nsmaller = None\nat_most = None\ngreater = None",
           f"smaller is {actual<limit} and at_most is {actual<=limit} and greater is {actual>limit}", "Usa <, <= y >.")
    ]

def for_loops(r):
    names=r.sample(NAMES,4)
    n=r.randint(4,8)
    code=r.choice(["etl","csv","json","load"])
    vals=r.sample(range(2,20),4)
    return "For, range y recorrido de strings", """
- `for` recorre los elementos de una colección o los caracteres de un string.
- `range(inicio, fin)` excluye el límite final.
- Un acumulador guarda un resultado parcial, por ejemplo un contador.
- Para guardar resultados de un recorrido, `lista.append(valor)` agrega un elemento.

Ejemplo: `for number in range(1, 4): print(number)` muestra 1, 2 y 3.
""", [
        ex("Recorrer fuentes", "Recorre sources con for, imprime cada nombre y añádelo a visited, conservando el orden.",
           f"sources = {names!r}\nvisited = []\n# TODO: for",
           f"visited == {names!r} and type(visited) is list", "Dentro del bucle puedes usar print() y append()."),
        ex("Numerar lotes", f"Usa for y range() para guardar en batch_ids los enteros desde 1 hasta {n}, inclusive.",
           f"batch_ids = []\n# TODO: for y range",
           f"batch_ids == {list(range(1,n+1))!r}", "El límite final de range no se incluye."),
        ex("Recorrer caracteres", "Recorre file_code carácter por carácter e incorpora cada carácter a letters.",
           f"file_code = {code!r}\nletters = []\n# TODO: recorrer el string",
           f"letters == {list(code)!r}", "Los strings se pueden recorrer con for."),
        ex("Contar un total", "Usa un for para acumular todos los números de batches en total.",
           f"batches = {vals!r}\ntotal = 0\n# TODO: for",
           f"total == {sum(vals)}", "Suma cada elemento al acumulador.")
    ]

def conditional_for(r):
    names=r.sample(NAMES,4)
    high=r.randint(100,200)
    low=high//2
    vals=[low-1,low,high-1,high,high+10]
    r.shuffle(vals)
    levels=["ALTO" if v>=high else "MEDIO" if v>=low else "BAJO" for v in vals]
    metrics=dict(zip(names,r.sample(range(2,40),4)))
    factor=r.choice([2,3,4])
    return "For con listas, diccionarios y condiciones", """
- Puedes insertar `if/elif/else` dentro de un bucle `for`.
- `for key, value in data.items()` recorre simultáneamente claves y valores.
- Una lista o diccionario permite conservar el resultado de cada iteración.

Ejemplo: para cada archivo, clasifica su tamaño y guarda su estado.
""", [
        ex("Clasificar cada lote", "Recorre counts. Guarda en levels 'ALTO' para los valores mayores o iguales a high, 'MEDIO' para los que alcanzan low pero no high, y 'BAJO' para el resto. Conserva el orden.",
           f"counts = {vals!r}\nhigh = {high}\nlow = {low}\nlevels = []",
           f"levels == {levels!r}", "Combina for, if/elif/else y append()."),
        ex("Recorrer pares", "Usa .items() y un for para guardar todas las parejas (nombre, cantidad) en records como tuplas.",
           f"metrics = {metrics!r}\nrecords = []",
           f"records == {list(metrics.items())!r}", "Desempaqueta dos variables en el for."),
        ex("Escalar estimaciones", "Recorre metrics.items() y multiplica cada cantidad por factor. Guarda las parejas en scaled como diccionario.",
           f"metrics = {metrics!r}\nfactor = {factor}\nscaled = {{}}",
           f"scaled == { {k:v*factor for k,v in metrics.items()}!r}", "Dentro del bucle asigna el nuevo valor a la misma clave."),
        ex("Filtrar lotes", "Con for e if añade a valid_counts solo los conteos que alcanzan low.",
           f"counts = {vals!r}\nlow = {low}\nvalid_counts = []",
           f"valid_counts == {[v for v in vals if v>=low]!r}", "Si el valor alcanza el mínimo, añádelo.")
    ]

def while_loops(r):
    n=r.randint(4,8)
    stop=r.randint(2,n-1)
    return "While, contadores, break y finalización", """
- `while` repite el bloque mientras su condición sea verdadera.
- Modifica el contador para que la condición llegue a ser falsa.
- `break` finaliza un bucle antes de que termine su condición.
- Si el código no se detiene, pulsa **Interrumpir kernel** en Jupyter o Ctrl+C en una terminal.

Ejemplo: empieza en 0 e incrementa un contador hasta alcanzar 3.
""", [
        ex("Procesar registros", "Escribe un while que incremente processed de uno en uno hasta alcanzar target.",
           f"target = {n}\nprocessed = 0\n# TODO: while",
           f"processed == {n}", "La condición debe dejar de cumplirse al alcanzar target."),
        ex("Cuenta regresiva", "Usa while para guardar en countdown los números desde remaining hasta 1 y dejar remaining en 0.",
           f"remaining = {n}\ncountdown = []\n# TODO: while",
           f"remaining == 0 and countdown == {list(range(n,0,-1))!r}", "Añade el número actual, luego réstale uno."),
        ex("Detener al detectar un evento", "Recorre los intentos con while. Añade cada intento a seen, incrementando attempt desde 0, y termina con break cuando attempt llegue a stop_at.",
           f"max_attempts = {n}\nstop_at = {stop}\nattempt = 0\nseen = []\n# TODO: while y break",
           f"attempt == {stop} and seen == {list(range(1,stop+1))!r}", "Comprueba el evento después de incrementar y guardar el intento."),
        ex("Reconocer formas de detención", "Asigna a stop_keyword la palabra reservada de Python que interrumpe un bucle y a terminal_shortcut el texto 'Ctrl+C' si es el atajo correcto para interrumpir Python en una terminal.",
           "stop_keyword = None\nterminal_shortcut = None",
           "stop_keyword == 'break' and terminal_shortcut == 'Ctrl+C'", "Una es una instrucción de código y la otra una acción en la terminal.")
    ]

def conditional_while(r):
    n=r.randint(6,9)
    mid=n//2
    batch_sizes=r.sample(range(1,15),n)
    idx=r.randint(2,n-2)
    events=["OK"]*n
    events[idx]="ERROR"
    states=["INICIO" if i<mid else "EN PROCESO" if i<n else "FINALIZADO" for i in range(1,n+1)]
    return "While con condiciones y estados", """
- Dentro de `while` puedes decidir entre varias ramas con `if/elif/else`.
- Cambia el contador en cada iteración y revisa los límites.
- `len(lista)` devuelve la cantidad de elementos de una lista.
- `break` es útil al detectar errores antes de llegar al final.

Recuerda interrumpir el kernel si accidentalmente creas un bucle infinito.
""", [
        ex("Registrar progreso", "Incrementa checked desde 0 hasta target con while. En cada paso guarda 'INICIO' si checked es menor que midpoint, 'EN PROCESO' si es menor que target, y 'FINALIZADO' al alcanzar target.",
           f"target = {n}\nmidpoint = {mid}\nchecked = 0\nstatuses = []\n# TODO: while + if",
           f"checked == {n} and statuses == {states!r}", "Incrementa antes de clasificar; usa if/elif/else."),
        ex("Interrumpir ante un error", "Recorre events usando while e index. Incluye cada evento en seen y detén el bucle con break inmediatamente después de incluir 'ERROR'.",
           f"events = {events!r}\nindex = 0\nseen = []\n# TODO: while y break",
           f"seen == {events[:idx+1]!r}", "Accede a events[index] y aumenta index al continuar."),
        ex("Acumular lotes con while", "Recorre todas las posiciones de batch_sizes con while; acumula sus valores en total, e incrementa index hasta len(batch_sizes).",
           f"batch_sizes = {batch_sizes!r}\nindex = 0\ntotal = 0",
           f"index == {n} and total == {sum(batch_sizes)}", "Si index es válido, suma batch_sizes[index] y aumenta index."),
        ex("Contar lotes grandes", f"Con while, recorre batch_sizes y aumenta large_count solo cuando el tamaño sea mayor o igual a 7. Recorre todos los lotes.",
           f"batch_sizes = {batch_sizes!r}\nindex = 0\nlarge_count = 0",
           f"index == {n} and large_count == {sum(v>=7 for v in batch_sizes)}", "El índice cambia siempre; el contador de grandes solo si se cumple la condición.")
    ]

def workflow_logic(r):
    names=r.sample(NAMES,4)
    required=dict(zip(names,r.sample(range(50,100),4)))
    available={names[0]:required[names[0]]-1,names[1]:required[names[1]],names[2]:required[names[2]]+3}
    expected=[k for k,v in required.items() if k not in available or v>available[k]]
    return "Operadores lógicos, pertenencia y append", """
- `in` y `not in` comprueban si un elemento está presente o ausente.
- `and` exige las dos condiciones y `or` admite cualquiera de ellas.
- `+=` y `-=` actualizan contadores.
- `append()` agrega un elemento a una lista existente.

Ejemplo: antes de consultar una clave que puede faltar, comprueba su pertenencia al diccionario.
""", [
        ex("Detectar una fuente", "Comprueba con in si known_source está en available y con not in si missing_source está ausente. Guarda los booleanos en exists e is_missing.",
           f"available = {available!r}\nknown_source = {names[0]!r}\nmissing_source = {names[3]!r}\nexists = None\nis_missing = None",
           "exists is True and is_missing is True", "Al usar in con un diccionario se consultan sus claves."),
        ex("Combinar condiciones", "Calcula can_publish si loaded y validated son verdaderos. Calcula needs_attention si failed o delayed es verdadero.",
           "loaded = True\nvalidated = False\nfailed = False\ndelayed = True\ncan_publish = None\nneeds_attention = None",
           "can_publish is False and needs_attention is True", "Utiliza and para exigir ambas; or para aceptar cualquiera."),
        ex("Crear lista de pendientes", "Recorre required.items(). Usa not in y or para añadir a pending las fuentes que no existen en available o cuya disponibilidad es insuficiente.",
           f"required = {required!r}\navailable = {available!r}\npending = []",
           f"pending == {expected!r}", "Comprueba si la clave falta antes de consultar el valor de available."),
        ex("Contar y descontar pendientes", "Recorre pending con for: aumenta count en 1 y disminuye remaining en 1 por cada elemento, usando += y -=.",
           f"pending = {expected!r}\ncount = 0\nremaining = {len(expected)}",
           f"count == {len(expected)} and remaining == 0", "Actualiza ambas variables dentro del bucle.")
    ]

def final_project(r):
    names=r.sample(NAMES,4)
    base=dict(zip(names,r.sample([20,24,28,32,36,40,44,48],4)))
    original=r.choice([2,4])
    new=original*r.choice([2,3])+original//2
    factor=new/original
    needed={k:v*factor for k,v in base.items()}
    capacity={names[0]:needed[names[0]]-1,names[1]:needed[names[1]],names[2]:needed[names[2]]+10}
    gaps=[k for k,v in needed.items() if k not in capacity or v>capacity[k]]
    data=f"base_rows = {base!r}\ncapacity = {capacity!r}\noriginal_batches = {original}\nnew_batches = {new}\n"
    return "Proyecto: planificador de capacidad para cargas de datos", """
Un proceso ingiere un conjunto de fuentes y debe aumentar su volumen de trabajo.
Tu misión es estimar la capacidad nueva, identificar fuentes que no pueden procesarse
y generar un resumen de pendientes.

Todos los registros son ficticios. Los ejercicios usan instrucciones y datos originales.
Cada etapa incluye sus propios datos iniciales para que puedas practicar por separado.
""", [
        ex("Calcular factor de crecimiento", "Divide new_batches entre original_batches. Guarda el factor en scale_factor.",
           data+"scale_factor = None",
           f"scale_factor == {factor!r} and type(scale_factor) is float", "Usa / para calcular el factor."),
        ex("Crear la estimación", "Calcula scale_factor y recorre base_rows.items() para llenar forecast con las cantidades de cada fuente multiplicadas por el factor.",
           data+"scale_factor = None\nforecast = {}",
           f"forecast == {needed!r} and scale_factor == {factor!r}", "Calcula el factor antes del bucle y asigna cada valor al diccionario."),
        ex("Detectar las fuentes pendientes", "Con un for sobre forecast.items(), añade a pending todas las fuentes ausentes de capacity o con capacidad menor a lo estimado.",
           f"forecast = {needed!r}\ncapacity = {capacity!r}\npending = []",
           f"pending == {gaps!r}", "Combina not in y or antes de acceder a una clave."),
        ex("Contar pendientes", "Recorre pending para contar cada fuente pendiente en pending_count. Después guarda en total_ready cuántas de las fuentes del catálogo no están pendientes.",
           f"pending = {gaps!r}\ntotal_sources = {len(names)}\npending_count = 0\ntotal_ready = None",
           f"pending_count == {len(gaps)} and total_ready == {len(names)-len(gaps)}", "Cuenta con +=; resta el número de pendientes del total."),
        ex("Resolver el proyecto completo", "Desde los datos originales, calcula el factor, construye forecast, determina pending y cuenta los pendientes en pending_count. Imprime el resumen.",
           data+"scale_factor = None\nforecast = {}\npending = []\npending_count = 0",
           f"scale_factor == {factor!r} and forecast == {needed!r} and pending == {gaps!r} and pending_count == {len(gaps)}", "Integra las etapas anteriores; no necesitas funciones propias ni librerías externas.")
    ]

TOPICS=[fundamentals,strings,lists,dictionaries,tuples_sets,review,conditionals,for_loops,conditional_for,while_loops,conditional_while,workflow_logic,final_review,final_project]

def cell(kind, source, tag=None):
    obj={"cell_type":kind,"id":uuid.uuid4().hex[:12],"metadata":{},
         "source":source.splitlines(keepends=True)}
    if tag:
        obj["metadata"]["tags"]=[tag]
    if kind=="code":
        obj.update(execution_count=None,outputs=[])
    return obj

SETUP="""results = {}

def check(number, condition, hint):
    try:
        assert condition(), "Revisa el resultado o el tipo de dato."
    except Exception as error:
        results[number] = False
        print(f"❌ Ejercicio {number}: {error}")
        print(f"Pista: {hint}")
    else:
        results[number] = True
        print(f"✅ Ejercicio {number}: correcto.")
"""

def build_notebook(number, day):
    rng=random.Random(f"{day.isoformat()}-{number}")
    topic, theory, exercises=TOPICS[(number-1)%len(TOPICS)](rng)
    cells=[cell("markdown",f"# Python Daily Practice — Día {number:03d}\n\n**Fecha:** {day.isoformat()}  \n**Tema:** {topic}\n\nCompleta los {len(exercises)} ejercicios. Dedica unos 15–25 minutos.\n\nEjecuta primero la configuración. Después resuelve cada celda TODO y ejecuta su verificación. No necesitas editar las verificaciones."),
           cell("markdown","## Recordatorio de conceptos\n"+theory),
           cell("code",SETUP,"setup")]
    for i,e in enumerate(exercises,1):
        cells.extend([
            cell("markdown",f"## Ejercicio {i} — {e['title']}\n\n{e['instruction']}"),
            cell("code",e["starter"],"exercise"),
            cell("code",f"check({i}, lambda: ({e['condition']}), {e['hint']!r})","check")
        ])
    cells.append(cell("markdown","## Resultado de la sesión\nEjecuta esta celda para conocer tu progreso."))
    cells.append(cell("code",f"completed = sum(results.get(i, False) for i in range(1, {len(exercises)+1}))\nprint(f'Correctos: {{completed}}/{len(exercises)}')\nprint(f'Progreso: {{completed/{len(exercises)}:.0%}}')\nif completed == {len(exercises)}:\n    print('¡Sesión completada! Guarda tus cambios.')","summary"))
    return {"cells":cells,"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},
        "language_info":{"name":"python","file_extension":".py","mimetype":"text/x-python","pygments_lexer":"ipython3"},
        "daily_practice":{"day":number,"date":day.isoformat(),"topic":topic}},
        "nbformat":4,"nbformat_minor":5}

def generate(output, day):
    output.mkdir(parents=True,exist_ok=True)
    existing=[]
    for path in output.glob("dia_*.ipynb"):
        match=PATTERN.fullmatch(path.name)
        if match:
            if match[2]==day.isoformat():
                print(f"Ya existe: {path.name}. No se sobrescribe.")
                return path,False
            existing.append(int(match[1]))
    number=max(existing,default=0)+1
    path=output/f"dia_{number:03d}_{day.isoformat()}.ipynb"
    with path.open("x",encoding="utf-8") as f:
        json.dump(build_notebook(number,day),f,ensure_ascii=False,indent=1)
        f.write("\n")
    print(f"Creado: {path}")
    return path,True

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date",type=date.fromisoformat,help="Fecha ISO YYYY-MM-DD; por defecto, hoy en Colombia")
    parser.add_argument("--output-dir",type=Path,default=ROOT/"notebooks")
    args=parser.parse_args()
    generate(args.output_dir,args.date or datetime.now(timezone(timedelta(hours=-5))).date())

if __name__=="__main__":
    main()
