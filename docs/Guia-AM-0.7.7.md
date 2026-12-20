# AudioScript Multiplataforma (AM)

Prototipo para transcribir entrevistas de forma local y revisar el texto junto con la grabación. Incluye whisper.cpp con los modelos Small Q5 y Medium Q5. 
AudioScript Multiplataforma retoma la filosofía de AudioScript Contextual, con énfasis en el trabajo local, la privacidad de los datos (nada se sube a la red, trabaja incluso sin Internet), la autonomía metodológica y la accesibilidad económica (es un proyecto académico freeware). El prototipo está diseñado para Mac con procesador Intel o Apple Silicon y para Windows 10 y 11 de 64 bits. Incluye un perfil experimental para equipos con 4 GB de RAM.

## Descargar AudioScript Multiplataforma 0.7.7

| Sistema | Descarga directa | Tamaño aproximado |
| --- | --- | ---: |
| Mac · Apple Silicon e Intel | [Descargar AM 0.7.7 para Mac](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.7.7/AudioScript-Multiplataforma-0.7.7-Mac.zip) | 732 MB |
| Windows 10 y 11 · x64 | [Descargar AM 0.7.7 para Windows](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.7.7/AudioScript-Multiplataforma-0.7.7-Windows-x64.zip) | 847 MB |

La [versión 0.7.7](https://github.com/tmarquez-mx/AudioS_M/releases/tag/v0.7.7) es preliminar. Ambos ZIP incluyen Small Q5 y Medium Q5 y se distribuyen sin firma digital. En GitHub, elige el ZIP de tu sistema en **Assets**. Los archivos *Source code* no contienen los instaladores.

## Novedades de la versión 0.7.7

- **Biblioteca en Mac**. Se corrigió un fallo que podía cerrar la aplicación al entrar desde **Abrir proyecto** o **Ver proyectos**. El verde claro señala el material más reciente. Al entrar, ninguna fila queda seleccionada.
- **Selección accesible**. Al marcar una fila con el ratón, el teclado o la accesibilidad de macOS, el contador y los botones se actualizan al mismo tiempo. Usa <kbd>Espacio</kbd> para seleccionar, <kbd>Intro</kbd> para abrir y <kbd>Esc</kbd> para quitar la selección.
- **Bibliotecas grandes**. AM muestra hasta 36 filas por página y las reutiliza para ahorrar memoria. Puedes pasar de una página a otra sin perder la selección.

Para seleccionar varios materiales, mantén pulsada **Ctrl** en Windows o **Cmd** en Mac al hacer clic. Con **Mayús** puedes elegir un intervalo. Al buscar o plegar un proyecto, se limpia la selección. Antes de eliminar materiales, revisa el contador, que también incluye los que marcaste en otras páginas.

### Mesa y Biblioteca

AM inicia en la **Mesa** sin cargar ningún proyecto. Puedes crear un proyecto, importar un audio o elegir **Abrir proyecto** para consultar la Biblioteca. El material más reciente aparece resaltado. Haz doble clic en él para volver a trabajar.

- Desde **Ver proyectos** puedes consultar, editar o eliminar proyectos. Se mejoró el contraste de los encabezados de la Biblioteca y se revisó el manejo de estas acciones para reducir los cierres inesperados.
- En **Archivo**, **Cerrar material** conserva el proyecto abierto y **Cerrar proyecto** te devuelve a la Mesa vacía.
- Para recuperar los paneles laterales, usa sus flechas o **Ver → Restaurar distribución**. En el borrador, **Revisar avisos** permite escuchar posibles repeticiones antes de corregirlas.

## Funciones de AM

### Word y participantes

- **Elige qué exportar.** Si incorporaste un borrador parcial, Word limpio y contextual proponen la última transcripción incorporada. También puedes elegir el segmento actual, indicar varios segmentos (por ejemplo, `1, 3-5`) o exportar la transcripción completa. Revisa el intervalo antes de guardar, especialmente si el material ya tenía texto.
- **Identifica la entrevista.** Con la ficha activada, el título del material aparece en grande y el proyecto debajo. Se retiró el azul de los estilos de texto. Ambos formatos numeran los renglones y muestran el rango de tiempo en la cabecera de cada segmento. El contextual permite incluir el catálogo de participantes, las citas resaltadas y el libro de códigos con referencias a los renglones.
- **Protege las identidades.** El campo **Nombre real** es opcional para participantes y entrevistadores. El catálogo de Word contextual y del explorador HTML lo omite de forma predeterminada. Las copias anonimizadas excluyen ese campo. Revisa también los nombres y los datos indirectos que aparezcan en el texto, los títulos y los memos.

### Explorar y presentar hallazgos sin conexión

Desde la Mesa, elige **Exportar → Explorador visual y presentación · HTML**. Hay dos modalidades. Ambas se abren en un navegador reciente con JavaScript, incluso en un equipo sin AM. El archivo no incluye la grabación.

- **Explorador de investigación.** En **Panorama**, pulsa un código, un hablante o una palabra para consultar fragmentos. En **Análisis**, cruza códigos y hablantes, examina qué códigos coinciden en un fragmento, recorre la línea temporal y contrasta grupos de hablantes.
- **Presentación.** AM propone crear una copia anonimizada y, si hay citas codificadas, incluir solo esas citas. En el navegador, marca los fragmentos, ordénalos en **Selección** y añade, si lo deseas, el objetivo, una nube de palabras, tu interpretación o preguntas. Usa las flechas para avanzar y **Esc** para salir de la proyección.

> **Para compartir solo tu selección**, elige **Selección → Revisar y guardar HTML → Guardar presentación**. Abre el nuevo archivo y comprueba su contenido antes de enviarlo. Los filtros del explorador original solo cambian lo que ves. Si cierras o recargas la pestaña, se pierden los cambios sin guardar.

El **manual gráfico de 27 páginas** está disponible en **Ayuda** o con **F1**. Las páginas 18 a 22 explican cómo explorar, preparar y guardar una presentación.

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

> **Privacidad.** La biblioteca local, las copias portátiles y los respaldos guardan los nombres reales sin cifrar. Los originales, respaldos y otras exportaciones pueden conservar datos identificables. Revisa cada archivo antes de compartirlo.

## Instalación de AM 0.7.7

**Si ya usas AM**, cierra la aplicación y respalda tanto la biblioteca como las grabaciones originales antes de actualizar. Conserva los audios vinculados en su ubicación.

### Mac

Si instalaste una copia anterior de prueba de la misma **0.7.7** y el instalador te avisa, cierra AM y mueve únicamente esa aplicación fuera de **Aplicaciones** antes de repetir la instalación. Conserva la biblioteca y las grabaciones.

1. Descomprime el ZIP completo y abre `Abrir en Mac.command` con conexión a internet. La preparación inicial puede requerir herramientas de desarrollo de Apple.
2. El instalador crea `AudioScript Multiplataforma 0.7.7.app` en **Aplicaciones**. Si faltan permisos, elige **Instalar para mí** para usar la carpeta Aplicaciones de tu usuario.
3. Abre AM desde Aplicaciones. Los modelos quedan dentro de la aplicación. Elige **Fijar en el Dock** si quieres tener el icono a mano.

El paquete de Mac se distribuye sin notarización. Las pruebas de Biblioteca, Word, audio y los dos modelos se realizaron en una Mac con Apple Silicon y en Windows x64 con Parallels. El soporte para Mac Intel es experimental.

### Windows

1. Haz clic derecho en el ZIP y elige **Extraer todo**.
2. Abre `AudioScript-Multiplataforma.exe` desde la carpeta extraída. No necesitas instalar Python.
3. Mantén las carpetas `_internal` y `Modelos` junto al ejecutable. Para mover AM, traslada la carpeta completa.

### Primera transcripción

Una vez preparado el entorno puedes trabajar sin internet. Para practicar, elige **Abrir muestra** en la Mesa. Consulta **Ver → Evaluar equipo** y prueba con un fragmento corto. Con **4 GB de RAM**, empieza con Small Q5. Con **8 GB**, prueba Medium Q5 si queda memoria disponible. Son orientaciones pendientes de validación en equipos físicos de esas capacidades.

Si interrumpes la transcripción, abre el mismo material y pulsa **Retomar tarea** para continuar con la configuración original. Corrige el borrador y selecciona **Usar borrador** para llevarlo a la mesa de trabajo.

<details>
<summary>Versiones anteriores y descargas</summary>

[AM 0.7.6](https://github.com/tmarquez-mx/AudioS_M/releases/tag/v0.7.6) · [Guía íntegra de 0.7.6](./Guia-AM-0.7.6.md) · [AM 0.7.5](https://github.com/tmarquez-mx/AudioS_M/releases/tag/v0.7.5) · [AM 0.7.3](https://github.com/tmarquez-mx/AudioS_M/releases/tag/v0.7.3) · [Historial de versiones](https://github.com/tmarquez-mx/AudioS_M/releases)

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
