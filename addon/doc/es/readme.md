# CW Master Pro — Entrenador accesible de código Morse para radioafición

- **Autor:** Melhym Quemel (`mpquemel@gmail.com`)
- **Versión:** 1.0.0
- **Compatibilidad:** NVDA 2026.1 a 2026.3.3 (64 bits, Windows, Python 3.13+)
- **Licencia:** Licencia Pública General de GNU v2 (GPL v2)
- **Página del proyecto:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)

---

## Índice de contenidos

- [1. Qué es CW Master Pro y a quién va dirigido](#índice-de-contenidos)
- [2. Inicio rápido](#1-qué-es-cw-master-pro-y-a-quién-va-dirigido)
- [3. La ventana de la estación de entrenamiento](#2-inicio-rápido)
- [4. Modos de entrenamiento: Transmisión, Recepción y método Koch](#3-la-ventana-de-la-estación-de-entrenamiento)
- [5. Temporización PARIS, método Farnsworth de la ARRL y audio con coseno alzado](#4-modos-de-entrenamiento-transmisión-recepción-y-método-koch)
- [6. Condiciones de banda: ruido QRN, desvanecimiento QSB y malas condiciones](#5-temporización-paris-método-farnsworth-de-la-arrl-y-audio-con-coseno-alzado)
- [7. Grupos de práctica aleatorios parametrizables](#6-condiciones-de-banda-ruido-qrn-desvanecimiento-qsb-y-malas-condiciones)
- [8. QSO de práctica, números de serie de concurso e indicativo de estación](#7-grupos-de-práctica-aleatorios-parametrizables)
- [9. Exportación de audio Morse a WAV](#8-qso-de-práctica-números-de-serie-de-concurso-e-indicativo-de-estación)
- [10. Referencia de atajos de teclado](#9-exportación-de-audio-morse-a-wav)
- [11. Estadísticas y preajustes guardados](#10-referencia-de-atajos-de-teclado)
- [12. Almacenamiento de datos y privacidad](#11-estadísticas-y-preajustes-guardados)
- [13. Solución de problemas y preguntas frecuentes](#12-almacenamiento-de-datos-y-privacidad)
- [14. Licencia y créditos](#13-solución-de-problemas-y-preguntas-frecuentes)

---

## 1. Qué es CW Master Pro y a quién va dirigido

CW Master Pro es un entrenador accesible de código Morse (CW) y sintetizador de audio PCM escrito íntegramente en Python, diseñado específicamente para el lector de pantalla NVDA. Cada flujo de trabajo —desde escuchar código Morse limpio con envolvente de coseno alzado, hasta realizar ejercicios de copia auditiva a ciegas con puntuación carácter por carácter, avanzar por las 40 lecciones del método Koch, practicar QSO realistas de radioafición y exportar pistas de práctica en formato WAV— está diseñado para funcionar con fluidez mediante teclado, voz y Braille.

CW Master Pro está diseñado para:

- **Radioaficionados ciegos y con discapacidad visual** que aprenden CW desde cero, desarrollan la velocidad de copia mental o se preparan para concursos bajo ruido realista de bandas de HF (QRN) y desvanecimiento ionosférico (QSB).
- **Entusiastas del código Morse videntes y ciegos** que buscan una estación de CW ligera y sin dependencias dentro de NVDA, con temporización PARIS matemáticamente exacta y espaciado Farnsworth oficial de la ARRL.
- **Instructores y formadores de radioclubes** que desean generar textos de práctica personalizados, grupos de caracteres aleatorios y archivos WAV de 44100 Hz para escuchar sin conexión.

### Requisitos del sistema

- **Lector de pantalla:** NVDA `2026.1` a `2026.3.3` (64 bits, Python 3.13+).
- **Sistema operativo:** Microsoft Windows (64 bits, coincidiendo con tu instalación de NVDA).
- **Sin dependencias externas:** El codificador Morse, el sintetizador de audio PCM, el gestor de sesiones y el exportador WAV están escritos al 100% con la biblioteca estándar de Python puro. No se requiere acceso a Internet ni paquetes externos.

### Instalación

#### Instalación desde la Tienda de complementos de NVDA

1. Abre el menú de NVDA pulsando `NVDA+N`.
2. Ve a **Herramientas** y selecciona **Tienda de complementos...**.
3. Cambia a la pestaña **Complementos disponibles**, busca `cwMaster` o `CW Master Pro` y selecciona **CW Master Pro**.
4. Activa **Instalar**, espera a que finalice la descarga y reinicia NVDA cuando se te indique.

#### Instalación desde un archivo `.nvda-addon`

1. Descarga `cwMaster-1.0.0.nvda-addon` en una carpeta de fácil acceso.
2. Abre el archivo directamente desde el Explorador de archivos pulsando `Enter`, **o** abre **menú de NVDA → Herramientas → Tienda de complementos...**, activa **Instalar desde fuente externa...** y selecciona `cwMaster-1.0.0.nvda-addon`.
3. Confirma la instalación activando **Sí** y luego reinicia NVDA para que se carguen el complemento, la entrada del menú Herramientas, el panel de opciones y el atajo de teclado.

---

## 2. Inicio rápido

Sigue estos pasos para escuchar tu primera transmisión en código Morse en menos de un minuto:

1. Pulsa `NVDA+Alt+Shift+M` desde cualquier lugar de Windows, **o** abre **menú de NVDA (`NVDA+N`) → Herramientas → CW Master Pro...**.
2. Se abrirá la ventana **CW Master Pro - Estación de entrenamiento de código Morse** con el foco del teclado directamente en el cuadro **Texto a transmitir:**.
3. Escribe una frase de práctica, por ejemplo `CQ CQ DE W1AW K`, o pulsa `Ctrl+G` para generar grupos de práctica aleatorios al instante.
4. Pulsa `F5` (o activa **Reproducir (F5)**) para sintetizar y escuchar el audio Morse. NVDA anunciará `Transmitting (X.X seconds).` y comenzará la reproducción.
5. Pulsa `F6` (o activa **Detener (F6)**) en cualquier momento para detener la reproducción de inmediato.
6. Pulsa `F7` para reducir la velocidad en 2 WPM o `F8` para aumentarla en 2 WPM, y pulsa `Esc` (o activa **Cerrar**) al terminar; tus preferencias se guardan automáticamente.

---

## 3. La ventana de la estación de entrenamiento

Al abrirse el cuadro de diálogo **CW Master Pro - Estación de entrenamiento de código Morse**, el foco se sitúa en **Texto a transmitir:**. Puedes desplazarte por todos los controles con `Tab` y `Shift+Tab`, o saltar directamente utilizando las teclas mnemónicas estándar `Alt` de Windows.

### Controles por sección

| Control | Rango / Opciones | Finalidad |
|---|---|---|
| `Training mode:` | `Transmit`, `Receive (listening copy)`, `Koch method` | Selecciona el flujo de entrenamiento activo. Al cambiar a `Koch method` se selecciona automáticamente `Current Koch lesson` como alfabeto. |
| `Mask text (blind copy)` | Casilla de verificación (desmarcada por defecto) | Oculta el texto transmitido en `Text to transmit:` (mostrando `[Hidden in blind copy mode]` y bloqueando la edición) en modo `Receive` o `Koch` para que la voz y el Braille no revelen la respuesta. |
| `Text to transmit:` | Cuadro de texto multilínea | Texto de origen que se sintetizará, o marcador oculto durante la copia a ciegas. Recibe el foco inicial al abrir la ventana. |
| `Your copied text (Receive / Koch):` | Cuadro de texto multilínea | Donde escribes lo que escuchas de oído durante los ejercicios de Recepción y Koch. |
| `Check Answer` | Botón | Evalúa tu texto copiado frente al texto transmitido, anuncia el informe de precisión, actualiza las mejores puntuaciones de Koch y registra la sesión. |
| `Start Lesson` | Botón | Cambia al modo Koch, genera grupos para la lección Koch actual, enfoca el cuadro de texto copiado, anuncia los caracteres de la lección e inicia la reproducción automáticamente. |
| `Next Lesson` | Botón | Avanza a la siguiente lección de Koch (hasta la lección 40), guarda el progreso y anuncia sus caracteres. |
| `Previous Lesson` | Botón | Retrocede a la lección anterior de Koch (hasta la lección 1), guarda el progreso y anuncia sus caracteres. |
| Etiqueta de estado de Koch | Texto de solo lectura | Muestra `Lesson N/40: <chars> (Best: X%)` para la lección Koch activa. |
| `Groups:` | `1` a `100` (por defecto `20`) | Número de grupos de práctica aleatorios generados por **Generar grupos** o **Iniciar lección**. |
| `Size:` | `1` a `8` (por defecto `5`) | Número de caracteres dentro de cada grupo generado. |
| `Alphabet:` | 5 conjuntos de caracteres (por defecto `Letters (A-Z)`) | Selecciona de qué caracteres toma elementos **Generar grupos**. |
| `Generate Groups (Ctrl+G)` | Botón | Genera grupos de práctica aleatorios usando la cantidad, el tamaño y el alfabeto seleccionados, y limpia el cuadro de texto copiado. |
| `Practice QSO` | Botón | Genera un QSO de CW realista de radioafición, o un intercambio de concurso si `Contest serial` está marcada. |
| `Contest serial` | Casilla de verificación (desmarcada por defecto) | Cuando está marcada, **QSO de práctica** genera intercambios de concurso con un número de serie secuencial de 3 dígitos (`599 001`, `599 002`, ...). |
| `Save Preset (Ctrl+S)` | Botón | Solicita un nombre y guarda el texto actual como un preajuste reutilizable. |
| `Manage Presets...` | Botón | Abre el cuadro de diálogo **Gestionar preajustes de CW** para cargar o eliminar preajustes guardados. |
| `Char WPM:` | `5` a `60` (por defecto `20`) | Velocidad de carácter en palabras por minuto (determina la duración individual de puntos y rayas). |
| `Farnsworth WPM:` | `5` a `60` (por defecto `12`) | Velocidad efectiva global de palabra mediante espaciado Farnsworth de la ARRL cuando se configura por debajo de `Char WPM`. |
| `Tone (Hz):` | `300` a `1200` (por defecto `700`) | Frecuencia del tono de audio CW en hercios. |
| `Volume (%):` | `0` a `100` (por defecto `80`) | Porcentaje de amplitud de salida del audio CW sintetizado. |
| `QRN / Noise (%):` | `0` a `100` (por defecto `0`) | Nivel de fondo de ruido blanco atmosférico. |
| `QSB fading` | Casilla de verificación (desmarcada por defecto) | Activa el desvanecimiento ionosférico sinusoidal continuo de la señal. |
| `QSB period (s):` | `1` a `30` (por defecto `6`) | Duración en segundos de un ciclo completo de desvanecimiento QSB. |
| `Poor Conditions` | Botón | Alterna con un clic entre malas condiciones de HF simuladas (`QRN 40%` + `QSB` activado) y condiciones limpias (`QRN 0%`, `QSB` desactivado). |
| `WPM Down (F7)` | Botón | Disminuye `Char WPM` en `2` (mínimo `5`) y anuncia la nueva velocidad. |
| `WPM Up (F8)` | Botón | Aumenta `Char WPM` en `2` (máximo `60`) y anuncia la nueva velocidad. |
| `Play (F5)` | Botón | Sintetiza y reproduce el texto de `Text to transmit:` a través de `WavePlayer` de NVDA. |
| `Stop (F6)` | Botón | Cancela inmediatamente cualquier síntesis activa y detiene la reproducción. |
| `Export WAV...` | Botón | Transmite el audio Morse sintetizado en flujo continuo a un archivo `.wav` mono de 16 bits a 44100 Hz. |
| `Statistics...` | Botón | Abre el cuadro de diálogo **CW Master Pro - Estadísticas**, que muestra los totales acumulados y las últimas 10 sesiones. |
| `Settings...` | Botón | Guarda los ajustes actuales y abre **Opciones de NVDA → CW Master Pro**. |
| `Help (F1)` | Botón | Abre este manual (`readme.html`) en tu navegador predeterminado. |
| `Close` | Botón | Detiene la reproducción, guarda todas las preferencias y cierra la ventana. |

---

## 4. Modos de entrenamiento: Transmisión, Recepción y método Koch

CW Master Pro ofrece tres modos de entrenamiento estructurados seleccionables en **Modo de entrenamiento:**.

### Modo Transmisión

Usa **Transmisión** para escuchar cualquier texto que introduzcas, cargues desde un preajuste o generes con **Generar grupos** o **QSO de práctica**. En el modo Transmisión, **Texto a transmitir:** es siempre visible y editable. Cuando la reproducción termina con normalidad, la duración y la velocidad de la sesión se registran en **Estadísticas...**.

### Modo Recepción (copia auditiva)

Usa **Recepción (copia auditiva)** para poner a prueba tu oído y medir tu precisión de copia:

1. Selecciona `Receive (listening copy)` en **Modo de entrenamiento:**.
2. Opcionalmente, marca **Ocultar texto (copia a ciegas)** para que el texto transmitido se sustituya por `[Hidden in blind copy mode]` en el cuadro de origen y no pueda ser leído accidentalmente por la voz o el Braille de NVDA.
3. Genera grupos de práctica (`Ctrl+G`), genera un **QSO de práctica** o carga un preajuste. Cuando la copia a ciegas está activa, el foco pasa automáticamente a **Texto copiado (Recepción / Koch):**.
4. Pulsa `F5` para reproducir. El modo Recepción añade un breve silencio inicial de 350 ms para que el anuncio de voz de NVDA no se solape con el primer carácter Morse.
5. Escribe lo que escuches en **Texto copiado (Recepción / Koch):** (las mayúsculas, minúsculas y espacios no afectan a la puntuación).
6. Activa **Comprobar respuesta**. CW Master Pro alinea tu texto con el texto transmitido mediante emparejamiento de secuencias (de modo que omitir una sola letra no penaliza a todas las letras siguientes, mientras que los caracteres extra insertados sí se penalizan adecuadamente) y anuncia: `You copied X of Y characters correctly, Z percent.`. El resultado se guarda en **Estadísticas...**.

### Método Koch (40 lecciones progresivas)

El **método Koch** enseña el código Morse a velocidad de carácter completa (normalmente `20 WPM`) desde el primer día para que reconozcas el ritmo de cada carácter por su sonido en lugar de contar puntos y rayas.

- **40 lecciones progresivas (secuencia G4FON / LCWO):** La lección 1 comienza con 2 caracteres (`K M`). Cada lección posterior añade 1 carácter nuevo hasta que la lección 40 cubre los 41 caracteres:

```
Lesson 1:  K M
Order:     K M R S U A P T L O W I . N J E F 0 Y ,
           V G 5 / Q 9 Z H 3 8 B ? 4 2 7 C 1 D 6 X =
```

- **Inicio de una lección:** Activa **Iniciar lección**. CW Master Pro detiene cualquier audio activo, cambia a `Koch method` y `Current Koch lesson`, genera grupos con tus valores actuales de **Grupos:** y **Tamaño:**, borra y enfoca **Texto copiado (Recepción / Koch):**, anuncia `Lesson N: <chars>` e inicia la reproducción automáticamente tras un silencio inicial de 350 ms.
- **Criterio de avance del 90%:** Tras escribir lo que has copiado, activa **Comprobar respuesta**. Si tu precisión es del **90% o superior**, NVDA anuncia `Lesson N passed! You may advance to lesson N+1.` (o `Final lesson 40 mastered!` en la lección 40). Si es inferior al 90%, NVDA te anima con `Reach 90 percent to advance.`.
- **Navegación manual entre lecciones:** El avance nunca se impone sin tu consentimiento. Usa **Lección siguiente** y **Lección anterior** siempre que estés preparado para subir de nivel o repasar una lección anterior. Tu lección actual y la mejor precisión de cada lección se guardan automáticamente en `koch_progress.json`.

---

## 5. Temporización PARIS, método Farnsworth de la ARRL y audio con coseno alzado

### Estándar exacto de temporización PARIS

CW Master Pro implementa el estándar internacional de temporización **PARIS**, en el que la palabra de referencia `PARIS ` equivale exactamente a **50 unidades de punto** (31 unidades de tonos y espacios intracarácter más 19 unidades de espacios intercarácter y entre palabras):

- **Punto (dit):** `1200 / Char WPM` milisegundos (por ejemplo, `60 ms` a `20 WPM`).
- **Raya (dah):** `3` unidades de punto (`180 ms` a `20 WPM`).
- **Espacio intracarácter** (entre puntos y rayas del mismo carácter): `1` unidad de punto.
- **Espacio intercarácter** (entre caracteres de la misma palabra): `3` unidades de punto.
- **Espacio entre palabras** (entre palabras): `7` unidades de punto.

### Método Farnsworth oficial de la ARRL (W1NJM)

Cuando **Farnsworth WPM** se establece por debajo de **Char WPM**, cada letra individual se sigue enviando con el ritmo nítido de **Char WPM**, mientras que los silencios entre caracteres y entre palabras se alargan proporcionalmente para que la velocidad global de palabras sea exactamente **Farnsworth WPM**:

- **Margen de espaciado adicional por palabra PARIS:** `Ta = (60000 / Farnsworth WPM) - (37200 / Char WPM)` milisegundos.
- **Espacio intercarácter alargado:** `3 * Ta / 19` ms.
- **Espacio entre palabras alargado:** `7 * Ta / 19` ms.

**Ejemplo práctico (`20/10` WPM):** Con `Char WPM = 20` y `Farnsworth WPM = 10`, cada punto dura `60 ms` (ritmo de carácter de 20 WPM), `Ta = 6000 - 1860 = 4140 ms`, los espacios intercarácter se alargan a `653.7 ms` y los espacios entre palabras se alargan a `1525.3 ms`, ofreciendo una velocidad efectiva exacta de **10 WPM**. Cuando `Farnsworth WPM` es igual o superior a `Char WPM`, se utiliza el espaciado PARIS estándar a `Char WPM`.

### Envolvente de coseno alzado sin chasquidos

Las ondas senoidales conmutadas de forma brusca producen molestos chasquidos audibles ("clics de manipulación") al principio y al final de cada punto y raya. CW Master Pro da forma a cada tono con una rampa suave de ataque y caída de **coseno alzado** (semiventana `cos^2` / Hann) de 5 ms, ajustada automáticamente a velocidades altas de WPM para que cada tono comience y termine suavemente en amplitud cero.

### Caracteres Morse, prosigns y acentos admitidos

CW Master Pro implementa la tabla completa de código Morse internacional **ITU-R M.1677-1**:

- **Letras y dígitos:** `A–Z` y `0–9`.
- **18 signos de puntuación estándar:** `. , ? ' ! / ( ) & : ; = + - _ " $ @`.
- **9 prosigns entre corchetes angulares** enviados como secuencias ininterrumpidas sin espaciado intercarácter: `<AR>`, `<SK>`, `<VA>`, `<BT>`, `<KN>`, `<AS>`, `<BK>`, `<SOS>` y `<HH>`.
- **13 caracteres CW latinos acentuados:** `À`, `Å`, `Ä`, `Æ`, `Ç`, `Ć`, `É`, `È`, `Ñ`, `Ö`, `Ø`, `Ü` y `ß`. El resto de letras latinas acentuadas se convierten automáticamente a su letra ASCII base; los símbolos no admitidos se omiten limpiamente.

---

## 6. Condiciones de banda: ruido QRN, desvanecimiento QSB y malas condiciones

Las bandas reales de HF en radioafición rara vez están silenciosas. CW Master Pro te permite entrenar el oído para la copia en condiciones reales:

- **QRN / Ruido (%) (`0–100%`):** Mezcla estática atmosférica blanca continua realista tanto en los tonos como en los espacios mediante un banco aleatorio preescalado con pasos irregulares para que nunca escuches repeticiones artificiales. Establécelo en `0%` para obtener un audio limpio de estudio.
- **Desvanecimiento QSB y Periodo QSB (s) (`1–30` s, por defecto `6` s):** Aplica un desvanecimiento ionosférico sinusoidal suave a toda la transmisión, haciendo oscilar suavemente la amplitud de la señal entre `10%` y `100%` a lo largo del periodo de ciclo configurado.
- **Botón rápido Malas condiciones:** Activa **Malas condiciones** para cambiar de inmediato a condiciones exigentes de HF (**40% de QRN** más **desvanecimiento QSB activado**). Activa **Malas condiciones** una segunda vez para restaurar condiciones limpias de banda (**QRN 0%**, **QSB desactivado**).

---

## 7. Grupos de práctica aleatorios parametrizables

Usa el generador de grupos para crear ejercicios aleatorios ilimitados adaptados a tu objetivo actual:

- **Grupos:** Elige entre `1` y `100` grupos (por defecto `20`).
- **Tamaño:** Elige entre `1` y `8` caracteres por grupo (por defecto `5`).
- **Alfabeto:** Elige entre cinco conjuntos de caracteres:
  - `Letters (A-Z)` — alfabeto inglés en mayúsculas.
  - `Numbers (0-9)` — solo dígitos, ideal para controles RST y números de serie.
  - `Letters and numbers` — mezcla alfanumérica para entrenar indicativos.
  - `Letters, numbers, and punctuation` — `A–Z`, `0–9`, más `.,?/=+-@`.
  - `Current Koch lesson` — restringe los grupos estrictamente a los caracteres de tu lección Koch activa (se aplica automáticamente siempre que `Training mode` sea `Koch method`).

Pulsa `Ctrl+G` o activa **Generar grupos (Ctrl+G)** para generar un nuevo ejercicio. NVDA anunciará `Generated N groups of M characters.`.

---

## 8. QSO de práctica, números de serie de concurso e indicativo de estación

CW Master Pro puede generar intercambios realistas de radioafición en el aire con un solo botón:

- **QSO de práctica estándar:** Deja **Número de serie de concurso** desmarcada y activa **QSO de práctica**. CW Master Pro genera intercambios realistas con `CQ`, `CQ DX`, indicativos DX, controles RST (`599`, `589`, `579`, `559`), nombres de operadores, ciudades QTH, equipos, `73` y prosigns (`<KN>`, `<BT>`, `<AR>`, `<SK>`). NVDA anunciará `Practice QSO generated with <callsign>.`.
- **QSO de concurso con números de serie secuenciales:** Marca **Número de serie de concurso** y activa **QSO de práctica** para generar intercambios de concurso que contienen un número de serie secuencial de 3 dígitos con ceros a la izquierda (por ejemplo, `TEST DE W1AW 599 001 001 BK`). Cada QSO de concurso incrementa y guarda automáticamente el siguiente número de serie (`001`, `002`, `003`, ...), y NVDA anunciará `Contest QSO generated with serial NNN.`.
- **Indicativo de estación (opcional):** Abre **menú de NVDA → Preferencias → Opciones → CW Master Pro** (o activa **Opciones...** en la ventana del entrenador) e introduce tu indicativo en **Indicativo de estación (opcional):** (sugerencia: `e.g., W1AW`). Por defecto, este campo está **vacío** y los QSO de práctica utilizan el marcador neutro `TEST` hasta que introduzcas tu propio indicativo.

### Referencia del panel de opciones de NVDA

Todos los valores predeterminados también pueden configurarse en **Opciones de NVDA → CW Master Pro**:

| Opción | Valor predeterminado | Rango / Opciones |
|---|---|---|
| `Station callsign (optional):` | Vacío (`""`) | Hasta 16 caracteres alfanuméricos en mayúsculas / `/` / `-` |
| `Character WPM:` | `20` | `5` a `60` |
| `Farnsworth WPM:` | `12` | `5` a `60` |
| `Tone pitch (Hz):` | `700` | `300` a `1200` |
| `Volume (%):` | `80` | `0` a `100` |
| `QRN / Noise (%):` | `0` | `0` a `100` |
| `Enable QSB fading` | Desmarcada | Marcada / Desmarcada |
| `QSB fading period (seconds):` | `6` | `1` a `30` |
| `Default group count:` | `20` | `1` a `100` |
| `Default group size:` | `5` | `1` a `8` |
| `Default character set:` | `Letters (A-Z)` | 5 conjuntos de caracteres |
| `Next contest serial number:` | `1` | `1` a `99999` |
| `Mask transmitted text in receive mode (blind copy)` | Desmarcada | Marcada / Desmarcada |

---

## 9. Exportación de audio Morse a WAV

Puedes guardar cualquier texto introducido, generado o preajustado como un archivo de audio estándar para practicar en un teléfono, reproductor MP3 o editor de audio:

1. Introduce o genera tu texto de práctica y configura la velocidad, el tono, el volumen, QRN y QSB según desees.
2. Activa **Exportar WAV...**, elige un nombre de archivo de destino y confirma.
3. NVDA anuncia `Exporting WAV file...` mientras CW Master Pro genera el audio en un hilo en segundo plano y anuncia `WAV file exported successfully.` al finalizar.

### Especificación de audio y seguridad

- **Formato:** RIFF WAVE estándar, `44100 Hz`, mono (1 canal), PCM con signo de 16 bits (`s16le`).
- **Escritura en flujo y atómica:** El audio se escribe bloque a bloque en un archivo temporal y se renombra de forma atómica al finalizar, por lo que incluso los ejercicios largos consumen muy poca memoria y cerrar el cuadro de diálogo cancela la exportación de forma limpia sin dejar un archivo dañado.
- **Protección en escritorio seguro:** La exportación de archivos WAV se desactiva automáticamente en el escritorio seguro de Windows.

---

## 10. Referencia de atajos de teclado

### Atajos globales de NVDA

| Atajo | Acción | Notas |
|---|---|---|
| `NVDA+Alt+Shift+M` | Abrir la ventana del entrenador de código Morse CW Master Pro | Verificado sin conflictos en NVDA `2026.3.3`. Si ya está abierta, la trae al frente y le da el foco. |
| *(Sin asignar por defecto)* | Abrir las opciones de CW Master Pro | Asigna cualquier atajo personalizado en **menú de NVDA → Preferencias → Gestos de entrada → CW Master Pro**. |

### Atajos de la ventana del entrenador

Todos los atajos de la ventana funcionan con independencia del control que tenga el foco dentro de **CW Master Pro - Estación de entrenamiento de código Morse**:

| Atajo | Acción |
|---|---|
| `F5` | Reproducir / transmitir el texto actual |
| `F6` | Detener la reproducción de audio de inmediato |
| `F7` | Bajar WPM — disminuir los WPM de carácter en `2` |
| `F8` | Subir WPM — aumentar los WPM de carácter en `2` |
| `Ctrl+G` | Generar grupos de práctica aleatorios |
| `Ctrl+S` | Guardar el texto actual como un preajuste con nombre |
| `F1` | Abrir la documentación de ayuda (`readme.html`) |
| `Esc` | Detener la reproducción, guardar las opciones y cerrar la ventana |

---

## 11. Estadísticas y preajustes guardados

### Estadísticas de sesiones

Activa **Estadísticas...** para abrir **CW Master Pro - Estadísticas**:

- **Línea de resumen acumulado:** Muestra `Total sessions`, `Average accuracy`, `Best speed` (WPM) y `Total practice` (segundos) de todas las sesiones registradas (se conservan internamente hasta 500 sesiones).
- **Sesiones recientes (últimas 10):** Tabla de informe accesible que muestra las 10 sesiones más recientes (la más reciente primero) con las columnas **Fecha**, **Modo** (incluyendo `Koch L<N>` para ejercicios de Koch), **WPM** (`Char/Farnsworth`), **Precisión** (`correct/total (pct%)`, o `N/A` para sesiones de Transmisión) y **Duración**.
- **Borrar historial:** Borra todas las estadísticas registradas tras un cuadro de diálogo accesible de confirmación Sí/No.

### Preajustes de texto guardados

- **Guardar un preajuste:** Pulsa `Ctrl+S` o activa **Guardar preajuste (Ctrl+S)**, introduce un nombre descriptivo (por ejemplo, `CQ DX Call` o `My Callsign`) y pulsa `Enter`.
- **Cargar o eliminar un preajuste:** Activa **Gestionar preajustes...** para abrir **Gestionar preajustes de CW**. Selecciona un preajuste en **Preajustes guardados:** y activa **Cargar** para colocarlo en el entrenador, o activa **Eliminar** (con confirmación Sí/No) para borrarlo permanentemente.

---

## 12. Almacenamiento de datos y privacidad

### Dónde se almacenan tus datos

Todas las opciones y datos del usuario permanecen dentro del propio directorio de configuración de NVDA (`<configPath>`: `%APPDATA%\nvda\` en NVDA instalado, o `<NVDA portable folder>\userConfig\` en copias portables):

| Ubicación | Contenido |
|---|---|
| `config.conf["cwmaster"]` | Preferencias escalares del usuario (registradas mediante `config.configSections` en NVDA `2026.3+` y `config.conf.spec` en NVDA `2026.1`–`2026.2`). |
| `<configPath>\cwmaster\config.json` | Copia de seguridad/respaldo atómica en JSON de tus preferencias escalares. |
| `<configPath>\cwmaster\koch_progress.json` | Número de lección Koch actual (`1–40`) y mejor puntuación de precisión por lección. |
| `<configPath>\cwmaster\stats.json` | Historial de sesiones de entrenamiento (hasta 500 registros). |
| `<configPath>\cwMaster_presets.json` | Preajustes de texto CW guardados con nombre. |

### Privacidad, seguridad y desinstalación

- **100% sin conexión:** CW Master Pro no realiza ninguna petición de red ni envía telemetría alguna.
- **Seguridad en modo de solo lectura y escritorio seguro:** Las escrituras en disco respetan `NVDAState.shouldWriteToDisk()`, y la exportación WAV y la ayuda en navegador externo se desactivan automáticamente en el escritorio seguro de Windows.
- **Conservación de datos al desinstalar:** Al desinstalar CW Master Pro se elimina limpiamente el registro de su sección de configuración y **nunca** se borran de forma silenciosa tus archivos de preajustes, progreso de Koch ni estadísticas.

---

## 13. Solución de problemas y preguntas frecuentes

### Pulso Reproducir (F5) y no oigo nada

1. Comprueba **Volumen (%)** en la ventana del entrenador (debe ser mayor que `0`, por defecto `80`).
2. Comprueba **Tono (Hz)** (prueba con `700 Hz`, justo en el centro del espectro auditivo humano).
3. Asegúrate de que tu texto contenga caracteres Morse válidos (`A–Z`, `0–9`, signos de puntuación admitidos o prosigns). De lo contrario, NVDA anunciará `No transmittable Morse characters found.`.
4. Comprueba el dispositivo de salida de audio seleccionado en NVDA y el Mezclador de volumen de Windows; CW Master Pro reproduce el audio a través de `WavePlayer` de NVDA (`AudioPurpose.SOUNDS`).

### El audio se detiene antes de tiempo, se solapa o no vuelve a iniciarse una segunda vez

CW Master Pro impide las transmisiones solapadas: si el audio ya se está reproduciendo y pulsas `F5`, NVDA anuncia `Playback is already in progress. Press F6 to stop.`. Pulsa primero `F6` para cancelar la reproducción de inmediato y luego pulsa `F5` de nuevo.

### ¿Por qué el texto en "Texto a transmitir:" no se lee en voz alta o muestra "[Hidden in blind copy mode]"?

Tienes marcada la casilla **Ocultar texto (copia a ciegas)** mientras estás en modo **Recepción (copia auditiva)** o **Método Koch**. Esto oculta intencionadamente la respuesta para que puedas copiar estrictamente de oído. Desmarca **Ocultar texto (copia a ciegas)** o cambia al modo **Transmisión** siempre que quieras leer o editar directamente el texto de origen.

### ¿Cómo funciona CW Master Pro con NVDA 2026.1 a 2026.3.3?

CW Master Pro 1.0.0 está diseñado específicamente para NVDA de 64 bits `2026.1`–`2026.3.3` (Python 3.13+). Utiliza `config.configSections` automáticamente en NVDA `2026.3+`, recurre limpiamente a `config.conf.spec` en NVDA `2026.1`/`2026.2`, utiliza confirmaciones modernas mediante `gui.message.MessageDialog` y emplea el atajo global sin conflictos `NVDA+Alt+Shift+M`.

### ¿Por qué no cambia la velocidad Farnsworth cuando establezco Farnsworth WPM por encima de Char WPM?

Por definición, el espaciado Farnsworth solo reduce la velocidad de los espacios entre caracteres y palabras cuando `Farnsworth WPM` es **inferior** a `Char WPM`. Si `Farnsworth WPM` es igual o superior a `Char WPM`, se utiliza la temporización PARIS estándar a `Char WPM`.

### ¿Por qué no puedo exportar archivos WAV ni abrir la Ayuda en la pantalla de bloqueo o en un aviso del UAC?

Por seguridad, NVDA restringe los cuadros de diálogo de archivos externos y la apertura del navegador en el escritorio seguro de Windows. Vuelve a tu sesión de escritorio normal para exportar archivos WAV o consultar la ayuda en tu navegador.

---

## 14. Licencia y créditos

- **Autor:** Melhym Quemel (`mpquemel@gmail.com`)
- **Versión:** 1.0.0
- **Página del proyecto:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)
- **Estándares y métodos implementados:** Código Morse internacional ITU-R M.1677-1, temporización Farnsworth oficial de la ARRL (W1NJM) y la secuencia clásica de caracteres de Koch de 40 lecciones de G4FON / LCWO.
- **Licencia:** CW Master Pro es software libre distribuido bajo la **Licencia Pública General de GNU versión 2 (GPL v2)**. Consulta el archivo `LICENSE` incluido con el complemento o visita [https://www.gnu.org/licenses/gpl-2.0.html](https://www.gnu.org/licenses/gpl-2.0.html).
