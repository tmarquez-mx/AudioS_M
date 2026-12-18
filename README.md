# AudioScript Multiplataforma (AM)

Prototipo para transcribir entrevistas de forma local y revisar el texto junto con la grabación. Incluye whisper.cpp con los modelos Small Q5 y Medium Q5. 
AudioScript Multiplataforma retoma la filosofía de AudioScript Contextual, con énfasis en el trabajo local, la privacidad de los datos (nada se sube a la red, trabaja incluso sin Internet), la autonomía metodológica y la accesibilidad económica (es un proyecto académico freeware). El prototipo está diseñado para Mac con procesador Intel o Apple Silicon y para Windows 10 y 11 de 64 bits. Incluye un perfil experimental para equipos con 4 GB de RAM

## [Descargar la versión 0.2 para Windows y Mac](https://github.com/tmarquez-mx/AudioS_M/releases/tag/v0.2)

En **Assets**, elige el ZIP de tu sistema y extrae la carpeta completa.

- **Windows x64** — Abre `AudioScript-Multiplataforma.exe`. Conserva las carpetas `_internal` y `Modelos` junto al programa.
- **Mac** — Abre `Abrir en Mac.command`. La primera ejecución requiere internet para preparar el entorno. La versión de Mac está pendiente de validación en macOS.

Ambos paquetes son de prueba y se distribuyen sin firma. Consulta `LEEME.txt` para conocer los requisitos y las limitaciones.

## Primera transcripción

Abre la muestra incluida y pulsa **Transcribir audio**. En equipos de 4 GB empieza con Small Q5. Con 8 GB también puedes probar Medium Q5. Revisa el borrador antes de aceptarlo, especialmente cuando se superpongan voces.
