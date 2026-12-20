<picture>
  <source media="(max-width: 640px)" srcset="./assets/audioscript/movil.png">
  <img src="./assets/audioscript/portada.png" width="100%" alt="AudioScript Contextual Multiplataforma. Vista panorámica del Paseo de la Reforma en la Ciudad de México. Cuatro recuadros amarillos muestran fragmentos ficticios de conversaciones de peatones. «¿Cruzamos?», «Te espero.», «Por aquí.», «¿Un café?». Al fondo se distingue la silueta negra del Ángel de la Independencia.">
</picture>

**AM 0.7.7** · [Versión preliminar](https://github.com/tmarquez-mx/AudioS_M/releases/tag/v0.7.7)

**[Descargar para Mac](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.7.7/AudioScript-Multiplataforma-0.7.7-Mac.zip)** · 732 MB  
**[Descargar para Windows x64](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.7.7/AudioScript-Multiplataforma-0.7.7-Windows-x64.zip)** · 847 MB

Prototipo para transcribir entrevistas de forma local y revisar el texto junto con la grabación. Incluye whisper.cpp con los modelos Small Q5 y Medium Q5.

AudioScript Multiplataforma retoma la filosofía de AudioScript Contextual, con énfasis en el trabajo local, la privacidad de los datos (nada se sube a la red, trabaja incluso sin Internet), la autonomía metodológica y la accesibilidad económica (es un proyecto académico freeware). El prototipo está diseñado para Mac con procesador Intel o Apple Silicon y para Windows 10 y 11 de 64 bits. Incluye un perfil experimental para equipos con 4 GB de RAM.

<picture>
  <source media="(max-width: 640px)" srcset="./assets/audioscript/detalle-movil.png">
  <img src="./assets/audioscript/detalle.png" width="100%" alt="Escucha, transcribe, codifica y exporta.">
</picture>

[Instalación](#instalación) · [Ejemplo TXT](./assets/audioscript/volver-a-casa.txt) · [Primeros pasos](#primeros-pasos) · [Leer en PDF](./docs/AudioScript.pdf)

### Novedades de AM 0.7.7

- **Biblioteca en Mac**. Se corrigió un fallo que podía cerrar la aplicación al entrar desde **Abrir proyecto** o **Ver proyectos**. El verde claro señala el material más reciente. Al entrar, ninguna fila queda seleccionada.
- **Selección accesible**. Al marcar una fila con el ratón, el teclado o la accesibilidad de macOS, el contador y los botones se actualizan al mismo tiempo. Usa <kbd>Espacio</kbd> para seleccionar, <kbd>Intro</kbd> para abrir y <kbd>Esc</kbd> para quitar la selección.
- **Bibliotecas grandes**. AM muestra hasta 36 filas por página y las reutiliza para ahorrar memoria. Puedes pasar de una página a otra sin perder la selección.

[Guía completa de AM 0.7.7](./docs/Guia-AM-0.7.7.md) · [Texto íntegro de la versión anterior](./docs/Guia-AM-0.7.6.md)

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

**Si ya usas AM**, cierra la aplicación y respalda la biblioteca y las grabaciones originales antes de actualizar.

**[Windows x64](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.7.7/AudioScript-Multiplataforma-0.7.7-Windows-x64.zip)**  
Extrae el ZIP completo y abre `AudioScript-Multiplataforma.exe`. Mantén las carpetas `_internal` y `Modelos` junto al ejecutable.

**[macOS](https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.7.7/AudioScript-Multiplataforma-0.7.7-Mac.zip)**  
Extrae el ZIP y abre `Abrir en Mac.command` con internet la primera vez. Después, abre AM desde **Aplicaciones**. El soporte para Mac Intel es experimental.

Ambos paquetes son de prueba y carecen de firma de distribución. Pulsa <kbd>F1</kbd> en la app para consultar el manual sin conexión.

Para empezar con **4 GB de RAM**, elige Small Q5. Con **8 GB**, puedes probar Medium Q5 si tienes memoria disponible.

[Guía completa, novedades y versiones anteriores](./docs/Guia-AM-0.7.7.md)

<a name="antes-de-compartir"></a>

## <img src="./assets/audioscript/04-compartir.svg" alt="Antes de compartir">

La transcripción se procesa en tu equipo. La biblioteca y los respaldos se guardan **sin cifrar**. Crea una copia anonimizada y revisa nombres, fechas, lugares y otros detalles que puedan identificar a alguien.

<picture>
  <source media="(max-width: 640px)" srcset="./assets/audioscript/cierre-movil.png">
  <img src="./assets/audioscript/cierre.png" width="100%" alt="AudioScript 0.7.7 · F1 abre el manual de la aplicación.">
</picture>
