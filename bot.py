import os, asyncio, logging
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
from telegram import Update
from telegram.ext import (ApplicationBuilder, CommandHandler,
                          MessageHandler, ContextTypes, filters)

load_dotenv()
logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("TELEGRAM_TOKEN")
MODEL = os.getenv("GEMINI_MODEL")
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

base = Path(__file__).parent
system_prompt = (base / "prompts" / "system_prompt.txt").read_text(encoding="utf-8")
faq = (base / "data" / "faq.md").read_text(encoding="utf-8")
SYSTEM = system_prompt + "\n\nPREGUNTAS FRECUENTES DE REFERENCIA:\n" + faq


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "¡Hola! Soy HikkoraBot 🥾 Te ayudo con administración de proyectos "
        "de software: Scrum, riesgos, cronogramas y más. ¿Qué quieres saber?"
    )


async def ayuda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Prueba con: ¿Qué es Scrum? · ¿Cómo gestiono riesgos? · ¿Qué es un MVP?"
    )


def preguntar_ia(pregunta: str) -> str:
    resp = client.models.generate_content(
        model=MODEL,
        contents=pregunta,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM,
            temperature=0.4,
            max_output_tokens=800,
        ),
    )
    return resp.text or "No pude generar una respuesta, ¿me lo preguntas de otra forma?"


async def responder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_chat_action(update.effective_chat.id, "typing")
    try:
        texto = await asyncio.to_thread(preguntar_ia, update.message.text)
    except Exception as e:
        logging.error("Error con la IA: %s", e)
        texto = "Uy, tuve un problema para responder. Intenta de nuevo en un momento."
    await update.message.reply_text(texto[:4000])


def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("ayuda", ayuda))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder))
    app.run_polling()


if __name__ == "__main__":
    main()