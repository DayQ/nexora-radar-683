# NEXORA IT – Inteligencia Comercial V3.4

## Publicación en GitHub
1. Descomprime el ZIP. Crea un repositorio GitHub público llamado `nexora-radar`, rama `main`.
2. Sube todos los archivos y carpetas del ZIP, incluida `.github/workflows`. No subas el ZIP como archivo único. Puedes usar Git Bash desde la carpeta: `git init -b main`, `git add .`, `git commit -m "Radar V3.4"`, `git remote add origin https://github.com/TU_USUARIO/nexora-radar.git`, `git push -u origin main`. Usa un repositorio vacío.
3. En Settings > Pages > Build and deployment > Source selecciona **GitHub Actions**. En Actions habilita workflows si están deshabilitados. La política del repositorio debe permitir escritura de contents para el workflow de monitoreo.
4. En Actions > Publicar radar > Run workflow, ejecuta desde main. Revisa la URL que devuelve el despliegue (normalmente https://TU_USUARIO.github.io/nexora-radar/).
5. Para probar el motor, ejecuta Python localmente según las instrucciones siguientes. El flujo de monitoreo se conserva para pruebas manuales autorizadas; no habilitarlo como servicio comercial permanente sin verificar las condiciones de GitHub y las fuentes.
6. La programación diaria en GitHub Actions queda desactivada en V3.4. El horario objetivo de un motor externo es 08:30 Bolivia (UTC-4).

## Prueba local
En la carpeta raíz: `python -m http.server 8000` y abre http://localhost:8000. Para ejecutar el monitor localmente: `python -m pip install -r requirements.txt` y `python scripts/monitor.py`. No hace falta API ni credenciales.

## Alcance real
- Se conservan los 116 accesos de V1 (incluye enlaces repetidos a portales corporativos). El directorio mantiene sus filtros, favoritos y CSV.
- 18 URLs distintas seleccionadas como piloto, aún no validadas en producción. El motor respeta robots.txt, no intenta eludir restricciones y registra errores. Solo examina enlaces HTML de la página inicial de contratación, no documentos ni tablas sin enlaces. Puede omitir publicaciones reales o detectar enlaces históricos. No confirma fechas, montos, experiencia, garantías ni elegibilidad; revisar documentos manualmente. El historial conserva hallazgos aun si desaparecen de la fuente; no equivale a convocatorias vigentes. Los portales internacionales y SICOES quedan para consulta manual inicialmente.
- `data/directorio.json` controla las fuentes del motor (`auto: true`). El directorio visual conserva una copia embebida de V1; si amplías el JSON, actualiza también el arreglo D de directorio.html para reflejar cambios en ambas vistas.
- No hay autenticación, avisos por Telegram, análisis de pliegos ni actualización automática de favoritos entre dispositivos. GitHub Pages es público con esta configuración; no subir cotizaciones privadas ni contraseñas. Los reportes programados de ChatGPT son independientes.
- Si se necesita una página privada o monitoreo de fuentes dinámicas, se requiere arquitectura adicional. Antes de añadir fuentes, revisar términos de uso y permisos de automatización.

## V3 — Inteligencia comercial por reglas
Conserva los 116 accesos y las 18 URLs piloto únicas. Analiza hasta 30 detalles HTML por ejecución, respetando robots.txt. Extrae fechas explícitamente rotuladas, montos referenciales en Bs, menciones de experiencia y garantías. Muestra evidencia y prioridad provisional; no sustituye lectura del pliego. Las fechas extraídas pueden pertenecer a una versión anterior; verificar adendas. PDF, JavaScript, portales cerrados y documentos no accesibles requieren revisión manual. No utiliza una API de IA. El filtro de próximos siete días utiliza fechas extraídas, no vigencia confirmada.
Pruebas locales: `python -m unittest discover -s scripts -v`. No se ha probado la conectividad real ni desplegado en GitHub. Para vista local: `python -m http.server 8000` y abrir http://localhost:8000. Para ejecutar el radar: `pip install -r requirements.txt` y `python scripts/monitor.py`.

## V3.1 — Consulta manual
Botón SICOES en ambas pantallas, accesos rápidos en el inicio, filtros por sector mediante enlaces y botones externos para cada institución. Los enlaces heredados no han sido revalidados. Para actualizar una instalación V3, reemplaza index.html y directorio.html; no sobrescribas data/convocatorias.json si contiene historial.

## V3.2 — Panel simplificado con identidad NEXORA IT
Se incorpora el logo original en assets/logo.png, colores azul y rojo y tres accesos: Inicio, Revisión manual y Proveedores. El directorio conserva los 116 registros y utiliza colores por sector. El botón SICOES permanece visible. El panel de notificaciones muestra los hallazgos detectados por el monitor; los nuevos corresponden a first_seen igual a updated del último proceso. El estado leído y los favoritos se guardan localmente en el navegador, no se sincronizan entre dispositivos. La página consulta los JSON cada cinco minutos mientras está abierta; no envía notificaciones push ni ejecuta el monitor desde el navegador. Se conserva el cron diario y el motor V3. Para actualizar un repositorio existente, sube todos los archivos salvo data/convocatorias.json si ya contiene historial; conserva cualquier personalización de data/directorio.json. El directorio se carga desde JSON, con una copia local de respaldo para apertura sin servidor. El acceso directo al HTML local no permite leer el historial por restricciones del navegador; utiliza el servidor local indicado o GitHub Pages. No hay resultados ficticios. No se han revalidado los enlaces ni ejecutado el monitor en GitHub.

## V3.3 — Información corporativa
Se añade el lema oficial y un pie de página compartido por Inicio, Revisión manual y Proveedores, con logo, correo, teléfonos, dirección y Facebook. NIT actualizado: 683228033. Los datos de contacto serán públicos en GitHub Pages. Se conservan los archivos del motor y el directorio de V3.2. Al actualizar, no sobrescribir data/convocatorias.json si ya tiene historial ni las personalizaciones del directorio.

## V3.4 — Acceso reservado por enlace
- NIT: 683228033. Se conserva el logo, directorio, contactos y motor Python.
- Ambas páginas incluyen meta robots noindex, nofollow, noarchive y política no-referrer. No se incluye una regla robots.txt que bloquee el rastreo, porque impediría a los buscadores leer noindex; en GitHub Pages de proyecto el robots.txt de la raíz del dominio no está bajo control de este repositorio.
- Usar un nombre de repositorio poco predecible y compartir el enlace solo con el equipo. Esto NO es autenticación: el sitio, repositorio y JSON siguen públicos y pueden descubrirse. No publicar información reservada. Para privacidad real, usar alojamiento con control de acceso en servidor.
- Se desactiva la programación comercial en GitHub Actions por precaución respecto de sus políticas; se conserva el motor local y el flujo manual para pruebas autorizadas. La publicación del sitio sigue habilitada. El monitoreo de ChatGPT a las 08:30 es independiente y no alimenta automáticamente los JSON.
- Para actualizar, conservar data/convocatorias.json si contiene historial y las personalizaciones del directorio.
