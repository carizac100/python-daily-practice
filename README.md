# Python Daily Practice

Una rutina de entrenamiento en Jupyter Notebook inspirada en la forma de practicar
de un curso interactivo, con ejercicios originales y datos ficticios sobre ingeniería de datos.

## Empezar con VS Code y WSL

1. Extrae el ZIP en tu carpeta de proyectos y abre la carpeta `python-daily-practice` en VS Code.
2. Instala las extensiones **Python** y **Jupyter** de Microsoft en VS Code (también en WSL, si usas WSL).
3. En tu terminal WSL, desde la raíz del proyecto, ejecuta:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

4. Abre `notebooks/dia_001_2026-12-19.ipynb`, selecciona el kernel Python de `.venv` y ejecuta la celda de configuración.
5. Resuelve cada ejercicio, ejecuta su celda de validación y guarda el notebook.

## Generar un nuevo notebook

```bash
python3 scripts/generate_daily.py
```

Crea un nuevo archivo con la fecha de Colombia, si aún no existe uno para hoy.
No modifica ni sobrescribe notebooks anteriores. Si quieres simular otra fecha,
usa `--date YYYY-MM-DD`. La numeración avanza al generar un nuevo archivo,
no según el número de notebooks resueltos.

## Temario inicial

| Sesión | Tema |
|---|---|
| 1 | Print, comentarios, variables, tipos y operaciones aritméticas |
| 2 | Strings: comillas, varias líneas, concatenación, repetición y métodos |
| 3 | Listas, índices y slicing |
| 4 | Diccionarios: crear, consultar, agregar, actualizar, keys, values e items |
| 5 | Tuplas y sets: tipos, índices, duplicados y ordenamiento |
| 6 | Repaso de los primeros temas |
| 7 | Comparaciones y condicionales if, elif y else |
| 8 | Bucle for, range, listas y strings |
| 9 | For con condiciones, listas y diccionarios |
| 10 | While, contadores, break y detener un bucle infinito |
| 11 | While con condiciones |
| 12 | in, not in, and, or, +=, -= y append |
| 13 | Repaso de fundamentos y estructuras |
| 14 | Proyecto integrador: estimar capacidad de procesamiento |

El generador contiene 63 ejercicios base distribuidos en catorce sesiones.
Tras completar la sesión 14, el ciclo se repite con variaciones de los datos;
no genera preguntas con IA ni introduce automáticamente temas nuevos.

### Relación con tu curso

El temario se contrastó con los tres PDF que compartiste de Introduction to
Python for Developers: fundamentos (capítulo 1), estructuras de datos (capítulo
2) y flujo de control/flujo de trabajo (capítulo 3), además de tus capturas.
Los ejercicios del repositorio tienen enunciados y datos originales en un
contexto ficticio de ingeniería de datos. El ZIP no redistribuye las diapositivas
ni los ejercicios originales de DataCamp.

## Automatizar en GitHub (opcional)

Crea un repositorio **privado y vacío** llamado `python-daily-practice` en GitHub.
Luego, desde la raíz del proyecto local:

```bash
git init
git add .
git commit -m "Initial Python daily practice"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/python-daily-practice.git
git push -u origin main
```

El workflow `.github/workflows/daily.yml` está programado diariamente a las
06:17 a. m. de Colombia. No utiliza IA ni requiere una clave de API. Debe quedar
en la rama predeterminada, con Actions habilitado y permisos de escritura
para el token del workflow. La ejecución programada puede retrasarse.
Puedes probarlo desde Actions → Python daily practice → Run workflow.

Para trabajar con cambios remotos, primero guarda o confirma tus cambios locales;
después ejecuta `git pull --rebase`. Al terminar los ejercicios:

```bash
git add notebooks/
git commit -m "practice: complete daily exercises"
git push
```

Si hay cambios simultáneos, Git puede pedir resolver conflictos. La automatización
no usa force-push ni escribe en notebooks existentes. Si ejecutas el generador
localmente y en GitHub, sincroniza antes para no duplicar la fecha en repositorios
divergentes.

## Cómo funciona la corrección

Cada notebook tiene teoría breve, instrucciones, celdas TODO, verificaciones
ejecutables y un resumen de ejercicios correctos. Las verificaciones comprueban
resultados y algunos tipos de datos; no garantizan que hayas usado un método
específico ni evalúan la calidad del código. Lee la pista si una respuesta falla.
Para una comprobación desde cero, reinicia el kernel y vuelve a ejecutar todas las celdas.

Los datos son inventados: no uses datos reales de clientes ni material
confidencial de Bancoomeva en tu repositorio personal.
