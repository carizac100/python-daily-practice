# Actualizar tu repositorio existente al curso 2

No necesitas crear otro repositorio, modificar el workflow, eliminar notebooks
ni volver a configurar SSH.

1. Guarda tus notebooks pendientes en VS Code. Confirma y sincroniza tus cambios
   con GitHub antes de copiar los archivos (Source Control → Commit → Sync Changes).
2. Extrae este ZIP. Copia el contenido de la carpeta extraída a la raíz de tu
   repositorio existente, conservando las rutas. Reemplaza los archivos que ya
   existan solamente si son las versiones que te entregué anteriormente. Si
   modificaste el generador por tu cuenta, revisa las diferencias antes de reemplazarlo.
   - scripts/generate_daily.py (actualizado)
   - scripts/intermediate_topics.py (nuevo)
   - requirements.txt (añade pandas)
   - README.md (temario actualizado)
   - README_ACTUALIZACION.md (estas instrucciones, opcional)
3. En VS Code, abre una terminal WSL en el repositorio y ejecuta:

   ```bash
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   ```

   Si tu entorno virtual tiene otro nombre, activa ese entorno.
4. En Source Control, revisa los cambios y realiza el commit
   "Add intermediate Python practice". Luego pulsa Sync Changes.
5. La automatización actual continuará generando un notebook diario. Las sesiones
   1–14 cubren fundamentos; la 15 inicia el curso intermedio y la 30 termina con
   un proyecto ETL. Si algunos días ya se generaron con la versión antigua, no
   se reescriben. Consulta el encabezado de cada notebook para saber qué contiene.

La actualización se probó en Python 3.12, con pandas 2.2.3: 480 comprobaciones
de soluciones de referencia sobre cinco semillas, generación de dos ciclos
(60 notebooks), ejecución secuencial de las prácticas intermedias en un kernel
simulado y verificación de que no se sobrescriben notebooks existentes.
Las comprobaciones automáticas verifican resultados; la revisión de código
limpio y el razonamiento requieren también tu propia evaluación.
