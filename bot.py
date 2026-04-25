import os
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters

# قراءة المفاتيح من متغيرات البيئة (سيتم تعيينها في Railway)
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")

async def start(update: Update, context):
    await update.message.reply_text("مرحبًا! أرسل لي أي سؤال وسأجيبك باستخدام DeepSeek.")

async def ask_deepseek(update: Update, context):
    user_question = update.message.text
    await update.message.reply_text("جاري التفكير... 🤔")
    
    response = requests.post(
        "https://api.deepseek.com/v1/chat/completions",
        headers={"Authorization": f"Bearer {DEEPSEEK_API_KEY}"},
        json={
            "model": "deepseek-chat",
            "messages": [{"role": "user", "content": user_question}]
        }
    )
    
    if response.status_code == 200:
        ai_answer = response.json()["choices"][0]["message"]["content"]
        await update.message.reply_text(ai_answer)
    else:
        await update.message.reply_text(f"عذرًا، حدث خطأ: {response.status_code}")

def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, ask_deepseek))
    print("البوت يعمل... 🚀")
    app.run_polling()

if __name__ == "__main__":
    main()