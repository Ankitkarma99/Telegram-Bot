from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

# Load environment values
load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_TOKEN")    
GROQ_KEY = os.getenv("GROQ_API_KEY")       
MODEL_USED = "llama-3.3-70b-versatile"       

# Initialize chat model
chat_engine = ChatGroq(
    api_key=GROQ_KEY,
    model_name=MODEL_USED,
    temperature=0.7
)

# ------------------- Bot Reply Function -------------------
async def message_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.message.text

    try:
        ai_output = chat_engine.invoke(query)  
        reply_text = ai_output.content
    except Exception as err:
        reply_text = f"⚠ Error: {err}"

    await update.message.reply_text(reply_text)


# ------------------- Boot Execution -------------------
if __name__ == "__main__":
    bot = ApplicationBuilder().token(BOT_TOKEN).build()

    bot.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, message_reply)
    )

    bot.run_polling()
