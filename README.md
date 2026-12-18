# AudioScript Multiplataforma (AM)

Prototipo para transcribir entrevistas de forma local y revisar el texto junto con la grabación. Incluye whisper.cpp con los modelos Small Q5 y Medium Q5. 
AudioScript Multiplataforma retoma la filosofía de AudioScript Contextual, con énfasis en el trabajo local, la privacidad de los datos (nada se sube a la red, trabaja incluso sin Internet), la autonomía metodológica y la accesibilidad económica (es un proyecto académico freeware). El prototipo está diseñado para Mac con procesador Intel o Apple Silicon y para Windows 10 y 11 de 64 bits. Incluye un perfil experimental para equipos con 4 GB de RAM.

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
