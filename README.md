<<<<<<< HEAD
# HikkoraBot 

Bot de Telegram que responde preguntas sobre administración de proyectos de software (Scrum, planificación, riesgos, cronogramas, roles) usando ejemplos de **Hikkora**, una app móvil para registrar rutas de senderismo y ascensos a volcanes en Centroamérica.

**Autor:** Carlos Fuentes  
**Universidad:** CEUTEC  
**Clase:** Ingenieria de Software
**Catedrático:** Ingeniero Nones
**Demo:** 

---

## 1. ¿Qué hace este proyecto?

HikkoraBot recibe preguntas por Telegram, las envía a un modelo de lenguaje (Google Gemini) con instrucciones y preguntas frecuentes sobre administración de proyectos, y devuelve la respuesta al usuario en español, de forma breve y clara.

Ejemplos de preguntas que responde:

- ¿Qué es Scrum?
- ¿Cómo gestiono los riesgos de un proyecto?
- ¿Qué es un MVP y cómo se aplica a Hikkora?
- ¿Cómo armo un cronograma?

Si le preguntan algo fuera del tema, responde con amabilidad que solo ayuda con administración de proyectos.

## 2. Tecnologías utilizadas

| Herramienta | Para qué se usa |
|---|---|
| Python 3.10 o superior | Lenguaje del bot |
| python-telegram-bot | Conexión con la API de Telegram |
| Google Gemini API (google-genai) | Modelo de IA que genera las respuestas |
| python-dotenv | Leer las claves desde el archivo `.env` |
| Git y GitHub | Control de versiones y entrega del código |
| VS Code | Editor de código |

**¿Por qué Gemini?** Tiene una capa gratuita suficiente para un proyecto academico, responde bien en español y su SDK en Python es sencillo.

## 3. Estructura del proyecto

```
hikkora-bot/
├── bot.py                  # Programa principal del bot
├── requirements.txt        # Libreras del bot
├── .env                    # Claves secreta
├── .env.example            # Plantilla de variables de entorno
├── .gitignore
├── README.md               # Este documento
├── prompts/
│   └── system_prompt.txt   # Instrucciones y personalidad del bot
├── data/
│   └── faq.md              # Preguntas frecuentes de referencia
└── docs/
    
```

## 4. Cómo funciona (arquitectura)

```
Usuario en Telegram
        │  (escribe una pregunta)
        ▼
   API de Telegram
        │
        ▼
   bot.py (Python)  ──► arma las instrucciones (system_prompt + faq)
        │
        ▼
   API de Google Gemini  ──► genera la respuesta
        │
        ▼
   bot.py  ──► envía la respuesta
        │
        ▼
Usuario en Telegram
```

El bot usa el método **polling**: el programa consulta a Telegram constantemente si hay mensajes nuevos, por lo que no necesita un servidor público ni configurar webhooks.

## 5. Como se configuro la IA

La IA no se entrenó desde cero. Se **configuró** con dos elementos, que es la forma practica y gratuita de especializar un modelo:

### 5.1 System prompt (`prompts/system_prompt.txt`)
Define quién es el bot y cómo debe comportarse:

- Su rol: asistente de administración de proyectos de software.
- Idioma y tono: español, amable y claro.
- Longitud: máximo 150 palabras por respuesta.
- Contexto: usa a Hikkora como ejemplo.
- Límites: si la pregunta no es del tema, lo dice con amabilidad; si preguntan por seguridad en rutas o volcanes, aclara que no es una fuente oficial; no inventa datos.

### 5.2 Preguntas frecuentes (`data/faq.md`)
Conjunto de preguntas y respuestas sobre Scrum, backlog, riesgos, cronogramas, reunión diaria, alcance, MVP, avance del proyecto, rol del Scrum Master y diferencias entre Scrum y Kanban. Se agrega al prompt como referencia para que las respuestas sigan buenas prácticas de gestión de proyectos.

### 5.3 Parametros del modelo

| Parámetro | Valor | Motivo |
|---|---|---|
| `temperature` | 0.4 | Respuestas más consistentes y menos inventadas |
| `max_output_tokens` | 800 | Respuestas cortas que caben en un mensaje de Telegram |

### 5.4 Camo ajustar las respuestas
1. Hacer preguntas de prueba al bot.
2. Si una respuesta es incorrecta o muy larga, modificar `system_prompt.txt` o agregar la pregunta correcta en `faq.md`.
3. Reiniciar el bot y probar de nuevo.

## 6. Como se realiza la integracion con Telegram

1. Se crea el bot con **@BotFather** (`/newbot`), que entrega un token.
2. El token se guarda en el archivo `.env` como `TELEGRAM_TOKEN`.
3. En `bot.py` se registran tres manejadores:
   - `/start`: mensaje de bienvenida.
   - `/ayuda`: ejemplos de preguntas.
   - Cualquier mensaje de texto: se envía a la IA y se responde.
4. La función `preguntar_ia()` llama al endpoint de Gemini (`generate_content`) con el mensaje del usuario y las instrucciones del bot.
5. La respuesta se devuelve al chat. Si ocurre un error, el bot avisa con un mensaje amable y registra el problema en la consola.

## 7. Requisitos previos

- Python 3.10 o superior.
- Una cuenta de Telegram.
- Una API key de Google AI Studio (gratis): https://aistudio.google.com
- Git (opcional, para clonar el repositorio).

## 8. Instalación y ejecución

```powershell
# 1. Clonar el repositorio
git clone https://github.com/[TU_USUARIO]/hikkora-bot.git
cd hikkora-bot

# 2. Crear y activar el entorno virtual (Windows)
python -m venv venv
.\venv\Scripts\Activate.ps1

# 3. Instalar las librerías
pip install -r requirements.txt

# 4. Crear el archivo .env a partir de la plantilla y llenar las claves
copy .env.example .env

# 5. Ejecutar el bot
python bot.py
```

Si PowerShell bloquea la activación del entorno, ejecutar una sola vez:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

### Variables de entorno (`.env`)

| Variable | Descripción |
|---|---|
| `TELEGRAM_TOKEN` | Token entregado por @BotFather |
| `GEMINI_API_KEY` | Clave de la API de Google AI Studio |
| `GEMINI_MODEL` | Nombre del modelo  "flash" vigente en AI Studio |

> ⚠️ El archivo `.env` contiene claves secretas y **nunca** debe subirse a GitHub.

## 9. Ejemplo de uso

**Usuario:** ¿Qué es un MVP?  
**HikkoraBot:** Es la versión mínima de un producto que ya le da valor al usuario. En Hikkora, el MVP podría ser registrar una ruta y verla en el mapa. Lo demás, como medallas o comentarios, se agrega en sprints posteriores.

**Usuario:** ¿Cuál es la mejor receta de pupusas?  
**HikkoraBot:** Eso se sale de lo que puedo ayudarte 😊 Yo me especializo en administración de proyectos de software. ¿Quieres preguntarme sobre Scrum, riesgos o cronogramas?


## 10. Seguridad y buenas prácticas

- Las claves están en `.env` y el archivo está en `.gitignore`.
- Si una clave se sube por error a GitHub, se debe eliminar y generar una nueva.
- El bot no guarda datos personales de los usuarios.
- Las respuestas sobre seguridad en rutas no sustituyen la información de guías locales ni autoridades.

## 11. Limitaciones

- El bot no recuerda mensajes anteriores: cada pregunta se responde de forma independiente.
- Funciona mientras el programa este corriendo en la computadora.
- La capa gratuita de Gemini tiene límites de uso por minuto y por día.
- La IA puede cometer errores.

## 12. Mejoras futuras

- Guardar el historial de la conversación para respuestas con contexto.
- Ampliar `faq.md` o conectar una base de conocimiento más grande (documentos de la clase, guías de Scrum).
- Agregar botones con preguntas rápidas.
- Desplegar el bot en la nube (Railway o Render) para que funcione 24/7.
- Conectar datos reales de Hikkora (rutas, volcanes, medallas) para dar ejemplos personalizados.
- Agregar una interfaz web además de Telegram.

## 13. Referencias

- Documentación de Telegram Bot API: https://core.telegram.org/bots
- Documentación de python-telegram-bot: https://docs.python-telegram-bot.org
=======
# HikkoraBot 

Bot de Telegram que responde preguntas sobre administración de proyectos de software (Scrum, planificación, riesgos, cronogramas, roles) usando ejemplos de **Hikkora**.

**Autor:** Carlos Fuentes  
**Universidad:** CEUTEC  
**Clase:** Ingenieria de Software
**Catedrático:** Mario Nones
**Demo:** 

---

## 1. ¿Qué hace este proyecto?

HikkoraBot recibe preguntas por Telegram, las envía a un modelo de lenguaje (Google Gemini) con instrucciones y preguntas frecuentes sobre administración de proyectos, y devuelve la respuesta al usuario en español, de forma breve y clara.

Ejemplos de preguntas que responde:

- ¿Qué es Scrum?
- ¿Cómo gestiono los riesgos de un proyecto?
- ¿Qué es un MVP y cómo se aplica a Hikkora?
- ¿Cómo armo un cronograma?

Si le preguntan algo fuera del tema, responde con amabilidad que solo ayuda con administración de proyectos.

## 2. Tecnologías utilizadas

| Herramienta | Para qué se usa |
|---|---|
| Python 3.10 o superior | Lenguaje del bot |
| python-telegram-bot | Conexión con la API de Telegram |
| Google Gemini API (google-genai) | Modelo de IA que genera las respuestas |
| python-dotenv | Leer las claves desde el archivo `.env` |
| Git y GitHub | Control de versiones y entrega del código |
| VS Code | Editor de código |

**¿Por qué Gemini?** Tiene una capa gratuita suficiente para un proyecto academico, responde bien en español y su SDK en Python es sencillo.

## 3. Estructura del proyecto

```
hikkora-bot/
├── bot.py                  # Programa principal del bot
├── requirements.txt        # Libreras del bot
├── .env                    # Claves secreta
├── .env.example            # Plantilla de variables de entorno
├── .gitignore
├── README.md               # Este documento
├── prompts/
│   └── system_prompt.txt   # Instrucciones y personalidad del bot
├── data/
│   └── faq.md              # Preguntas frecuentes de referencia
└── docs/
    
```

## 4. Cómo funciona (arquitectura)

```
Usuario en Telegram
        │  (escribe una pregunta)
        ▼
   API de Telegram
        │
        ▼
   bot.py (Python)  ──► arma las instrucciones (system_prompt + faq)
        │
        ▼
   API de Google Gemini  ──► genera la respuesta
        │
        ▼
   bot.py  ──► envía la respuesta
        │
        ▼
Usuario en Telegram
```

El bot usa el método **polling**: el programa consulta a Telegram constantemente si hay mensajes nuevos, por lo que no necesita un servidor público ni configurar webhooks.

## 5. Como se configuro la IA

La IA no se entrenó desde cero. Se **configuró** con dos elementos, que es la forma practica y gratuita de especializar un modelo:

### 5.1 System prompt (`prompts/system_prompt.txt`)
Define quién es el bot y cómo debe comportarse:

- Su rol: asistente de administración de proyectos de software.
- Idioma y tono: español, amable y claro.
- Longitud: máximo 150 palabras por respuesta.
- Contexto: usa a Hikkora como ejemplo.
- Límites: si la pregunta no es del tema, lo dice con amabilidad; si preguntan por seguridad en rutas o volcanes, aclara que no es una fuente oficial; no inventa datos.

### 5.2 Preguntas frecuentes (`data/faq.md`)
Conjunto de preguntas y respuestas sobre Scrum, backlog, riesgos, cronogramas, reunión diaria, alcance, MVP, avance del proyecto, rol del Scrum Master y diferencias entre Scrum y Kanban. Se agrega al prompt como referencia para que las respuestas sigan buenas prácticas de gestión de proyectos.

### 5.3 Parametros del modelo

| Parámetro | Valor | Motivo |
|---|---|---|
| `temperature` | 0.4 | Respuestas más consistentes y menos inventadas |
| `max_output_tokens` | 800 | Respuestas cortas que caben en un mensaje de Telegram |

### 5.4 Camo ajustar las respuestas
1. Hacer preguntas de prueba al bot.
2. Si una respuesta es incorrecta o muy larga, modificar `system_prompt.txt` o agregar la pregunta correcta en `faq.md`.
3. Reiniciar el bot y probar de nuevo.

## 6. Como se realiza la integracion con Telegram

1. Se crea el bot con **@BotFather** (`/newbot`), que entrega un token.
2. El token se guarda en el archivo `.env` como `TELEGRAM_TOKEN`.
3. En `bot.py` se registran tres manejadores:
   - `/start`: mensaje de bienvenida.
   - `/ayuda`: ejemplos de preguntas.
   - Cualquier mensaje de texto: se envía a la IA y se responde.
4. La función `preguntar_ia()` llama al endpoint de Gemini (`generate_content`) con el mensaje del usuario y las instrucciones del bot.
5. La respuesta se devuelve al chat. Si ocurre un error, el bot avisa con un mensaje amable y registra el problema en la consola.

## 7. Requisitos previos

- Python 3.10 o superior.
- Una cuenta de Telegram.
- Una API key de Google AI Studio (gratis): https://aistudio.google.com
- Git (opcional, para clonar el repositorio).

## 8. Instalación y ejecución

```powershell
# 1. Clonar el repositorio
git clone https://github.com/[TU_USUARIO]/hikkora-bot.git
cd hikkora-bot

# 2. Crear y activar el entorno virtual (Windows)
python -m venv venv
.\venv\Scripts\Activate.ps1

# 3. Instalar las librerías
pip install -r requirements.txt

# 4. Crear el archivo .env a partir de la plantilla y llenar las claves
copy .env.example .env

# 5. Ejecutar el bot
python bot.py
```

Si PowerShell bloquea la activación del entorno, ejecutar una sola vez:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

### Variables de entorno (`.env`)

| Variable | Descripción |
|---|---|
| `TELEGRAM_TOKEN` | Token entregado por @BotFather |
| `GEMINI_API_KEY` | Clave de la API de Google AI Studio |
| `GEMINI_MODEL` | Nombre del modelo  "flash" vigente en AI Studio |

> ⚠️ El archivo `.env` contiene claves secretas y **nunca** debe subirse a GitHub.

## 9. Ejemplo de uso

**Usuario:** ¿Qué es un MVP?  
**HikkoraBot:** Es la versión mínima de un producto que ya le da valor al usuario. En Hikkora, el MVP podría ser registrar una ruta y verla en el mapa. Lo demás, como medallas o comentarios, se agrega en sprints posteriores.

**Usuario:** ¿Cuál es la mejor receta de pupusas?  
**HikkoraBot:** Eso se sale de lo que puedo ayudarte 😊 Yo me especializo en administración de proyectos de software. ¿Quieres preguntarme sobre Scrum, riesgos o cronogramas?


## 10. Seguridad y buenas prácticas

- Las claves están en `.env` y el archivo está en `.gitignore`.
- Si una clave se sube por error a GitHub, se debe eliminar y generar una nueva.
- El bot no guarda datos personales de los usuarios.
- Las respuestas sobre seguridad en rutas no sustituyen la información de guías locales ni autoridades.

## 11. Limitaciones

- El bot no recuerda mensajes anteriores: cada pregunta se responde de forma independiente.
- Funciona mientras el programa este corriendo en la computadora.
- La capa gratuita de Gemini tiene límites de uso por minuto y por día.
- La IA puede cometer errores.

## 12. Mejoras futuras

- Guardar el historial de la conversación para respuestas con contexto.
- Ampliar `faq.md` o conectar una base de conocimiento más grande (documentos de la clase, guías de Scrum).
- Agregar botones con preguntas rápidas.
- Desplegar el bot en la nube (Railway o Render) para que funcione 24/7.
- Conectar datos reales de Hikkora (rutas, volcanes, medallas) para dar ejemplos personalizados.
- Agregar una interfaz web además de Telegram.

## 13. Referencias

- Documentación de Telegram Bot API: https://core.telegram.org/bots
- Documentación de python-telegram-bot: https://docs.python-telegram-bot.org
>>>>>>> a1e01ec (Actualizacion)
- Documentación de la API de Gemini: https://ai.google.dev/gemini-api/docs