# AudioScript Multiplataforma (AM)

Prototipo para transcribir entrevistas de forma local y revisar el texto junto con la grabación. Incluye whisper.cpp con los modelos Small Q5 y Medium Q5. 
AudioScript Multiplataforma retoma la filosofía de AudioScript Contextual, con énfasis en el trabajo local, la privacidad de los datos (nada se sube a la red, trabaja incluso sin Internet), la autonomía metodológica y la accesibilidad económica (es un proyecto académico freeware). El prototipo está diseñado para Mac con procesador Intel o Apple Silicon y para Windows 10 y 11 de 64 bits. Incluye un perfil experimental para equipos con 4 GB de RAM.

## Descargar AudioScript Multiplataforma 0.7.5

| Sistema | Descarga directa | Tamaño aproximado |
| --- | --- | ---: |
| Mac · Apple Silicon e Intel | [Descargar AM 0.7.5 para Mac](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.7.5/AudioScript-Multiplataforma-0.7.5-Mac.zip) | 732 MB |
| Windows 10 y 11 · x64 | [Descargar AM 0.7.5 para Windows](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.7.5/AudioScript-Multiplataforma-0.7.5-Windows-x64.zip) | 846 MB |

La [versión 0.7.5](https://github.com/tmarquez-mx/AudioS_M/releases/tag/v0.7.5) es preliminar. Ambos ZIP incluyen Small Q5 y Medium Q5 y se distribuyen sin firma digital. En GitHub, elige el ZIP de tu sistema en **Assets**. Los archivos *Source code* no contienen los instaladores.

## Novedades de la versión 0.7.5

### Presentar y analizar entrevistas sin conexión

Desde la Mesa, elige **Exportar → Explorador visual y presentación · HTML**. Obtendrás un archivo que se abre en un navegador reciente con JavaScript, incluso en una computadora sin AM. El HTML no incluye la grabación.

- **Panorama.** Pulsa un código, un hablante o una palabra para consultar los fragmentos correspondientes. La gráfica de participación muestra la proporción de palabras por etiqueta de hablante.
- **Trabajo en equipo.** Busca una frase, combina filtros de hablante y código, y consulta las citas junto con sus definiciones y memos.
- **Presentación en clase.** Marca fragmentos, ordénalos en **Selección** y pulsa **Presentar**. Avanza con las flechas del teclado y usa **Esc** para salir. La selección se pierde al recargar o cerrar la pestaña.

> **Antes de compartir.** Para dejar fuera el resto de la entrevista, activa **Solo citas codificadas** al exportar. Puedes omitir las definiciones y elegir **Crear copia anonimizada** para revisar seudónimos y franjas negras. Los filtros y marcadores del navegador solo cambian lo que ves. Quien reciba el archivo podrá leer todo lo que hayas exportado.

El **manual gráfico de 25 páginas** incluye la nueva portada y una guía del HTML en las páginas 17 a 20. Ábrelo en la Biblioteca o pulsa **F1**.

### Biblioteca, revisión y Word

- AM abre en la **Biblioteca** y resalta el material más reciente. Para comenzar, pulsa **Nuevo proyecto** y después **Importar audio**. En **Archivo** puedes cerrar el material o el proyecto.
- Para recuperar los paneles laterales, usa sus flechas o **Ver → Restaurar distribución**. En el borrador, **Revisar avisos** permite escuchar posibles repeticiones antes de corregirlas.
- Word limpio y contextual numeran los renglones y muestran el intervalo de tiempo en el encabezado de cada segmento. El contextual puede incluir el catálogo de participantes, citas resaltadas y el libro de códigos con referencias a los renglones. Ambos permiten crear una copia anonimizada.

### Transcripción contextual, verbatim y glosarios

En **Transcribir audio → Modalidad, contexto y glosarios** puedes adaptar el borrador a tu forma de analizar las entrevistas.

- **Limpia o verbatim.** La modalidad limpia reduce algunas vacilaciones. Verbatim busca conservar las muletillas y repeticiones que reconoce el modelo. Coteja el borrador con el audio, sobre todo si se superponen voces.
- **Contexto.** Escribe una descripción breve de la entrevista o usa información de la ficha para orientar al modelo.
- **Glosarios.** Añade nombres, siglas y términos especializados al proyecto o a una grabación. Puedes importar listas de texto en UTF-8. Los términos del material tienen prioridad. Revisa la vista previa para saber qué información recibirá el modelo dentro del límite de 200 bytes.

### Otras mejoras desde la versión 0.5

- **Biblioteca y respaldos.** En la Biblioteca, usa **Proyecto activo → Crear copia portátil** para trasladar un proyecto entre equipos y **Respaldos** para crear o restaurar copias.
- **Grabaciones largas.** Configura la duración de los segmentos y pasa de uno a otro durante la revisión. **Quick Split** permite dividir archivos WAV por tamaño.
- **Participantes y análisis.** Registra atributos en la ficha de participantes y úsalos para filtrar el análisis. **Explorar** muestra nubes de palabras y concordancias. **Comparar** permite contrastar frecuencias por cada mil palabras.
- **Anonimización.** Revisa los cambios y genera copias en TXT o PDF con seudónimos o franjas negras. Los originales se conservan.

> **Privacidad.** La biblioteca local no está cifrada. Los originales, respaldos y otras exportaciones pueden conservar datos identificables. Revisa cada archivo antes de compartirlo.

## Instalación de AM 0.7.5

**Si ya usas AM**, cierra la aplicación y respalda tanto la biblioteca como las grabaciones originales antes de actualizar. Conserva los audios vinculados en su ubicación.

### Mac

1. Descomprime el ZIP completo y abre `Abrir en Mac.command` con conexión a internet. La preparación inicial puede requerir herramientas de desarrollo de Apple.
2. El instalador crea `AudioScript Multiplataforma 0.7.5.app` en **Aplicaciones**. Si faltan permisos, elige **Instalar para mí** para usar la carpeta Aplicaciones de tu usuario.
3. Abre AM desde Aplicaciones. Los modelos quedan dentro de la aplicación. Elige **Fijar en el Dock** si quieres tener el icono a mano.

El paquete de Mac se distribuye sin notarización. La instalación de esta versión está pendiente de validación en macOS y el soporte para Intel es experimental.

### Windows

1. Haz clic derecho en el ZIP y elige **Extraer todo**.
2. Abre `AudioScript-Multiplataforma.exe` desde la carpeta extraída. No necesitas instalar Python.
3. Mantén las carpetas `_internal` y `Modelos` junto al ejecutable. Para mover AM, traslada la carpeta completa.

### Primera transcripción

Una vez preparado el entorno puedes trabajar sin internet. Para practicar, abre **Muestra** en la Biblioteca. Consulta **Transcribir audio → Evaluar equipo** y prueba con un fragmento corto. Con **4 GB de RAM**, empieza con Small Q5. Con **8 GB**, prueba Medium Q5 si queda memoria disponible. Son orientaciones pendientes de validación en equipos físicos de esas capacidades.

Si interrumpes la transcripción, abre el mismo material y pulsa **Retomar tarea** para continuar con la configuración original. Corrige el borrador y selecciona **Usar borrador** para llevarlo a la mesa de trabajo.

<details>
<summary>Versiones anteriores y descargas</summary>

[AM 0.7.3](https://github.com/tmarquez-mx/AudioS_M/releases/tag/v0.7.3) · [Historial de versiones](https://github.com/tmarquez-mx/AudioS_M/releases)

## Descargar AudioScript Multiplataforma 0.5

| Sistema | Descarga directa | Tamaño aproximado |
| --- | --- | ---: |
| Mac · Intel y Apple Silicon | [Descargar AM 0.5 para Mac](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.5/AudioScript-Multiplataforma-0.5-Mac.zip) | 730 MB |
| Windows 10 y 11 · x64 | [Descargar AM 0.5 para Windows](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.5/AudioScript-Multiplataforma-0.5-Windows-x64.zip) | 847 MB |

La [versión 0.5 es preliminar](https://github.com/tmarquez-mx/AudioS_M/releases/tag/v0.5). Si prefieres descargarla desde GitHub Releases, en **Assets** elige el ZIP de tu sistema y extrae la carpeta completa. Los archivos que GitHub identifica como *Source code* no contienen los instaladores.

Ambos paquetes son de prueba y se distribuyen sin firma. Consulta `LEEME.txt` para conocer los requisitos y las limitaciones.

## Novedades de la versión 0.5

- **Varios materiales por proyecto.** Usa **+ Nuevo** para crear un proyecto y **+ Material** para añadir entrevistas o grupos focales. Cada material conserva su grabación vinculada, transcripción y anotaciones. El menú **…** junto al proyecto permite guardar un memo general. El menú junto al material permite moverlo a otro proyecto.
- **Barra flotante de edición.** Selecciona texto en el borrador o en la transcripción para aplicar negrita, cursiva, subrayado, tachado o resaltado. El formato se conserva al reabrir el material y al exportar la transcripción a Word. Desde la mesa también puedes asignar códigos y crear memos o comentarios.
- **Libro de códigos compartido.** Define los códigos del proyecto y consulta cuántas veces se usó cada uno. Al renombrar un código en el libro se actualizan sus usos en todos los materiales de ese proyecto. Puedes exportar el libro en formato QDC.

## Instalación

**Si ya usas AM**, cierra la versión anterior y respalda la biblioteca y las grabaciones antes de actualizar. En la primera apertura, AM 0.5 crea una biblioteca independiente e importa una copia de la biblioteca anterior de AM si la encuentra. Cada material anterior queda en un proyecto separado. Puedes reagruparlos desde el menú **…** de cada material. Los cambios posteriores no se sincronizan entre versiones. Conserva los audios en sus ubicaciones originales.

### Mac

1. Descarga el ZIP para Mac y descomprímelo. Abre `Abrir en Mac.command` dentro de la carpeta extraída.
2. La primera ejecución requiere internet para preparar el entorno. El instalador crea un entorno aislado y prepara la aplicación en `~/Applications/AudioScript Multiplataforma 0.5/`. Puede requerir herramientas de desarrollo de Apple.
3. Si quieres conservar el icono, elige **Fijar en el Dock**. También puedes hacer clic secundario en el icono y elegir **Opciones → Mantener en el Dock**.
4. En adelante, abre **AudioScript Multiplataforma** desde esa carpeta o desde el Dock. Conserva la carpeta `Modelos` junto a la aplicación.

La versión de Mac está pendiente de validación en macOS. El paquete se distribuye sin notarización. Si la preparación de la aplicación falla, el instalador intenta iniciar AM desde la carpeta extraída.

### Windows

1. Descarga el ZIP para Windows x64. Haz clic derecho sobre él y selecciona **Extraer todo**.
2. Abre la carpeta extraída y ejecuta `AudioScript-Multiplataforma.exe`. No necesitas instalar Python.
3. Conserva las carpetas `_internal` y `Modelos` junto al programa. Si quieres moverlo, traslada la carpeta completa.

## Primera transcripción

Los dos ZIP incluyen Small Q5 y Medium Q5. Una vez preparado el entorno, puedes transcribir sin conexión. El audio y la transcripción se procesan en tu equipo.

Al abrir AM por primera vez, revisa la recomendación de modelo y guarda tus preferencias. Puedes volver a consultarla en **Transcribir audio → Evaluar equipo**.

Abre la muestra incluida y pulsa **Transcribir audio**. En equipos de 4 GB empieza con Small Q5. Con 8 GB también puedes probar Medium Q5. Revisa el borrador antes de aceptarlo, especialmente cuando se superpongan voces.

Para grabaciones largas, elige la duración de los segmentos. AM reúne el texto en un solo borrador y conserva los tiempos de la grabación original. Si interrumpes el proceso, abre el mismo material y pulsa **Retomar tarea**. Cuando termines de corregir, pulsa **Usar borrador** para llevar el texto a la mesa antes de exportarlo.

> **Privacidad.** La biblioteca local y los archivos exportados pueden contener datos identificables. Revisa el texto, las citas y las anotaciones antes de compartirlos.

## Versión anterior

[Descargar la versión 0.2 para Windows y Mac](https://github.com/tmarquez-mx/AudioS_M/releases/tag/v0.2)


</details>
