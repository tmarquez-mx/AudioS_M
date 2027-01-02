<picture>
  <source media="(max-width: 640px)" srcset="./assets/audioscript/movil.png">
  <img src="./assets/audioscript/portada.png" width="100%" alt="AudioScript Contextual Multiplataforma. Vista panorámica del Paseo de la Reforma en la Ciudad de México. Cuatro recuadros amarillos muestran fragmentos ficticios de conversaciones de peatones. «¿Cruzamos?», «Te espero.», «Por aquí.», «¿Un café?». Al fondo se distingue la silueta negra del Ángel de la Independencia.">
</picture>

**[AudioScript Contextual Multiplataforma · 0.8.0 Beta 4](https://github.com/tmarquez-mx/AudioS_M/releases/tag/v0.8.0-beta.4)**

AudioScript es una aplicación académica gratuita para transcribir y analizar entrevistas en tu computadora. Puedes escuchar una respuesta mientras corriges el texto, reunir citas por tema y volver a la grabación desde tus anotaciones.

**[Descargar para Windows x64](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.8.0-beta.4/AudioScript-Multiplataforma-0.8.0-Beta4-Windows-x64.zip)** · 870 MB  
**[Descargar para Mac con Apple Silicon](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.8.0-beta.4/AudioScript-Multiplataforma-0.8.0-Beta4-Mac-Apple-Silicon.zip)** · 833 MB  
**[Descargar para Mac con Intel](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.8.0-beta.4/AudioScript-Multiplataforma-0.8.0-Beta4-Mac-Intel.zip)** · 860 MB

[Funciones](#funciones) · [Instalar en Windows](#windows-x64) · [Instalar en Mac](#mac) · [Entrevista de ejemplo](#volver-a-casa-al-anochecer)

[Manual ilustrado de 39 páginas](./docs/Manual-AM-0.8.0-Beta4.pdf) · [Guía rápida de 4 páginas](./docs/AudioScript.pdf) · [Techiholic Labs](https://techiholic.netlify.app/audioscript-multiplataforma)

<picture>
  <source media="(max-width: 640px)" srcset="./assets/audioscript/detalle-movil.png">
  <img src="./assets/audioscript/detalle.png" width="100%" alt="Escucha, transcribe, codifica y exporta.">
</picture>

## Funciones

### Organizar proyectos y materiales

- **Biblioteca.** Crea proyectos con varios materiales, busca por nombre o archivo, vuelve al material marcado como **Reciente** y mueve entrevistas entre proyectos. Puedes cambiar la ubicación de la biblioteca.
- **Importación.** Abre una grabación en un proyecto rápido o elige dónde guardarla sin seleccionar antes otra fila. Arrastra un archivo WAV, MP3, M4A, MP4, FLAC, OGG o AAC a la Mesa. También puedes importar texto en TXT y volver a vincular un audio si cambió de carpeta.
- **Fichas.** Registra el objetivo, el contexto, las fechas y quién entrevistó o transcribió. Guarda seudónimos, roles y criterios propios de cada participante, reutiliza fichas del proyecto e inserta etiquetas de hablante en el texto.
- **Etiquetas de hablante.** En **Participantes → Cambiar etiqueta**, puedes cambiar `ent` por `ENT` o usar una frase como `ENTREVISTADORA PRINCIPAL`. AudioScript conserva la escritura elegida y actualiza los turnos y las citas vinculadas. Las variantes de mayúsculas y minúsculas pertenecen a una misma ficha. El seudónimo que usas para mostrar la voz se edita por separado.
- **Navegación.** Usa las flechas para desplazarte, <kbd>Espacio</kbd> para seleccionar, <kbd>Intro</kbd> para abrir y <kbd>Esc</kbd> para desmarcar. Puedes seleccionar varias filas y recorrer la biblioteca por páginas.

<details>
<summary>Ver la Biblioteca y el botón Importar audio</summary>

![La biblioteca muestra dos materiales, el más reciente en verde y la opción Importar audio habilitada sin seleccionar filas.](./assets/audioscript/biblioteca.png)

</details>

### Escuchar y editar en la Mesa

- Reproduce o pausa con <kbd>F5</kbd>, ajusta la velocidad y avanza o retrocede cinco segundos. Pulsa una marca para volver al audio e inserta otra con <kbd>F6</kbd>.
- Divide la escucha en segmentos de 1 a 60 minutos, salta a un tramo por número y recorre las marcas sin cortar la grabación. **Quick Split** crea archivos WAV numerados por tamaño y un índice de tiempos que permite regresar al original.
- Busca palabras, activa el modo de lectura, deshaz cambios y aplica negrita, cursiva, subrayado, tachado o resaltado. Puedes plegar los paneles, trabajar en **Solo Mesa** con <kbd>F11</kbd> y salir con <kbd>Esc</kbd>.
- AudioScript guarda los cambios localmente. También puedes pulsar **Guardar** y comprobar el aviso **Guardado local**.

![Mesa de AudioScript con la entrevista de Luz a Inés, las marcas de tiempo a la izquierda y las anotaciones a la derecha.](./assets/audioscript/mesa.png)

### Transcribir en tu equipo

- **Modelos locales.** Incluye whisper.cpp con Small Q5 y Medium Q5. **Evaluar equipo** recomienda un perfil de memoria y permite guardar tus preferencias. Si el sistema solo deja medir parte del consumo, verás «RAM parcial».
- **Idioma y estilo.** Elige detección automática, español, inglés o portugués. La modalidad **Limpia** reduce algunas muletillas. **Verbatim** conserva las repeticiones y vacilaciones que el motor reconoce.
- **Contexto y glosarios.** Añade una frase de contexto y listas de términos del proyecto o del material. Puedes importar y guardar glosarios en TXT y consultar qué términos se usarán.
- **Alcance y progreso.** Transcribe un segmento, varios, los pendientes o la grabación completa. Puedes editar en la Mesa mientras avanza el proceso, consultar su progreso, pausar, retomar o cancelar. También puedes exportar segmentos WAV.
- **Revisión del borrador.** Escucha posibles repeticiones, corrige el texto y compáralo con la salida original de Whisper. Puedes descartar el borrador, insertarlo, sustituir texto y recuperar la versión anterior.

<p align="center"><img src="./assets/audioscript/transcribir.png" width="620" alt="Panel de transcripción con modelo, idioma, segmentos, glosarios y espacio para revisar el borrador."></p>

### Distinguir las voces de una entrevista

La **diarización** propone cuándo interviene cada voz. Funciona mejor en entrevistas individuales con dos voces claras. El ruido, las voces simultáneas y los grupos focales pueden producir atribuciones equivocadas.

Vincula el audio a un material de tipo **Entrevista**. En la parte inferior de la Mesa, abre **Diarización**, instala los modelos una vez y elige cuánto audio analizar.

| Modalidad | Cuándo usarla | Qué se analiza |
| --- | --- | --- |
| **Automática** | Quieres avanzar al ritmo de la transcripción. Actívala en **Diarización** o **Transcribir audio**. | Al pulsar **Usar borrador**, se procesan solo los tramos incorporados a la Mesa que aún no se han analizado. Editar texto, dejar un borrador pendiente o descartarlo no inicia otro análisis. |
| **Selectiva** | Necesitas un segmento o varios tramos separados. | Deja el campo vacío para el segmento actual o escribe, por ejemplo, `1, 3-5` para analizar los segmentos 1, 3, 4 y 5. El segmento 2 queda fuera. |
| **Completa** | Quieres distinguir las voces de toda la entrevista, incluso antes de transcribir. | **Analizar grabación** recorre todo el audio vinculado, aunque solo hayas transcrito una parte. |

<details>
<summary>Ver cómo seleccionar tramos separados</summary>

![Diarización selectiva con los segmentos 1, 3, 4 y 5 elegidos.](./assets/audioscript/modos.png)

</details>

1. En **Revisar intervenciones**, escucha varios turnos de cada voz. La primera voz puede ser cualquiera de las dos personas, incluso si ya tienes una ficha con la etiqueta P1.
2. Elige la ficha de **Participantes** que corresponde a cada voz y pulsa **Confirmar voces**. Los botones toman las etiquetas de tus fichas. Por ejemplo, si usas Guía y P1, verás **Asignar Guía** y **Asignar P1**. También puedes escribir seudónimos a mano.
3. En la Mesa, activa **Mostrar diarización revisada**. Las etiquetas aparecen al margen del texto. Si cambias una etiqueta en **Participantes**, la Mesa y los botones de asignación reflejan el cambio. Comprueba los turnos **Por revisar**. Puedes seleccionar citas, codificar y escribir memos. Los seudónimos del margen quedan fuera del texto original. Oculta la vista cuando quieras.
4. En **Copia con voces**, elige **Seudónimos** o **Etiquetas** y guarda una copia. Word conserva las voces en negrita. El TXT conserva el texto sin formato. Si falta un seudónimo, completa la ficha o elige las etiquetas.

**Si diarizaste antes de transcribir**, puedes escuchar las intervenciones desde el primer momento. Para ver la copia, transcribe un segmento, revisa el borrador y pulsa **Usar borrador**. Si transcribes a mano, añade marcas de tiempo con **+ Marca**. **No es necesario volver a diarizar los tramos ya analizados.**

> Antes de repetir un análisis, comprueba el alcance que muestra el aviso. La selección sustituye las asignaciones y exclusiones de los tramos elegidos. Repetir la grabación completa sustituye también los seudónimos y las correcciones de toda la entrevista.

![Revisión de 12 turnos preparados para el ejemplo, con las fichas ENT y P1 vinculadas a las voces de Luz e Inés.](./assets/audioscript/intervenciones.png)

*Los turnos de esta captura se prepararon para ilustrar la revisión. El [ejemplo en TXT](./assets/audioscript/volver-a-casa.txt) sirve para practicar el análisis de texto. La diarización requiere audio.*

<details>
<summary>Ver el aviso antes de transcribir y la copia con las voces de Luz e Inés</summary>

![Aviso centrado que explica cómo incorporar texto sin volver a diarizar.](./assets/audioscript/aviso-copia.png)

![Copia con voces con las marcas y los dos seudónimos en negrita.](./assets/audioscript/voces.png)

</details>

![Mesa con Mostrar diarización revisada activo, las etiquetas ENT y P1 al margen y una cita seleccionada para codificar.](./assets/audioscript/margen.png)

### Codificar y analizar

Puedes escribir memos desde la primera escucha. Antes de codificar de manera sistemática, conviene comprobar el texto, las marcas de tiempo y quién habla en cada cita.

- **Citas y memos.** Selecciona un pasaje para asignarle uno o varios códigos o escribir una nota de interpretación. Edita y elimina anotaciones, vuelve a la cita y guarda un memo general del proyecto.
- **Libro de códigos.** Crea, define y renombra categorías para todo el proyecto. Consulta cuántas veces se usó cada una y modifica una asignación individual cuando haga falta.
- **Explorar.** Busca una palabra, consulta sus apariciones en contexto y abre la cita con doble clic. Alterna entre nube de palabras y barras, ordena los resultados y guarda una lista de palabras excluidas por proyecto.
- **Comparar.** Contrasta dos conjuntos de materiales por frecuencia y por cada mil palabras. Filtra por proyecto, tipo de material, hablante, rol, edad, criterios de las fichas o código. Puedes excluir las preguntas de quien entrevista si registraste su rol.

![La búsqueda de «avenida» muestra una nube de palabras, la frecuencia y las dos citas donde aparece el término.](./assets/audioscript/explorar.png)

<a name="antes-de-compartir"></a>

### Proteger identidades

- **Anonimizar** sugiere nombres, etiquetas de hablantes, correos, teléfonos y otros datos que conviene revisar. Puedes agregar variantes, elegir seudónimos, cubrir datos con franjas negras y recordar u olvidar equivalencias en el proyecto.
- Verifica la vista previa antes de guardar una copia en TXT o PDF. También puedes preparar copias anonimizadas en Word y HTML y elegir qué campos incluir.
- **La biblioteca y los respaldos se guardan sin cifrar.** Las sustituciones de la copia dejan intactos el audio y el original. Revisa también las citas, los memos, las fechas y los detalles que puedan identificar indirectamente a alguien.

<details>
<summary>Ver cómo combinar seudónimos y franjas negras</summary>

![Vista previa de Anonimizar. El nombre de Luz se sustituye por Persona 01 y el de Inés queda cubierto por una franja negra.](./assets/audioscript/anonimizar.png)

</details>

### Exportar y presentar resultados

La exportación utiliza el texto guardado en la Mesa. Si quieres incluir un borrador, revísalo y pulsa **Usar borrador** antes de exportar.

| Salida | Qué puedes hacer |
| --- | --- |
| **Word limpio** | Entregar la transcripción sin anotaciones, completa o por segmentos, con numeración fija o automática. |
| **Word contextual** | Leer las citas resaltadas con sus códigos y memos. Elegir si se incluyen la ficha, el catálogo de participantes y los anexos de análisis. |
| **Informes Word** | Obtener frecuencias y concordancias o comparar dos entrevistas del mismo proyecto. |
| **TXT y Excel** | Guardar el texto con anotaciones en TXT o revisar los memos y códigos en una hoja de cálculo. |
| **Explorador HTML** | Consultar sin conexión el panorama, la transcripción y las anotaciones. Filtrar por voz o tema, cruzar códigos y abrir el contexto de cada fragmento. |
| **Presentación HTML** | Marcar y ordenar fragmentos, guardar la selección como presentación y proyectarla en un navegador. Puedes exportar solo las citas codificadas. |
| **REFI-QDA** | Intercambiar el libro de códigos en QDC o el texto y su análisis en QDPX, sin el audio. |
| **RIS y CSL JSON** | Crear una referencia bibliográfica de la entrevista para un gestor como Zotero. |
| **JSON** | Exportar los datos del explorador, incluidos el texto y las anotaciones. |

En **Word limpio** y **Word contextual**, activa **Incluir diarización revisada** y elige **Seudónimos** o **Etiquetas**. Las voces se incluyen en negrita. Comprueba que los datos elegidos se puedan compartir. Necesitas una revisión activa y texto con marcas de tiempo.

En **Anexos al final del documento**, marca por separado los que necesites.

| Para consultar | Anexos disponibles |
| --- | --- |
| Cómo se interpretaron las citas | Libro de códigos con referencias, concentrado de memos y citas por código |
| El contexto de la investigación | Memo general del proyecto |
| Qué aporta cada participante | Participación por hablante, frecuencias léxicas y matriz de códigos por participante |

Puedes incluir los memos junto a sus citas, reunirlos al final o hacer ambas cosas. Antes de compartir un fragmento, revisa el memo general del proyecto, que puede aludir a otras entrevistas.

<p align="center"><img src="./assets/audioscript/word.png" width="680" alt="Exportar la revisión actual en Word contextual con siete casillas de anexos independientes y la opción de incluir la diarización revisada."></p>

#### Ejemplo de Word contextual

En *Volver a casa al anochecer*, Luz entrevista a Inés sobre el regreso a casa después de clase. Las dos capturas muestran el ejemplo breve. Descarga la versión que quieras consultar en Word.

- [Ejemplo breve con los memos junto a las citas y el libro de códigos](https://github.com/tmarquez-mx/AudioS_M/raw/refs/heads/main/docs/Ejemplo-Word-contextual.docx)
- [Ejemplo de la Beta 4 con los siete anexos, incluido en los paquetes](https://github.com/tmarquez-mx/AudioS_M/raw/refs/heads/main/docs/Ejemplo-Word-contextual-Beta4.docx)

**Primera página · Ficha y transcripción**

La ficha recoge las fechas, el objetivo y el contexto de la entrevista. En las líneas 5–7, Inés cuenta por qué cambió de ruta. Su respuesta aparece resaltada en verde, seguida del código **Seguridad** y del memo *Elegir la ruta*.

<p align="center"><img src="./assets/audioscript/word-contextual-inicio.png" width="800" alt="Primera página de Volver a casa al anochecer. La ficha precede al diálogo numerado entre Luz e Inés, con los seudónimos en negrita y las citas resaltadas en verde."></p>

**Última página · Memos y libro de códigos**

El memo *El costo de volver sola* plantea una pregunta sobre la decisión de Inés de dejar el taller de fotografía. El libro de códigos reúne las definiciones y el número de usos. En el archivo de Word, sigue el enlace **18–19** de la fila **Gastos** para volver a esa respuesta.

<p align="center"><img src="./assets/audioscript/word-contextual-final.png" width="800" alt="Última intervención de Inés con su memo y el libro de códigos. Gastos, Redes de apoyo y Seguridad tienen dos usos cada uno y enlaces a las líneas de la transcripción."></p>

### Guardar, respaldar y trasladar el trabajo

- Crea y verifica respaldos locales o en otra unidad. Puedes buscar un respaldo y restaurarlo como proyecto independiente. La Mesa guarda tus ediciones automáticamente. Haz respaldos completos con regularidad.
- Usa **Crear copia portátil** para trasladar un proyecto, sus grabaciones y la revisión de voces. En el otro equipo, selecciona **Importar copia** y elige la carpeta que contiene `Proyecto.am`. La copia incluye datos sin cifrar. Los cambios posteriores en ambos equipos son independientes.
- Desde la Biblioteca puedes eliminar la transcripción, materiales o proyectos. Revisa el alcance y respalda el proyecto antes de confirmar la eliminación.

## Instalación

**Si ya usas AudioScript 0.8**, guarda una copia portátil, respalda los audios y cierra las demás versiones. Las ediciones 0.8 comparten la biblioteca habitual.

### Windows x64

1. [Descarga el ZIP para Windows x64](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.8.0-beta.4/AudioScript-Multiplataforma-0.8.0-Beta4-Windows-x64.zip).
2. En el Explorador de archivos, haz clic derecho en el ZIP y elige **Extraer todo**. Indica una carpeta nueva y espera a que termine la extracción.
3. Abre la carpeta extraída y ejecuta `AudioScript-0.8.0-Beta4.exe`. Es una aplicación portátil. Conserva `_internal` junto al ejecutable.
4. Para abrirla desde el escritorio, crea un acceso directo al ejecutable.

### Mac

1. Abre el menú **Apple → Acerca de esta Mac**. Si ves un chip de la serie M, elige **Apple Silicon**. Si el procesador dice Intel, elige **Intel**.
2. Descarga el ZIP para [Mac con Apple Silicon](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.8.0-beta.4/AudioScript-Multiplataforma-0.8.0-Beta4-Mac-Apple-Silicon.zip) o [Mac con Intel](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.8.0-beta.4/AudioScript-Multiplataforma-0.8.0-Beta4-Mac-Intel.zip). Solo necesitas el de tu procesador.
3. Descomprime el ZIP y arrastra **AudioScript Multiplataforma 0.8.0 Beta 4** a **Aplicaciones**.
4. Abre la copia que quedó en **Aplicaciones**. Ya incluye los componentes necesarios para transcribir.

> Los tres paquetes carecen de firma de distribución y la aplicación para Mac aún no tiene notarización de Apple. Puedes consultar las [huellas SHA-256 de los ZIP](https://github.com/tmarquez-mx/AudioS_M/releases/tag/v0.8.0-beta.4). Si el sistema bloquea la apertura, mantén las protecciones activas y consulta a quien distribuye la aplicación.

### Primeros pasos

- En el primer inicio, revisa la recomendación de **Evaluar equipo** y guarda tus preferencias. Con 4 GB de RAM, empieza con Small Q5. Con 8 GB, prueba Medium Q5 si hay memoria disponible.
- Pulsa **Nuevo proyecto**, **Abrir proyecto**, **Importar audio** o **Abrir muestra**. La muestra reúne fragmentos de una misma voz y sirve para conocer la Mesa. Para practicar la diarización, elige una entrevista grabada con dos personas.
- Para practicar en una biblioteca separada, elige **Archivo → Abrir modo de pruebas** o mantén pulsada <kbd>Mayús</kbd> al iniciar. Vuelve a ese modo para recuperar tus ejercicios y preferencias.
- Consulta el manual sin conexión desde **Ayuda** o con <kbd>F1</kbd>.

![Pantalla inicial de AudioScript con las opciones para crear o abrir un proyecto, importar audio y abrir la muestra.](./assets/audioscript/inicio.png)

### Módulos opcionales

| Módulo | Cómo se instala | Descarga |
| --- | --- | --- |
| Diarización | En la barra inferior, elige **Diarización → Instalar diarización**. | 47 MB |
| Large V3 Turbo Q5 | Con al menos 16 GB de RAM, abre **Modelo avanzado** y pulsa **Descargar**. | 574 MB |

Puedes instalar cada módulo por separado, usarlo sin conexión y desinstalarlo desde su panel. Para la diarización bastan los modelos de voces, independientemente del modelo de transcripción.

## Volver a casa al anochecer

¿Cómo decide Inés por dónde volver a casa cuando sale tarde de la universidad? En esta **entrevista individual ficticia**, Luz hace las preguntas e Inés cuenta su experiencia.

> `00:00` **Luz**  
> Cuando sales tarde de la universidad, ¿por dónde vuelves a casa?
>
> `00:05` **Inés**  
> Hay una calle más corta, pero prefiero la avenida iluminada. Ahí todavía hay gente.

1. [Descarga la entrevista en TXT](https://raw.githubusercontent.com/tmarquez-mx/AudioS_M/main/assets/audioscript/volver-a-casa.txt). En un proyecto nuevo, pulsa **+ Material** y elige **Importar texto**.
2. Asigna el código **Seguridad** a las respuestas de Inés en `00:05` y `00:16`. En un memo, anota qué pasó la noche en que cambió de ruta.
3. Marca las respuestas de `00:32` y `00:43` con **Redes de apoyo**. Exporta la entrevista completa como **Explorador de investigación** y abre el HTML en tu navegador.
4. En **Anotaciones**, selecciona **Redes de apoyo**. Pulsa **Ver contexto** para recuperar la pregunta que dio lugar a cada respuesta.

![El explorador reúne las dos respuestas de Inés sobre el chat y la compañera que esperó en la biblioteca.](./assets/audioscript/citas.png)

[Explora los tres temas en Techiholic Labs](https://techiholic.netlify.app/audioscript-multiplataforma#actividad) · [Ver el TXT en GitHub](./assets/audioscript/volver-a-casa.txt)

[Versiones anteriores](https://github.com/tmarquez-mx/AudioS_M/releases) · [Guía de AM 0.7.7](./docs/Guia-AM-0.7.7.md) · [Guía de AM 0.7.6](./docs/Guia-AM-0.7.6.md)
