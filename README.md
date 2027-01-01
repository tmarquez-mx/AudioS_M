<picture>
  <source media="(max-width: 640px)" srcset="./assets/audioscript/movil.png">
  <img src="./assets/audioscript/portada.png" width="100%" alt="AudioScript Contextual Multiplataforma. Vista panorámica del Paseo de la Reforma en la Ciudad de México. Cuatro recuadros amarillos muestran fragmentos ficticios de conversaciones de peatones. «¿Cruzamos?», «Te espero.», «Por aquí.», «¿Un café?». Al fondo se distingue la silueta negra del Ángel de la Independencia.">
</picture>

**[AudioScript Multiplataforma 0.8.0 Beta 2](https://github.com/tmarquez-mx/AudioS_M/releases/tag/v0.8.0-beta.2)**

**[Descargar para Mac](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.8.0-beta.2/AudioScript-Multiplataforma-0.8.0-Beta2-Mac.zip)** · Apple Silicon e Intel · 1,69 GB  
**[Descargar para Windows x64](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.8.0-beta.2/AudioScript-Multiplataforma-0.8.0-Beta2-Windows-x64.zip)** · 868 MB

[Manual ilustrado de 35 páginas](./docs/Manual-AM-0.8.0-Beta2.pdf) · [Guía rápida](./docs/AudioScript.pdf) · [Huellas SHA-256](https://github.com/tmarquez-mx/AudioS_M/releases/tag/v0.8.0-beta.2)

AudioScript permite transcribir entrevistas en tu equipo y revisar el texto junto con la grabación. Incluye whisper.cpp con los modelos Small Q5 y Medium Q5.

Es un proyecto académico gratuito que retoma la filosofía de AudioScript Contextual. Tus entrevistas y transcripciones se procesan en tu equipo, incluso sin conexión. La instalación de módulos opcionales como la diarización requiere una descarga.

<picture>
  <source media="(max-width: 640px)" srcset="./assets/audioscript/detalle-movil.png">
  <img src="./assets/audioscript/detalle.png" width="100%" alt="Escucha, transcribe, codifica y exporta.">
</picture>

[Instalación](#instalación) · [Ejemplo TXT](./assets/audioscript/volver-a-casa.txt) · [Primeros pasos](#primeros-pasos)

### Novedades de la Beta 2

- **Mac listo para instalar**. El ZIP contiene una aplicación para Apple Silicon y otra para Intel. Elige la de tu procesador. Ya puedes instalarla sin descargar Python ni compilar.
- **Biblioteca separada**. Con **Archivo → Abrir modo de pruebas** puedes practicar con una biblioteca y preferencias independientes. Vuelve a abrir ese modo para recuperar tu trabajo.
- **Selección con el teclado**. En Proyectos y materiales, <kbd>Espacio</kbd> selecciona, <kbd>Intro</kbd> abre y <kbd>Esc</kbd> desmarca la fila. En Solo Mesa, <kbd>Esc</kbd> sale de pantalla completa.
- **Medición de memoria**. Si el sistema limita la consulta, puedes seguir trabajando. «RAM parcial» indica que solo pudieron medirse algunos procesos.
- **Revisión de voces**. Antes de vincular cada voz con una ficha, escucha turnos alternos de ambas personas. Revisa las dudas en **Revisar intervenciones**. Los seudónimos aparecen en negrita en **Copia con voces**, **Word limpio** y **Word contextual**.

<a name="volver-a-casa-al-anochecer"></a>

## <img src="./assets/audioscript/01-ejemplo.svg" alt="Volver a casa al anochecer">

¿Cómo eligen su ruta quienes salen tarde de la universidad? En este [grupo focal ficticio](./assets/audioscript/volver-a-casa.txt), Inés y Luz explican por qué a veces prefieren un trayecto más largo.

> `01:30` **INÉS**  
> «Hay una calle más corta, pero prefiero la avenida iluminada. Ahí todavía hay gente.»
>
> `04:30` **LUZ**  
> «El metro me deja más lejos, pero a esa hora me siento más segura ahí.»

Prueba a marcar ambas citas con el código **Seguridad**. En un *memo*, anota qué cambia entre las dos respuestas. Puedes volver a los turnos anteriores para leer qué le preguntaron a cada una.

<details>
<summary><strong>Explorar otro tema en la misma conversación</strong></summary>

En el minuto `03:00`, la moderadora pregunta qué cambia cuando vuelven en grupo. Inés cuenta que se organizan por chat y Mateo explica cómo se turnan para avisar cuando se acerca el camión.

El explorador reúne estos fragmentos y otros tres bajo **Redes de apoyo**. Si incluiste la conversación completa al exportar, pulsa **Ver contexto** para leer los turnos cercanos.

![Captura del explorador de AudioScript con cinco citas de Luz, Inés y Mateo agrupadas bajo Redes de apoyo.](./assets/audioscript/citas.png)

</details>

<a name="primeros-pasos"></a>

## <img src="./assets/audioscript/02-pasos.svg" alt="Primeros pasos">

1. **ESCUCHA**  
   Crea un proyecto e importa la grabación. Pulsa <kbd>F5</kbd> para reproducir o pausar y <kbd>F6</kbd> para insertar una marca de tiempo.
2. **TRANSCRIBE**  
   Abre **Transcribir audio**, elige el idioma y añade una frase de contexto o un glosario de lugares y nombres. Revisa el borrador con la grabación antes de incorporarlo.
3. **CODIFICA**  
   Selecciona un fragmento en la Mesa y elige **Código** para agruparlo con otros o **Memo** para anotar una interpretación.
4. **EXPORTA**  
   Elige **Word contextual** para leer las citas con sus códigos o **Explorador de investigación** en HTML para comparar los temas por hablante.

**Para practicar sin audio**  
Guarda el [ejemplo en TXT](./assets/audioscript/volver-a-casa.txt). En un proyecto nuevo, pulsa **+ Material** y elige **Importar texto**. Busca `01:30` y `04:30` para localizar las dos citas.

<a name="instalación"></a>

## <img src="./assets/audioscript/03-instalacion.svg" alt="Instalación">

**Si ya usas AM**, guarda una copia portátil de tus proyectos, respalda los audios y cierra las otras versiones antes de actualizar. Las versiones 0.8 comparten la biblioteca habitual.

**[Windows x64](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.8.0-beta.2/AudioScript-Multiplataforma-0.8.0-Beta2-Windows-x64.zip)**  
Extrae todo en una carpeta nueva. Abre `AudioScript-0.8.0-Beta2.exe` y conserva la carpeta `_internal` junto al programa.

**[macOS](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.8.0-beta.2/AudioScript-Multiplataforma-0.8.0-Beta2-Mac.zip)**  
Extrae el ZIP, elige **Apple Silicon** o **Intel** según tu procesador y arrastra la aplicación a **Aplicaciones**.

Ambos paquetes carecen de firma de distribución. La aplicación para Mac tampoco está notarizada. Mantén activas las protecciones del sistema.

Pulsa <kbd>F1</kbd> o abre **Ayuda** para consultar el manual sin conexión. Para empezar con 4 GB de RAM, elige Small Q5. Con 8 GB, puedes probar Medium Q5 si tienes memoria disponible.

<a name="antes-de-compartir"></a>

## <img src="./assets/audioscript/04-compartir.svg" alt="Antes de compartir">

La transcripción se procesa en tu equipo. La biblioteca y los respaldos se guardan **sin cifrar**. Crea una copia anonimizada y revisa nombres, fechas, lugares y otros detalles que puedan identificar a alguien.

[Versiones anteriores](https://github.com/tmarquez-mx/AudioS_M/releases) · [Guía de AM 0.7.7](./docs/Guia-AM-0.7.7.md) · [Guía de AM 0.7.6](./docs/Guia-AM-0.7.6.md)
