# wikIA: Biblioteca interactiva de prompts para el día a día

- **Curso:** Kodigo – IA for Developers | Semana 2: Vibecoding
- **Creado por:** Rodrigo Ernestho Palacios Martel
- **Proyecto:** wikIA

---

## ¿De qué se trata el proyecto?

**wikIA** es una aplicación de consola super sencilla pero práctica que sirve como biblioteca de prompts de Inteligencia Artificial. La idea es tener un lugar donde cualquiera pueda guardar sus mejores instrucciones para LLMs, buscarlas rápidamente, votar cuáles funcionan mejor y **seleccionarlos desde la lista mediante su número para copiarlos automáticamente al portapapeles** y usarlos en ChatGPT, Claude o Gemini.

### Lo que puedes hacer con la app:

- **Explorar la biblioteca**: Ver todos los prompts ordenados automáticamente de mayor a menor puntuación según los votos de la comunidad.
- **Copiar al instante**: Al ver la lista, selecciona el número del prompt deseado para copiarlo automáticamente a tu portapapeles (funciona en Windows, macOS y Linux).
- **Buscador rápido**: Si no te acuerdas de un prompt, escribe una palabra clave y la app lo buscará en el título, la descripción o el texto del prompt sin importar mayúsculas o minúsculas.
- **Añadir tus propias joyas**: Agrega nuevos prompts especificando su título, prompt, descripción, enlace y seleccionando una categoría (como Coding, Writing, Learning, Creative, Productivity o General) de una lista para evitar datos inconsistentes.
- **Votar a favor o en contra**: Un sistema simple de votos (`upvote` y `downvote`) para destacar los prompts que dan mejores resultados.
- **Guardado automático**: Todo se guarda de inmediato en un archivo local llamado `prompts_db.json`.

---

## Cómo hacerlo funcionar y estructura

Creamos todo el código en un único archivo de Python de **menos de 200 líneas**, manteniéndonos fieles al límite estricto del proyecto para que sea fácil de leer y mantener.

### Requisitos:

- Tener instalado Python 3.x (no necesitas instalar librerías externas con `pip`).
- Si usas Linux y quieres que el copiado automático funcione, debes tener instalado `xclip` o `xsel`. Puedes instalarlo ejecutando:
  - **Debian/Ubuntu**: `sudo apt install xclip`
  - **Arch Linux**: `sudo pacman -S xclip`
  - **Fedora/RedHat**: `sudo dnf install xclip`
    _(Si no los tienes instalados, la app no fallará; simplemente te advertirá del requisito y te mostrará el prompt en pantalla para que lo copies a mano)._

### Cómo arrancarlo:

```bash
python main.py
```

### ¿Cómo se manejan los datos? (Sin hacer trampa con datos fijos)

Quería que el programa fuera dinámico de verdad. Así es como funciona:

1. Al iniciar, la app busca el archivo `prompts_db.json`.
2. Si no lo encuentra (por ejemplo, la primera vez que se descarga el proyecto), usa una pequeña lista inicial (`PRELOADED_PROMPTS`) para crear el archivo en el disco y no arrancar vacío.
3. A partir de ese momento, la app ignora los datos del código y lee o edita directamente el archivo JSON. Si añades o votas algo, se guarda en el archivo al instante.

---

## Bitácora de Vibecoding: Los prompts que usé

Para construir wikIA, fui guiando a la IA paso a paso con prompts específicos. Así fue el proceso:

### Paso 1: La estructura inicial

- **Prompt utilizado**:

  ```text
  Eres un ingeniero de software especializado en Python CLI.
  Crea una biblioteca interactiva de prompts para ingeniería de prompts como script interactivo de consola.

  Requisitos:
  - Python 3.x, sin dependencias externas
  - Todos los identificadores en inglés, snake_case
  - Modelo de datos json con las claves: name, url, example_prompt, description, votes (int), category (str)
  - 3 prompts precargados en el json: ChatGPT - Python Refactoring, Google Gemini - Multimodal Explainer, Claude - Memory Leak Debugger
  - Menú con opciones: 1) Ver todos  2) Agregar  3) Salir
  - Código limpio y comentado, < 200 líneas
  ```

- **Explicación (Qué y por qué)**: Empecé con una estructura simple y de alcance bien delimitado para validar el menú de consola y el almacenamiento de información en un archivo JSON antes de añadir más lógica de interacción.
- **Iteración de ajuste**:
  - _Ajuste_: Los datos se cargaban inicialmente del código en cada inicio. Se ajustó para que la carga se hiciera dinámicamente de `prompts_db.json` una vez creado, usando el arreglo en código exclusivamente como semilla inicial de datos.

### Paso 2: Buscador y votaciones

- **Prompt utilizado**:

  ```text
  Itera sobre el siguiente código sin romper lo que ya funciona.
  Agrega:

  A) Opción 2 – Buscar prompt
     - Función pura: search_prompts(prompt_list: list, term: str) -> list
     - Busca en campos: name, example_prompt, description
     - Case-insensitive
     - Muestra qué campo coincidió
     - Deja un comentario TODO donde irá la Gemini Semantic Search API

  B) Opción 4 – Votar prompt
     - Muestra lista de prompts
     - Usuario elige número y tipo: [u]pvote / [d]ownvote
     - Actualiza campo 'votes'
     - Al listar prompts, ordenar por votes DESC

  No superes 200 líneas. Preserva las opciones 1-3 exactamente.
  ```

- **Explicación (Qué y por qué)**: Incorporamos la búsqueda y las votaciones. Se diseñó `search_prompts` como una función pura para aislar el núcleo lógico del menú de visualización, permitiendo en un futuro cambiar el motor de búsqueda fácilmente.
- **Iteración de ajuste**:
  - _Ajuste_: Al probar la búsqueda con textos reales, detectamos que las tildes y las mayúsculas bloqueaban coincidencias exactas. Solicitamos implementar una normalización de strings nativa (`unicodedata`) para hacer búsquedas robustas.

### Paso 3: Portapapeles, categorización estructurada y diseño visual (wikIA)

- **Prompt utilizado**:
  ```text
  Reorganiza el script wikIA para:
  1. Seleccionar un prompt desde la lista mediante su número para copiarlo automáticamente al portapapeles usando comandos nativos (pbcopy, clip, xclip), manejando excepciones si no están instalados.
  2. Cambiar la entrada de texto libre para "category" por una selección de menú numerada (Coding, Writing, Learning, Creative, Productivity, General) para evitar datos inconsistentes.
  3. Colorizar la salida de consola con códigos ANSI para mejorar la estética de la biblioteca.
  4. Mantener todo bajo 200 líneas de código.
  ```
- **Explicación (Qué y por qué)**: Evolucionamos el proyecto hacia una biblioteca de prompts más útil para el día a día. Incorporamos un sistema de selección mediante categorías predefinidas para evitar datos inconsistentes, añadimos compatibilidad con el portapapeles del sistema operativo y utilizamos colores ANSI para mejorar la experiencia visual dentro de la consola.
- **Iteración de ajuste**:
  - _Ajuste_: La copia fallaba en sistemas Linux sin utilidades de portapapeles. Se agregó el control de excepciones `FileNotFoundError` y un mensaje detallando la sugerencia de instalación (`apt install xclip`, `pacman`, `dnf`) según la distribución de Linux del usuario.

---

## Sobre el proceso real de iteración

Por esta razón, los prompts incluidos en este documento representan los hitos principales del proyecto que marcaron la evolución del mismo. En el desarrollo real, cada uno de estos prompts pasó por múltiples refinamientos, pruebas manuales y ajustes progresivos antes de llegar a una versión funcional. Además de los prompts documentados, realicé consultas adicionales para resolver errores específicos, mejorar la experiencia de usuario, validar decisiones de diseño y explorar diferentes alternativas de implementación.

Durante el proceso de desarrollo utilicé ChatGPT tanto como asistente técnico como agente creativo para generar ideas, analizar enfoques alternativos y ayudarme a comprender mejor algunos conceptos de programación. También recurrí a herramientas de apoyo para ingeniería de prompts, como PromptCowboy, recomendada durante el curso, la cual resultó especialmente útil para estructurar instrucciones más claras y obtener respuestas más consistentes.

Por esta razón, los prompts incluidos en este README representan los hitos principales del proyecto, pero no reflejan todas las interacciones que tuve durante el proceso de desarrollo.

---

## ¿Cómo lo probé y qué limitaciones encontré?

Hice varias pruebas manuales para asegurar que todo fuera robusto:

1. **Prueba de guardado**: Agregué un prompt de prueba, cerré la consola, volví a abrir el script y verifiqué que el nuevo prompt seguía ahí. Esto confirma que los datos se persisten correctamente en `prompts_db.json` y se cargan nuevamente al iniciar la aplicación.
2. **Prueba del portapapeles**: Ejecuté la opción de copiado y pegué el resultado en mi navegador para comprobar que el texto se transfería intacto.
3. **Manejo de errores**: Para los sistemas Linux que no tienen utilidades de portapapeles instaladas, verifiqué que la app capturara el fallo (`FileNotFoundError`) de forma silenciosa y ofreciera el texto directamente en pantalla para copiarlo manualmente.

---

## Aprendizajes y Reflexión Final

- **Trabajar con IA (Vibecoding)**: Es increíblemente rápido para generar estructuras de código, trabajar con archivos JSON, automatizar tareas repetitivas y resolver problemas técnicos específicos. Te ahorra buscar la sintaxis exacta de librerías nativas y te permite concentrarte en el diseño de la herramienta.
- **Los límites**: La IA puede generar soluciones funcionales rápidamente, pero no siempre aplica criterios de negocio, seguridad, mantenibilidad o buenas prácticas de desarrollo si estos requisitos no se especifican claramente en los prompts. Por ejemplo, si no le pides explícitamente que maneje errores de portapapeles o que separe la base de datos del código, o defines restricciones y criterios de calidad dentro de los prompts, te entregará un script plano que fallará ante cualquier imprevisto.
- **Qué domino y qué me falta**: Durante el desarrollo fui tomando decisiones sobre las funcionalidades, refinando los prompts y validando que cada cambio cumpliera con los objetivos del proyecto. Esto permitió comprender cómo interactúan los distintos componentes de la aplicación y cómo pequeños cambios en los requisitos afectan el comportamiento del sistema. Esto me permitio entender el flujo general del programa, el manejo de datos mediante archivos JSON, la lógica de búsqueda y votación, así como las consideraciones necesarias para trabajar con funcionalidades dependientes del sistema operativo, como el portapapeles.Sin embargo, todavía estoy fortaleciendo mis habilidades de programación y probablemente me tomaría más tiempo desarrollar una aplicación similar completamente desde cero sin apoyo de herramientas de IA. Como siguiente paso, me gustaría profundizar en Programación Orientada a Objetos (POO), estructuras de datos, patrones de diseño y buenas prácticas de desarrollo para construir aplicaciones más escalables, reutilizables y fáciles de mantener.
