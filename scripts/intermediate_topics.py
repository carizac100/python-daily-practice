"""Temas originales del nivel intermedio de Python Daily Practice."""

from textwrap import dedent


def exercise(title, instruction, starter, condition, hint):
    return {
        "title": title,
        "instruction": instruction,
        "starter": dedent(starter).strip(),
        "condition": condition,
        "hint": hint,
    }


def lesson(title, theory, items):
    """Los dos últimos retos de cada sesión entrenan refactorización y lógica."""
    assert len(items) == 6
    items[-2]["title"] = "Código limpio — " + items[-2]["title"]
    items[-2]["instruction"] += (
        "\n\n**Autorrevisión:** prioriza nombres descriptivos y una sola "
        "responsabilidad por función. Evita repetir cálculos y escribir resultados a mano."
    )
    items[-1]["title"] = "Lógica — " + items[-1]["title"]
    items[-1]["instruction"] += (
        "\n\n**Antes de programar:** anota las entradas, los pasos, el resultado "
        "esperado y al menos un caso límite. No copies valores esperados de la verificación."
    )
    return title, dedent(theory).strip(), items


def builtins(r):
    rows = r.sample(range(10, 90), 5)
    times = [r.randint(10, 40) / 3 for _ in range(5)]
    sources = r.sample(["clientes", "ventas", "pagos", "pedidos", "productos"], 4)
    return lesson("Funciones incorporadas: métricas y orden", """
    - min() y max() encuentran los extremos de una colección no vacía.
    - sum() suma cantidades; len() cuenta elementos (o caracteres, incluidos espacios).
    - round(valor, decimales) redondea un número; no es un formato de impresión.
    - sorted() devuelve una lista nueva ordenada; no modifica el original.
    - Un acumulador manual es útil para entender el algoritmo, pero una función incorporada suele ser más clara.

    Ejemplo: sum([3, 8, 4]) devuelve 15.
    """, [
        exercise("Extremos de una ingestión", "Calcula minimum_rows y maximum_rows usando las funciones incorporadas.",
                 f"batch_rows = {rows!r}\nminimum_rows = None\nmaximum_rows = None",
                 f"(minimum_rows, maximum_rows) == ({min(rows)}, {max(rows)})",
                 "¿Qué funciones devuelven el valor menor y el mayor?"),
        exercise("Medir tiempos", "Calcula total_seconds y average_seconds, la segunda redondeada a 2 decimales. Usa sum, len y round.",
                 f"latencies = {times!r}\ntotal_seconds = None\naverage_seconds = None",
                 f"abs(total_seconds - {sum(times)!r}) < 1e-9 and average_seconds == {round(sum(times)/len(times),2)!r}",
                 "Primero suma, luego divide entre la cantidad de mediciones."),
        exercise("Ordenar un catálogo", "Guarda los nombres ordenados en ordered_sources y los conteos ordenados en ordered_rows, sin cambiar las listas originales.",
                 f"source_names = {sources!r}\nsource_rows = {rows!r}\nordered_sources = None\nordered_rows = None",
                 f"ordered_sources == {sorted(sources)!r} and ordered_rows == {sorted(rows)!r} and source_names == {sources!r} and source_rows == {rows!r}",
                 "sorted() crea una lista nueva."),
        exercise("Longitud de identificadores", "Mide el texto y su cantidad de palabras separadas por espacios. Guarda character_count y word_count; str.split() separa palabras.",
                 f"job_label = {'Carga de '+sources[0]!r}\ncharacter_count = None\nword_count = None",
                 f"character_count == {len('Carga de '+sources[0])} and word_count == 3",
                 "len() se puede aplicar a un string o a la lista de palabras."),
        exercise("Reemplazar un acumulador", "Refactoriza el cálculo manual de x usando sum(). Guarda el total en total_rows y evita el bucle innecesario.",
                 f"counts = {rows!r}\nx = 0\nfor item in counts:\n    x += item\nprint(x)",
                 f"total_rows == {sum(rows)}",
                 "sum(counts) reemplaza el acumulador completo."),
        exercise("Evaluar un umbral de rendimiento", "Ordena las mediciones, toma las dos más lentas (las dos mayores), calcula su promedio redondeado a 2 decimales en slow_average y determina needs_review si alcanza o supera limit_seconds.",
                 f"latencies = {times!r}\nlimit_seconds = 10\nslow_average = None\nneeds_review = None",
                 f"slow_average == {round(sum(sorted(times)[-2:])/2,2)!r} and needs_review is {round(sum(sorted(times)[-2:])/2,2)>=10}",
                 "Ordena, selecciona con slicing y usa el promedio redondeado para la comparación."),
    ])


def os_modules(r):
    dataset = r.choice(["ventas", "clientes", "pedidos", "pagos"])
    return lesson("Módulos: os, documentación y directorios", """
    - import permite utilizar código reutilizable de un módulo.
    - help(objeto) muestra documentación; para evitar salidas largas, consulta una función específica.
    - os.getcwd() obtiene el directorio actual; os.chdir(ruta) lo cambia para todo el proceso.
    - os.environ es un atributo tipo diccionario de variables del entorno. Nunca imprimas todo su contenido ni guardes credenciales en Git.
    - os.path.join() construye rutas portables.
    - Las prácticas que cambian de directorio usan una carpeta temporal y restauran el directorio original. Los bloques with/try/finally del andamio ya están preparados.
    """, [
        exercise("Importar y localizar el directorio", "Importa os y guarda el directorio actual en work_dir. Guarda el tipo del módulo en module_type.",
                 "# TODO: importar os\nwork_dir = None\nmodule_type = None",
                 "work_dir == __import__('os').getcwd() and module_type == type(__import__('os'))",
                 "Usa os.getcwd() y type(os)."),
        exercise("Consultar documentación", "Llama a help(os.getcwd). Guarda la documentación breve disponible en os.getcwd.__doc__ en cwd_doc.",
                 "import os\ncwd_doc = None\n# TODO: consultar help",
                 "cwd_doc == os.getcwd.__doc__ and isinstance(cwd_doc, str)",
                 "help() muestra información; __doc__ es un atributo, no es una llamada."),
        exercise("Configuración sin exponer secretos", "Usa os.environ.get para guardar en practice_mode el valor de la clave de práctica; si no existe, usa 'local'. Guarda en has_explicit_mode si la clave existe. No imprimas variables del entorno.",
                 "import os\nmode_key = 'PYTHON_DAILY_PRACTICE_MODE'\npractice_mode = None\nhas_explicit_mode = None",
                 "practice_mode == os.environ.get(mode_key, 'local') and has_explicit_mode is (mode_key in os.environ)",
                 "get admite un valor alternativo; in comprueba pertenencia."),
        exercise("Cambiar de carpeta de forma segura", "Completa el bloque de práctica cambiando el directorio a sandbox_dir y guardando el directorio actual como temporary_work_dir. Conserva finally y el resto del andamio.",
                 "import os\nfrom tempfile import TemporaryDirectory\noriginal_dir = os.getcwd()\nwith TemporaryDirectory() as sandbox_dir:\n    try:\n        # TODO: cambia de carpeta y consulta la ruta\n        temporary_work_dir = None\n    finally:\n        os.chdir(original_dir)",
                 "temporary_work_dir == os.path.realpath(sandbox_dir) and os.getcwd() == original_dir",
                 "Usa os.chdir(sandbox_dir) y después os.getcwd(), dentro de try."),
        exercise("Rutas portables", "Refactoriza la construcción de ruta usando os.path.join(). Guarda en output_path una ruta formada por base_dir, 'stage' y filename. No crees ni borres archivos.",
                 f"import os\nbase_dir = os.getcwd()\nfilename = {dataset+'.csv'!r}\nprint(base_dir + '/stage/' + filename)",
                 "output_path == os.path.join(base_dir, 'stage', filename)",
                 "No necesitas concatenar separadores manualmente."),
        exercise("Validar una carpeta temporal", "Dentro de una carpeta temporal, construye una ruta a incoming.csv que todavía no existe. Guarda folder_exists y file_exists comprobando el directorio y el archivo. No crees incoming.csv ni modifiques archivos reales.",
                 "import os\nfrom tempfile import TemporaryDirectory\nwith TemporaryDirectory() as incoming_dir:\n    candidate = None\n    folder_exists = None\n    file_exists = None",
                 "candidate == os.path.join(incoming_dir, 'incoming.csv') and folder_exists is True and file_exists is False",
                 "os.path.isdir() y os.path.isfile() comprueban tipos de rutas."),
    ])


def string_modules(r):
    suffix = r.randint(10,99)
    input_ids = [f"ab{suffix}", "AB-20", "xyz", "a1_2", "v123"]
    return lesson("Módulo string: validación de caracteres", """
    - string.ascii_lowercase contiene las letras a-z del alfabeto ASCII; no incluye ñ ni tildes.
    - string.digits contiene los dígitos del 0 al 9; string.punctuation contiene signos ASCII.
    - Son atributos: se consultan sin paréntesis.
    - Se puede recorrer cada carácter con for y comprobar su pertenencia con in.
    - En estas prácticas las reglas son de identificadores técnicos ficticios, no reglas de seguridad para contraseñas reales.
    """, [
        exercise("Conjuntos de caracteres", "Importa string y guarda ascii_letters, digit_chars y punctuation_chars usando los atributos ascii_lowercase, digits y punctuation.",
                 "# TODO: importar string\nascii_letters = None\ndigit_chars = None\npunctuation_chars = None",
                 "ascii_letters == __import__('string').ascii_lowercase and digit_chars == __import__('string').digits and punctuation_chars == __import__('string').punctuation",
                 "Son atributos del módulo; no uses ()."),
        exercise("Separar dígitos y letras", "Recorre raw_id. Guarda en digit_count el número de dígitos y en lowercase_count el número de letras minúsculas ASCII.",
                 f"import string\nraw_id = {'run-'+str(suffix)+'X'!r}\ndigit_count = 0\nlowercase_count = 0",
                 "digit_count == 2 and lowercase_count == 3",
                 "Usa for e in para clasificar cada carácter."),
        exercise("Eliminar puntuación", "Construye clean_id a partir de raw_id eliminando los caracteres de string.punctuation. Conserva el resto y su orden.",
                 f"import string\nraw_id = {'load@'+str(suffix)+'#OK'!r}\nclean_id = ''",
                 f"clean_id == {'load'+str(suffix)+'OK'!r}",
                 "Agrega a clean_id únicamente caracteres no incluidos en punctuation."),
        exercise("Detectar un formato", "El código debe tener exactamente dos letras ASCII minúsculas seguidas de dos dígitos. Guarda valid_format como un booleano.",
                 f"import string\njob_code = {'ab'+str(suffix)!r}\nvalid_format = None",
                 "valid_format is True",
                 "Comprueba las cuatro posiciones y la longitud."),
        exercise("Nombrar caracteres permitidos", "Refactoriza el código usando allowed_chars para las letras minúsculas ASCII más los dígitos. Guarda solo los caracteres válidos en normalized_id, después de convertir raw_id a minúsculas.",
                 f"import string\nraw_id = {'Batch-'+str(suffix)+'!'!r}\nx = ''\nfor c in raw_id.lower():\n    if c in string.ascii_lowercase + string.digits:\n        x += c\nprint(x)",
                 f"allowed_chars == string.ascii_lowercase + string.digits and normalized_id == {'batch'+str(suffix)!r}",
                 "Calcula allowed_chars una vez, antes del bucle."),
        exercise("Auditar identificadores", "Guarda en valid_ids los códigos de cuatro caracteres que empiezan con dos letras ASCII minúsculas y terminan con dos dígitos. Usa for e if. Los códigos de longitud incorrecta no deben producir error.",
                 f"import string\nraw_ids = {input_ids!r}\nvalid_ids = []",
                 f"valid_ids == {[input_ids[0]]!r}",
                 "Comprueba la longitud antes de acceder a las posiciones."),
    ])


def pandas_frames(r):
    data = {"source": ["orders", "customers", "payments", "products", "events", "logs"],
            "rows": r.sample(range(100,900),6)}
    return lesson("Paquetes y pandas: crear DataFrames", """
    - pip instala paquetes, por ejemplo python -m pip install pandas en tu entorno .venv.
    - Un módulo puede ser propio o externo; un paquete organiza módulos y puede requerir instalación.
    - import pandas as pd es el alias habitual.
    - pd.DataFrame(diccionario) crea una tabla. len(df) cuenta filas; df.shape indica (filas, columnas).
    - df.head(n) devuelve una vista inicial de n filas; df.info() imprime un resumen, devuelve None.
    - Antes de comenzar, instala las dependencias del proyecto si no tienes pandas. No instales nada dentro del notebook.
    """, [
        exercise("Importar un paquete", "Importa pandas con alias pd y guarda su nombre de módulo en package_name.",
                 "package_name = None", "package_name == 'pandas' and pd.__name__ == 'pandas'",
                 "Usa import pandas as pd y el atributo __name__."),
        exercise("Crear una tabla de ingestiones", "Crea load_df como DataFrame a partir de load_data. No cambies los nombres ni el orden de las columnas.",
                 f"import pandas as pd\nload_data = {data!r}\nload_df = None",
                 f"isinstance(load_df, pd.DataFrame) and load_df.equals(pd.DataFrame({data!r}))",
                 "Utiliza pd.DataFrame(load_data)."),
        exercise("Obtener una muestra", "Guarda las tres primeras filas de load_df en preview_df usando head(3).",
                 f"import pandas as pd\nload_df = pd.DataFrame({data!r})\npreview_df = None",
                 f"preview_df.equals(pd.DataFrame({data!r}).head(3))",
                 "head es un método del DataFrame."),
        exercise("Distinguir filas y columnas", "Guarda row_count y column_count. Obtén column_names como lista con los nombres de columnas. Consulta load_df.info() sin rodearlo con print().",
                 f"import pandas as pd\nload_df = pd.DataFrame({data!r})\nrow_count = None\ncolumn_count = None\ncolumn_names = None",
                 "row_count == 6 and column_count == 2 and column_names == ['source', 'rows']",
                 "shape devuelve una tupla y columns contiene las etiquetas."),
        exercise("Evitar crear una tabla dos veces", "Refactoriza usando load_df una sola vez, y guarda preview_df y row_count a partir de ella.",
                 f"import pandas as pd\nload_data = {data!r}\nprint(pd.DataFrame(load_data).head(2))\nprint(len(pd.DataFrame(load_data)))",
                 f"load_df.equals(pd.DataFrame({data!r})) and preview_df.equals(load_df.head(2)) and row_count == 6",
                 "Construye la tabla una sola vez y reutiliza la variable."),
        exercise("Verificar filas recibidas", "El manifiesto esperaba expected_rows filas. Calcula actual_rows, missing_rows (diferencia no negativa) y load_complete si la tabla tiene exactamente la cantidad esperada. Usa len sobre el DataFrame, no cuentes la muestra.",
                 f"import pandas as pd\nload_df = pd.DataFrame({data!r})\nexpected_rows = 8\nactual_rows = None\nmissing_rows = None\nload_complete = None",
                 "actual_rows == 6 and missing_rows == 2 and load_complete is False",
                 "Usa max(0, ...) para impedir faltantes negativos."),
    ])


def pandas_csv(r):
    counts = r.sample(range(10,70),4)
    csv = "batch,rows\n" + "\n".join(f"{i},{n}" for i,n in enumerate(counts,1)) + "\n"
    setup = f"import pandas as pd\nfrom io import StringIO\ncsv_text = {csv!r}\n"
    return lesson("Pandas: leer e inspeccionar archivos CSV", """
    - pd.read_csv(ruta) lee CSV y devuelve un DataFrame.
    - Los ejercicios crean ejemplos locales en carpetas temporales o usan StringIO (un archivo de texto en memoria). No necesitan descargar archivos.
    - head(n) limita solo la muestra, no los cálculos sobre la tabla completa.
    - info() describe columnas, tipos y valores no nulos. No lo envuelvas en print(), pues retorna None.
    - df["columna"] accede a una columna. isna() detecta valores faltantes, sum() los cuenta.
    """, [
        exercise("Leer un archivo real de práctica", "El andamio crea un CSV temporal. Dentro del bloque with, lee csv_path con pd.read_csv y guarda el DataFrame como file_df.",
                 f"import pandas as pd\nfrom pathlib import Path\nfrom tempfile import TemporaryDirectory\nwith TemporaryDirectory() as temp_dir:\n    csv_path = Path(temp_dir) / 'batches.csv'\n    csv_path.write_text({csv!r}, encoding='utf-8')\n    file_df = None",
                 f"file_df['rows'].tolist() == {counts!r} and file_df['batch'].tolist() == [1,2,3,4]",
                 "Lee csv_path antes de que termine el bloque with."),
        exercise("Inspeccionar estructura", "Lee csv_text con pd.read_csv(StringIO(csv_text)); guarda csv_df y ejecuta csv_df.info(). Guarda info_result con el retorno de info(); así descubrirás la diferencia entre imprimir y retornar.",
                 setup+"csv_df = None\ninfo_result = 'pendiente'",
                 f"csv_df['rows'].tolist() == {counts!r} and info_result is None",
                 "info() imprime por sí mismo."),
        exercise("Mostrar sin limitar la métrica", "Guarda preview con las dos primeras filas y total_loaded con la suma de la columna rows de toda la tabla.",
                 setup+"df = pd.read_csv(StringIO(csv_text))\npreview = None\ntotal_loaded = None",
                 f"preview.equals(df.head(2)) and total_loaded == {sum(counts)}",
                 "La muestra no debe ser la entrada del cálculo global."),
        exercise("Identificar valores faltantes", "En el CSV falta el conteo del lote 2. Obtén missing_counts con isna().sum() sobre la columna rows, y number_of_batches con len(df).",
                 "import pandas as pd\nfrom io import StringIO\ndf = pd.read_csv(StringIO('batch,rows\\n1,10\\n2,\\n3,25\\n'))\nmissing_counts = None\nnumber_of_batches = None",
                 "missing_counts == 1 and number_of_batches == 3",
                 "isna() devuelve True para un valor faltante."),
        exercise("Leer una sola vez", "Refactoriza estas lecturas repetidas guardando el DataFrame en batch_df. Define first_rows y total_loaded reutilizando esa variable.",
                 setup+"print(pd.read_csv(StringIO(csv_text)).head(2))\nprint(pd.read_csv(StringIO(csv_text))['rows'].sum())",
                 f"batch_df['rows'].tolist() == {counts!r} and first_rows.equals(batch_df.head(2)) and total_loaded == {sum(counts)}",
                 "Una lectura, dos operaciones."),
        exercise("Conciliar esquema y volumen", "Lee el CSV. Guarda has_required_columns si existen batch y rows; actual_total con todas las filas cargadas (suma de rows) y can_publish si tiene las columnas y actual_total coincide con expected_total.",
                 setup+f"expected_total = {sum(counts)+1}\nhas_required_columns = None\nactual_total = None\ncan_publish = None",
                 f"has_required_columns is True and actual_total == {sum(counts)} and can_publish == False",
                 "Comprueba pertenencia en df.columns y compara la suma."),
    ])


def custom_functions(r):
    values = r.sample(range(20,100),4)
    return lesson("Funciones propias: def, parámetros y return", """
    - def nombre(parametro): define una función. Su cuerpo lleva sangría.
    - Un parámetro es una variable de la definición; un argumento es el valor que se pasa al llamar.
    - return entrega un valor al código que llamó a la función; print solo muestra información.
    - Las funciones deben operar con sus parámetros, no depender innecesariamente de variables globales.
    - La corrección prueba varias entradas para comprobar que el código sea reutilizable.
    """, [
        exercise("Convertir segundos a minutos", "Define to_minutes(seconds) y devuelve los minutos (decimal).",
                 "def to_minutes(seconds):\n    pass",
                 "to_minutes(120) == 2 and to_minutes(90) == 1.5 and to_minutes(0) == 0",
                 "Divide el parámetro por 60 y usa return."),
        exercise("Normalizar nombres de columnas", "Define normalize_column(raw_name): elimina espacios de los extremos con strip(), pasa a minúsculas y reemplaza los espacios interiores por '_'.",
                 "def normalize_column(raw_name):\n    pass",
                 "normalize_column('  Order ID ') == 'order_id' and normalize_column('ROW COUNT') == 'row_count'",
                 "Aplica métodos al parámetro, no a un texto fijo."),
        exercise("Calcular el promedio", "Define mean_rows(values) para una lista no vacía y guarda en daily_average el promedio de batches, redondeado dentro de la función a 2 decimales.",
                 f"batches = {values!r}\ndef mean_rows(values):\n    pass\ndaily_average = None",
                 f"daily_average == {round(sum(values)/len(values),2)} and mean_rows([1,2,2]) == 1.67 and mean_rows([7]) == 7",
                 "Suma, cuenta, divide y redondea."),
        exercise("Devolver varias métricas", "Define row_summary(values) que devuelve un diccionario con claves 'count' y 'total'. Las listas pueden estar vacías.",
                 "def row_summary(values):\n    pass",
                 "row_summary([4, 6]) == {'count': 2, 'total': 10} and row_summary([]) == {'count': 0, 'total': 0}",
                 "len y sum funcionan también en listas vacías."),
        exercise("Eliminar cálculos duplicados", "Refactoriza usando una función valid_rows(received, rejected) que devuelve la resta. Usa la función para day_a y day_b.",
                 "day_a = 120 - 8\nday_b = 150 - 12",
                 "valid_rows(10,3) == 7 and valid_rows(8,8) == 0 and day_a == 112 and day_b == 138",
                 "DRY: una regla en un lugar, varias llamadas."),
        exercise("Determinar publicación por lote", "Define can_release(received, expected, rejected): devuelve True solo si no hay rechazados y received coincide exactamente con expected.",
                 "def can_release(received, expected, rejected):\n    pass",
                 "can_release(10,10,0) is True and can_release(10,10,1) is False and can_release(11,10,0) is False and can_release(9,10,0) is False",
                 "Combina dos reglas con and."),
    ])


def function_scope(r):
    sizes = r.sample(range(2,40),4)
    return lesson("Funciones: alcance local, reportes y reutilización", """
    - Las variables creadas dentro de una función normalmente son locales a esa llamada.
    - Usa argumentos y return para comunicar resultados. No uses global para compartir un cálculo.
    - Una función sin return explícito devuelve None, incluso cuando imprime.
    - Un reporte puede mostrar datos, pero conviene separar el cálculo de la presentación.
    """, [
        exercise("Retornar en lugar de imprimir", "Corrige calculate_total: debe retornar la suma, no imprimirla. Guarda el retorno en daily_total.",
                 f"durations = {sizes!r}\ndef calculate_total(values):\n    print(sum(values))\ndaily_total = None",
                 f"daily_total == {sum(sizes)} and calculate_total([1,8]) == 9",
                 "Cambia print por return y llama a la función."),
        exercise("Variable local", "Define calculate_bytes(kilobytes) usando una variable local bytes_total y retorna su valor (1 kilobyte = 1000 bytes en este ejercicio). No modifiques bytes_total global.",
                 "bytes_total = -1\ndef calculate_bytes(kilobytes):\n    pass",
                 "calculate_bytes(3) == 3000 and calculate_bytes(0) == 0 and bytes_total == -1",
                 "La asignación dentro de def crea una variable local."),
        exercise("Reporte que imprime", "Define print_load_report(rows) que imprime exactamente dos líneas: 'Lotes: N' y 'Filas: T'. No devuelvas un valor explícito. La verificación captura la salida.",
                 "def print_load_report(rows):\n    pass",
                 "printed_lines(lambda: print_load_report([2,5])) == ['Lotes: 2', 'Filas: 7'] and print_load_report([]) is None",
                 "Usa dos print, con len y sum."),
        exercise("Almacenar y reutilizar", "Define get_gap(expected, received) que retorna cuántas filas faltan, nunca un número negativo. Guarda morning_gap para 100 esperadas y 85 recibidas, y evening_gap para 100 esperadas y 105 recibidas.",
                 "def get_gap(expected, received):\n    pass\nmorning_gap = None\nevening_gap = None",
                 "get_gap(9,2) == 7 and morning_gap == 15 and evening_gap == 0",
                 "Llama con (100, 85) y (100, 105). Usa max."),
        exercise("Separar datos y presentación", "Crea summarize_load(rows) que retorna {'batches': cantidad, 'rows': total}. Después define format_load(summary) que retorna el string 'N lotes / T filas' usando el diccionario.",
                 "def summarize_load(rows):\n    pass\ndef format_load(summary):\n    pass",
                 "summarize_load([4,7]) == {'batches':2,'rows':11} and format_load({'batches':2,'rows':11}) == '2 lotes / 11 filas' and format_load(summarize_load([])) == '0 lotes / 0 filas'",
                 "Una función calcula, la otra presenta; usa claves del diccionario."),
        exercise("Calcular conciliación por fuente", "Define reconcile(expected, actual) que devuelve un diccionario de diferencias expected - actual solo para fuentes con diferencia distinta de cero. Una fuente ausente tiene cero filas. No alteres los diccionarios.",
                 "def reconcile(expected, actual):\n    pass",
                 "reconcile({'a':8,'b':4,'c':3},{'a':8,'b':5}) == {'b':-1,'c':3} and reconcile({'x':2},{'x':2}) == {}",
                 "Recorre expected.items() y usa actual.get(source, 0)."),
    ])


def arguments(r):
    decimals = r.choice([1,2,3])
    return lesson("Argumentos posicionales, nombrados y predeterminados", """
    - Los argumentos posicionales se vinculan por orden; los nombrados, por parámetro.
    - Un parámetro opcional lleva un valor predeterminado en la definición.
    - Los argumentos posicionales normalmente preceden a los nombrados.
    - Usa nombres explícitos cuando varias opciones no sean obvias. Evita valores mutables como listas vacías por defecto.
    """, [
        exercise("Llamar por posición y por nombre", "Guarda first_call usando argumentos posicionales (12, 3) y second_call usando argumentos nombrados (rejected=3, received=12).",
                 "def accepted(received, rejected):\n    return received - rejected\nfirst_call = None\nsecond_call = None",
                 "first_call == second_call == 9",
                 "Una llamada puede cambiar el orden si indica los nombres."),
        exercise("Precisión configurable", f"Define mean_latency(values, digits={decimals}) para listas no vacías. Redondea el promedio a digits decimales.",
                 "def mean_latency(values, digits=None):\n    pass",
                 f"mean_latency([1,2,2]) == {round(5/3,decimals)!r} and mean_latency([1,2,2], digits=4) == 1.6667",
                 "El valor por defecto va en la firma; usa round."),
        exercise("Prefijo predeterminado", "Define make_table_name(source, layer='silver') que devuelve layer, un guion bajo y source convertido a minúsculas.",
                 "def make_table_name(source, layer=None):\n    pass",
                 "make_table_name('ORDERS') == 'silver_orders' and make_table_name('Events', layer='bronze') == 'bronze_events'",
                 "Usa un valor por defecto y concatenación."),
        exercise("Activar normalización", "Define clean_code(value, lowercase=True) que elimina espacios de los extremos; convierte a minúsculas solo si lowercase es True.",
                 "def clean_code(value, lowercase=None):\n    pass",
                 "clean_code(' AB ') == 'ab' and clean_code(' AB ', lowercase=False) == 'AB' and clean_code(' x ') == 'x'",
                 "Aplica strip siempre y lower solo en el caso indicado."),
        exercise("Llamadas autoexplicativas", "Reescribe la llamada usando nombres de parámetros y guarda result. No cambies las reglas de estimate_size.",
                 "def estimate_size(rows, bytes_per_row=100, copies=1):\n    return rows * bytes_per_row * copies\nprint(estimate_size(40, 200, 2))",
                 "result == 16000",
                 "Explicita rows, bytes_per_row y copies en la llamada."),
        exercise("Configurar tolerancia de calidad", "Define is_balanced(expected, received, tolerance=0): permite una desviación absoluta menor o igual a tolerance. Prueba faltantes, excesos e igualdad exacta.",
                 "def is_balanced(expected, received, tolerance=None):\n    pass",
                 "is_balanced(10,10) is True and is_balanced(10,9) is False and is_balanced(10,9,tolerance=1) is True and is_balanced(10,12,tolerance=1) is False and is_balanced(10,8,tolerance=2) is True",
                 "abs calcula la distancia sin signo; usa <=."),
    ])


def docstrings(r):
    return lesson("Docstrings: documentar funciones y contratos", """
    - Una docstring es el primer literal de texto del cuerpo de una función. Usa comillas triples.
    - funcion.__doc__ recupera el texto; help(funcion) muestra la documentación.
    - Una docstring breve describe qué hace y qué retorna. Una más amplia puede incluir Args: y Returns:.
    - __doc__ puede modificarse, aunque lo habitual es mantener la documentación en la definición.
    - La documentación debe coincidir con el comportamiento real; no basta con que exista.
    """, [
        exercise("Documentar una función breve", "Agrega una docstring que contenga exactamente 'Cuenta las filas recibidas.' a count_rows. Conserva su comportamiento.",
                 "def count_rows(values):\n    return len(values)",
                 "count_rows.__doc__ == 'Cuenta las filas recibidas.' and count_rows([1,2]) == 2 and count_rows([]) == 0",
                 "La docstring es la primera instrucción, antes de return."),
        exercise("Consultar docstrings", "Guarda la docstring de normalize_id en documentation usando __doc__. Consulta help(normalize_id).",
                 'def normalize_id(value):\n    """Normaliza un identificador."""\n    return value.lower()\ndocumentation = None',
                 "documentation == 'Normaliza un identificador.'",
                 "No uses paréntesis después de __doc__."),
        exercise("Documentación de parámetros y retorno", "Añade una docstring multilínea a estimate_rows. Incluye resumen, Args: con base y factor, y Returns: con la cantidad estimada. Mantén el cálculo.",
                 "def estimate_rows(base, factor=2):\n    return base * factor",
                 "estimate_rows.__doc__ is not None and all(token in estimate_rows.__doc__ for token in ('Args:', 'base', 'factor', 'Returns:')) and estimate_rows(8) == 16 and estimate_rows(8,3) == 24",
                 "Usa comillas triples y deja una línea vacía tras el resumen."),
        exercise("Actualizar documentación", "La función no retorna segundos totales sino el promedio. Cambia su atributo __doc__ por 'Devuelve el promedio de segundos.' y guarda en updated_doc el texto nuevo.",
                 'def average_seconds(values):\n    """Retorna el total de segundos."""\n    return sum(values)/len(values)\nupdated_doc = None',
                 "updated_doc == average_seconds.__doc__ == 'Devuelve el promedio de segundos.' and average_seconds([2,4]) == 3",
                 "Puedes asignar un nuevo string a __doc__."),
        exercise("Contrato claro y parámetro opcional", "Define make_job_label(source, environment='dev') con una docstring que explique Args: y Returns:. Devuelve source y environment en minúsculas unidos con '-'.",
                 "def make_job_label(source, environment=None):\n    pass",
                 "make_job_label('Orders') == 'orders-dev' and make_job_label('Orders','PRD') == 'orders-prd' and make_job_label.__doc__ is not None and 'Args:' in make_job_label.__doc__ and 'Returns:' in make_job_label.__doc__",
                 "Documenta el comportamiento por defecto y no repitas el nombre de la función."),
        exercise("Contrato para un caso límite", "Define max_duration(values) que devuelve el máximo o None si la lista está vacía. Documenta explícitamente el comportamiento con entrada vacía incluyendo la palabra 'vacía'.",
                 "def max_duration(values):\n    pass",
                 "max_duration([1,9,3]) == 9 and max_duration([]) is None and max_duration.__doc__ is not None and 'vacía' in max_duration.__doc__.lower()",
                 "Decide qué devuelve antes de llamar a max; documenta la decisión."),
    ])


def arbitrary_positional(r):
    a = r.sample(range(2,30),3)
    b = r.sample(range(30,50),2)
    return lesson("Argumentos arbitrarios: *args y desempaquetado", """
    - def nombre(*args) recoge los argumentos posicionales en una tupla.
    - Al llamar a una función, *lista o *tupla desempaqueta sus elementos como argumentos.
    - Un parámetro fijo puede ir antes de *args.
    - Define qué hacer cuando no se reciben valores; sum de una tupla vacía es 0.
    - Usa *args cuando realmente se necesite una cantidad variable de argumentos.
    """, [
        exercise("Sumar cualquier número de lotes", "Define total_rows(*args) que devuelve la suma de todas las cantidades.",
                 "def total_rows(*args):\n    pass",
                 "total_rows(3,4) == 7 and total_rows(2) == 2 and total_rows() == 0 and total_rows(1,2,3,4) == 10",
                 "args es una tupla; admite sum."),
        exercise("Desempaquetar listas", "Usa la función dada pasando las dos listas mediante * para guardar all_rows. No concatentes las listas manualmente.",
                 f"def total_rows(*args):\n    return sum(args)\nfirst = {a!r}\nsecond = {b!r}\nall_rows = None",
                 f"all_rows == {sum(a+b)}",
                 "Llama con *first, *second."),
        exercise("Contar parámetros", "Define batch_count(*args) que retorna la cantidad de argumentos recibidos, no su suma.",
                 "def batch_count(*args):\n    pass",
                 "batch_count(10,20,30) == 3 and batch_count() == 0 and batch_count([1,2]) == 1",
                 "len(args) cuenta elementos de la tupla."),
        exercise("Parámetro fijo y argumentos variables", "Define count_above(limit, *args) que devuelve cuántos valores son estrictamente mayores que limit.",
                 "def count_above(limit, *args):\n    pass",
                 "count_above(5,4,5,6,8) == 2 and count_above(0) == 0 and count_above(1,2) == 1",
                 "Recorre args y usa un contador."),
        exercise("Construir una etiqueta sin espacios extra", "Define join_parts(*args) para unir textos separados por un guion. Usa '-'.join(args) en vez de acumular separadores a mano.",
                 "def join_parts(*args):\n    pass",
                 "join_parts('etl','silver','sales') == 'etl-silver-sales' and join_parts('etl') == 'etl' and join_parts() == ''",
                 "join coloca el separador solamente entre elementos."),
        exercise("Distribuir capacidad", "Define remaining_capacity(capacity, *args) que retorna capacity - sum(args), conservando los negativos si se excede la capacidad.",
                 "def remaining_capacity(capacity, *args):\n    pass",
                 "remaining_capacity(100,30,20) == 50 and remaining_capacity(10,7,6) == -3 and remaining_capacity(8) == 8",
                 "Un número negativo describe cuánto se excedió el límite."),
    ])


def arbitrary_keyword(r):
    value = r.randint(10,90)
    return lesson("Argumentos arbitrarios: **kwargs y diccionarios", """
    - def nombre(**kwargs) reúne argumentos nombrados en un diccionario.
    - Al llamar, **diccionario pasa cada clave como nombre de argumento.
    - Las claves para ** deben ser strings y no se pueden repetir entre argumentos de una misma llamada.
    - kwargs.values() devuelve valores; kwargs.items() permite recorrer claves y valores.
    """, [
        exercise("Sumar métricas nombradas", "Define sum_metrics(**kwargs) que suma los valores, independientemente de los nombres.",
                 "def sum_metrics(**kwargs):\n    pass",
                 "sum_metrics(a=5,b=8) == 13 and sum_metrics() == 0 and sum_metrics(customers=10) == 10",
                 "Usa kwargs.values()."),
        exercise("Desempaquetar métricas", "Llama a total_metrics usando ** sobre ambos diccionarios (claves distintas), guarda combined_total.",
                 f"def total_metrics(**kwargs):\n    return sum(kwargs.values())\nsource_a = {{'orders': {value}}}\nsource_b = {{'payments': 12}}\ncombined_total = None",
                 f"combined_total == {value+12}",
                 "Pasa **source_a, **source_b."),
        exercise("Formatear un resumen", "Define format_metrics(**kwargs) que devuelve una lista de strings 'clave=valor' en el orden recibido.",
                 "def format_metrics(**kwargs):\n    pass",
                 "format_metrics(rows=12,errors=3) == ['rows=12','errors=3'] and format_metrics() == []",
                 "Recorre items y añade cada texto a una lista."),
        exercise("Filtrar por umbral", "Define slow_jobs(limit, **kwargs) que devuelve un diccionario con los trabajos cuya duración es mayor que limit.",
                 "def slow_jobs(limit, **kwargs):\n    pass",
                 "slow_jobs(10,a=8,b=15,c=10) == {'b':15} and slow_jobs(1) == {}",
                 "Conserva clave y valor solo si se cumple la condición."),
        exercise("Evitar argumentos rígidos", "Crea build_config(**kwargs) que devuelve los parámetros como diccionario. Llama con dataset='orders' y mode='dev'; guarda config. Debe aceptar configuraciones diferentes.",
                 "def build_config(**kwargs):\n    pass\nconfig = None",
                 "config == {'dataset':'orders','mode':'dev'} and build_config(retries=3) == {'retries':3} and build_config() == {}",
                 "kwargs ya es un diccionario."),
        exercise("Detectar métricas sin movimiento", "Define zero_sources(**kwargs) que retorna una lista de los nombres con conteo igual a cero, conservando el orden. No incluyas cantidades positivas ni negativas.",
                 "def zero_sources(**kwargs):\n    pass",
                 "zero_sources(a=0,b=-1,c=0,d=2) == ['a','c'] and zero_sources() == []",
                 "Recorre las parejas; conserva únicamente la clave si el valor es 0."),
    ])


def lambda_functions(r):
    size = r.randint(100,400)
    return lesson("Lambda: funciones breves, parámetros y decisiones de diseño", """
    - lambda argumentos: expresión crea una función cuyo resultado es la expresión.
    - No lleva return explícito; una lambda está limitada a una expresión.
    - Puede llamarse inmediatamente como (lambda x: x * 2)(4).
    - Para una función reutilizable con nombre normalmente se prefiere def por legibilidad y documentación.
    - Aprende también las lambdas asignadas como ejercicio de sintaxis; en código profesional no es necesario favorecerlas.
    """, [
        exercise("Convertir unidades en línea", "Usa una lambda ejecutada inmediatamente para convertir milliseconds a segundos. Guarda seconds.",
                 f"milliseconds = {size*10}\nseconds = None",
                 f"seconds == {size*10/1000!r}",
                 "Usa (lambda ms: ...)(milliseconds)."),
        exercise("Lambda de dos parámetros", "Define delta como lambda de expected y actual que devuelve expected - actual.",
                 "delta = None",
                 "delta(10,7) == 3 and delta(4,8) == -4",
                 "Separa los parámetros con coma."),
        exercise("Redondear en línea", "Calcula rounded_latency con una lambda que redondee a 2 decimales la entrada.",
                 f"latency = {size/13!r}\nrounded_latency = None",
                 f"rounded_latency == {round(size/13,2)!r}",
                 "La expresión puede llamar a round."),
        exercise("Ordenar por una métrica", "Crea ordered_jobs con sorted y key=lambda para ordenar las tuplas (nombre, duración) por duración creciente.",
                 f"jobs = [('a', {size}), ('b', 20), ('c', 40)]\nordered_jobs = None",
                 f"ordered_jobs == {[('b',20),('c',40),('a',size)]!r}",
                 "key recibe cada tupla; selecciona el segundo elemento."),
        exercise("Preferir def para una regla reutilizada", "Reemplaza convert_to_kb por una función def con docstring que convierte bytes a kilobytes decimales. Conserva el nombre.",
                 "convert_to_kb = lambda value: value / 1000",
                 "convert_to_kb(2500) == 2.5 and convert_to_kb(0) == 0 and convert_to_kb.__name__ == 'convert_to_kb' and bool(convert_to_kb.__doc__)",
                 "Con def puedes dar un nombre y documentación a la regla."),
        exercise("Priorizar cargas", "Ordena los trabajos por mayor cantidad de filas; guarda ranked_jobs. Usa sorted, key=lambda y reverse=True. Las cantidades iguales mantienen su orden original.",
                 f"jobs = [('orders', {size}), ('payments', 10), ('events', {size}), ('logs', 30)]\nranked_jobs = None",
                 f"ranked_jobs == {[('orders',size),('events',size),('logs',30),('payments',10)]!r}",
                 "Ordena por el segundo elemento de cada tupla, no por el nombre."),
    ])


def map_transformations(r):
    values = r.sample(range(2,60),4)
    return lesson("map y lambda: transformar colecciones", """
    - map(función, iterable) aplica una función a los elementos y devuelve un iterador.
    - list(map(...)) materializa los resultados. El iterador se consume al recorrerlo.
    - Puedes usar lambda o una función ya definida.
    - También se pueden pasar varios iterables: map termina cuando se agota el más corto.
    - No uses una lambda enredada para una transformación con varias reglas.
    """, [
        exercise("Convertir duraciones", "Usa map con una lambda que multiplique minutos por 60. Guarda mapped como map y seconds como lista.",
                 f"minutes = {values!r}\nmapped = None\nseconds = None",
                 f"isinstance(mapped, map) and seconds == {[v*60 for v in values]!r}",
                 "map recibe la función y la lista; después list(mapped)."),
        exercise("Normalizar etiquetas", "Usa list(map(lambda ...)) para guardar normalized: quita espacios de los extremos y convierte todos los textos a minúsculas.",
                 "labels = ['  SALES ', 'Orders', ' PAYMENTS']\nnormalized = None",
                 "normalized == ['sales','orders','payments']",
                 "Encadena strip() y lower()."),
        exercise("Transformar mediante una función existente", "Usa map con int para convertir estos números válidos a enteros; guarda counts.",
                 f"raw_counts = {list(map(str,values))!r}\ncounts = None",
                 f"counts == {values!r} and all(type(x) is int for x in counts)",
                 "Puedes pasar int directamente, sin lambda."),
        exercise("Combinar dos listas", "Usa map con dos iterables y una lambda para obtener diferencias expected - received por posición. Guarda differences.",
                 "expected = [10,20,30]\nreceived = [9,20,32]\ndifferences = None",
                 "differences == [1,0,-2]",
                 "La lambda debe aceptar dos parámetros."),
        exercise("Separar reglas de la transformación", "Define standardize_name(value) con docstring: elimina espacios extremos, sustituye espacios internos por '_' y pasa a minúsculas. Aplica la función con map a raw_columns y guarda columns.",
                 "raw_columns = [' Batch ID ', 'Total ROWS']\ndef standardize_name(value):\n    pass\ncolumns = None",
                 "standardize_name('  New FIELD ') == 'new_field' and bool(standardize_name.__doc__) and columns == ['batch_id','total_rows']",
                 "Extrae la regla a una función descriptiva."),
        exercise("Verificar conciliación por posición", "Usa map con dos listas para obtener gaps = expected - received. Construye una lista flags con 'OK' si gap es 0, 'FALTANTE' si es positivo, 'EXCESO' si es negativo. Usa un for para clasificar.",
                 "expected = [6,10,5,7]\nreceived = [6,8,9,7]\ngaps = None\nflags = []",
                 "gaps == [0,2,-4,0] and flags == ['OK','FALTANTE','EXCESO','OK']",
                 "Calcula diferencias y clasifica después. Evita una lambda compleja."),
    ])


def debugging(r):
    count = r.randint(10, 90)
    return lesson("Depuración: excepciones y tracebacks", """
    - Lee primero la última línea del traceback: tipo de excepción y mensaje.
    - Busca la línea de tu código que generó el error y revisa los valores.
    - TypeError: operación incompatible con un tipo; ValueError: valor inválido.
    - KeyError: clave ausente; NameError: nombre no definido; SyntaxError: sintaxis inválida.
    - En una librería el traceback puede mostrar archivos internos: busca también tu propia llamada.
    """, [
        exercise("Convertir antes de sumar", "Corrige la operación para convertir el texto a entero y guardar la suma en total.",
                 f"records = {str(count)!r}\nnew_records = 5\ntotal = records + new_records",
                 f"type(total) is int and total == {count+5}", "La entrada tiene tipo str."),
        exercise("Separar el error de valor", "Corrige la conversión: extrae la parte numérica del texto y guarda el número en seconds (float).",
                 "duration = '12.5 s'\nseconds = float(duration)",
                 "type(seconds) is float and seconds == 12.5", "Separa el texto por espacios antes de convertir."),
        exercise("Identificar la clave correcta", "Corrige el KeyError sin modificar el diccionario: guarda el número de filas en total_rows.",
                 "batch = {'rows': 120, 'source': 'events'}\ntotal_rows = batch['row_count']",
                 "total_rows == 120", "Revisa las claves que existen."),
        exercise("Interpretar un traceback de pandas", "Ejecuta la celda, lee el traceback y corrige la selección de la columna. Guarda una lista en counts.",
                 "import pandas as pd\ndf = pd.DataFrame({'source': ['a','b'], 'rows': [10,20]})\ncounts = df['row'].tolist()",
                 "counts == [10,20]", "Revisa df.columns y la llamada que hiciste."),
        exercise("Corregir la llamada a una función", "Corrige el nombre del argumento sin alterar la definición; guarda el resultado en total.",
                 "def required_capacity(rows, multiplier=2):\n    return rows * multiplier\ntotal = required_capacity(14, factor=3)",
                 "total == 42 and required_capacity(4) == 8", "Consulta help(required_capacity)."),
        exercise("Encontrar varios errores", "Implementa summarize(rows) para devolver un diccionario con count y total. Revisa los ejemplos de código incorrecto (comentados): corrige la sintaxis, el nombre y la suma.",
                 "values = [3, 8, 9]\n# def summarize(rows)\n#     return {'count': len(row), 'total': sum(str(rows))}\ndef summarize(rows):\n    pass\nsummary = None",
                 "summary == {'count': 3,'total': 20} and summarize([4, 6]) == {'count': 2,'total': 10} and summarize([]) == {'count': 0,'total': 0}",
                 "El parámetro es rows y la colección ya es numérica."),
    ])


def handling_errors(r):
    base = r.randint(50, 100)
    return lesson("Manejo de errores: try, except y raise", """
    - try ejecuta código que puede producir una excepción.
    - except ValueError (o el tipo esperado) maneja únicamente ese fallo.
    - raise TypeError o raise ValueError crea una excepción con un mensaje útil.
    - Decide cuándo recuperar el proceso y cuándo detenerlo para no producir datos incorrectos.
    - No ocultes errores inesperados con un except genérico.
    """, [
        exercise("Convertir un valor opcional", "Implementa parse_count(text): devuelve int(text), o None si hay ValueError. Prueba también con 'sin dato'.",
                 "def parse_count(text):\n    pass\nvalid = None\ninvalid = 'pendiente'",
                 f"valid == {base} and invalid is None and parse_count('99') == 99 and parse_count('x') is None and raises_as(TypeError, lambda: parse_count(None))",
                 "Usa try y except ValueError; no captures TypeError."),
        exercise("Columna opcional", "Define read_region(record) para retornar record['region']; si falta, captura KeyError y devuelve 'SIN_REGION'. Guarda los resultados en regions.",
                 "records = [{'region':'Norte'}, {}, {'region':'Sur'}]\ndef read_region(record):\n    pass\nregions = []",
                 "regions == ['Norte','SIN_REGION','Sur'] and read_region({'region':'Centro'}) == 'Centro'",
                 "Maneja KeyError únicamente; recorre los registros."),
        exercise("Validar el tipo de entrada", "Escribe normalize_table(name): si name no es str, lanza TypeError con 'texto' en el mensaje. Si es str, elimina espacios externos y pasa a minúsculas.",
                 "def normalize_table(name):\n    pass",
                 "normalize_table('  CLIENTES ') == 'clientes' and raises_as(TypeError, lambda: normalize_table(187), 'texto')",
                 "Usa isinstance y raise antes de transformar."),
        exercise("Validar el rango", "Completa validate_rows(count): lanza ValueError (mensaje que incluya 'negativo') si count < 0; si no, devuelve count.",
                 "def validate_rows(count):\n    pass",
                 "validate_rows(0) == 0 and validate_rows(5) == 5 and raises_as(ValueError, lambda: validate_rows(-1), 'negativo')",
                 "Una cantidad negativa no es válida aunque sea un entero."),
        exercise("Evitar bloques repetidos", "Define to_float(value) con docstring que devuelva float(value) o None si ocurre ValueError o TypeError. Aplica la función a raw y guarda parsed.",
                 "raw = ['12.5','20','N/A',None]\ndef to_float(value):\n    pass\nparsed = []",
                 "parsed == [12.5,20.0,None,None] and bool(to_float.__doc__) and to_float('5.5') == 5.5 and to_float('x') is None",
                 "Captura la tupla (ValueError, TypeError) y reutiliza la función."),
        exercise("Continuar y auditar", "Recorre raw_counts con enumerate. Convierte cada texto a int; si es negativo, genera ValueError dentro del try. Guarda los números válidos en accepted y los índices inválidos en rejected.",
                 f"raw_counts = [{str(base)!r},'x','-2','0','7']\naccepted = []\nrejected = []",
                 f"accepted == [{base},0,7] and rejected == [1,2]",
                 "Captura ValueError por elemento, no fuera del bucle."),
    ])


def error_contract_project(r):
    count = r.randint(20, 100)
    return lesson("Proyecto integrador: control de calidad de una carga ETL", """
    Combina funciones, argumentos por defecto, documentación, pandas y manejo de errores.
    Distingue los errores de datos recuperables de los errores de configuración que deben detener la carga.
    Las funciones deben devolver resultados reutilizables y documentar sus entradas.
    Los datos son ficticios; las seis tareas se pueden resolver independientemente.
    """, [
        exercise("Normalizar el identificador", "Define normalize_source(text, lower=True) que quite espacios externos y cambie espacios internos por _. Si lower=True, convierte a minúsculas. Lanza TypeError si text no es str.",
                 "def normalize_source(text, lower=True):\n    pass",
                 "normalize_source(' Sales Daily ') == 'sales_daily' and normalize_source(' Sales Daily ', lower=False) == 'Sales_Daily' and raises_as(TypeError, lambda: normalize_source(2))",
                 "Valida primero el tipo y después transforma."),
        exercise("Métricas reutilizables", "Crea metrics(*counts) para devolver un diccionario con total y count. Debe lanzar ValueError si algún número es negativo. Guarda el resultado en report.",
                 f"counts = [{count}, 5, 7]\ndef metrics(*counts):\n    pass\nreport = None",
                 f"report == {{'total': {count+12}, 'count': 3}} and metrics(1,2) == {{'total':3,'count':2}} and metrics() == {{'total':0,'count':0}} and raises_as(ValueError, lambda: metrics(-1, 2))",
                 "Recorre la tupla args y valida cada conteo."),
        exercise("Conciliar por fuente", "Define reconciliation(**gaps) que devuelva la suma de las diferencias absolutas. Pasa el diccionario source_gaps desempaquetado y guarda discrepancy.",
                 "source_gaps = {'sales':-3,'users':0,'events':5}\ndef reconciliation(**gaps):\n    pass\ndiscrepancy = None",
                 "discrepancy == 8 and reconciliation(a=-4,b=4) == 8 and reconciliation() == 0",
                 "Recorre gaps.values() y usa abs()."),
        exercise("Verificar columnas obligatorias", "Define validate_schema(frame, required) que lance ValueError con 'columnas' si alguna columna requerida falta. Si están todas devuelve True. Prueba con el DataFrame y guarda schema_ok.",
                 "import pandas as pd\nframe = pd.DataFrame({'source':['a','b'], 'rows':[3,4]})\ndef validate_schema(frame, required):\n    pass\nschema_ok = None",
                 "schema_ok is True and validate_schema(frame,['rows']) is True and raises_as(ValueError, lambda: validate_schema(frame,['id']), 'columnas')",
                 "Compara required con frame.columns usando in o conjuntos."),
        exercise("Aislar la regla de validación", "Define parse_nonnegative(value) con docstring; convierte a int y lanza ValueError si es negativo. Recorre raw y guarda los resultados válidos en clean_rows y las entradas inválidas en bad_rows, capturando ValueError y TypeError.",
                 f"raw = [{str(count)!r},'N/A','-2',None,'5']\ndef parse_nonnegative(value):\n    pass\nclean_rows = []\nbad_rows = []",
                 f"clean_rows == [{count},5] and bad_rows == ['N/A','-2',None] and bool(parse_nonnegative.__doc__) and raises_as(ValueError,lambda: parse_nonnegative('-3'))",
                 "Separa parseo y decisión de recuperación."),
        exercise("Reporte de calidad completo", "Implementa audit_load(records), que reciba registros con rows como texto o entero. Por registro: convierte rows a int; rechaza filas negativas, valores inválidos y claves ausentes. Devuelve {'accepted': número de válidos, 'rejected': número de inválidos, 'total_rows': suma válida}. Guarda el resultado en quality.",
                 f"records = [{{'rows': {str(count)!r}}},{{'rows':'x'}},{{'rows':-1}},{{}},{{'rows':5}}]\ndef audit_load(records):\n    pass\nquality = None",
                 f"quality == {{'accepted':2,'rejected':3,'total_rows':{count+5}}} and audit_load([]) == {{'accepted':0,'rejected':0,'total_rows':0}} and audit_load([{{'rows':'0'}},{{'rows':None}}]) == {{'accepted':1,'rejected':1,'total_rows':0}}",
                 "Contabiliza cada registro una sola vez; try/except dentro del for."),
    ])


INTERMEDIATE_TOPICS = [
    builtins, os_modules, string_modules, pandas_frames, pandas_csv,
    custom_functions, function_scope, arguments, docstrings, arbitrary_positional,
    arbitrary_keyword, lambda_functions, map_transformations, debugging,
    handling_errors, error_contract_project,
]
