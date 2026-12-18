import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from openai import AsyncOpenAI

# ====== 配置区 ======
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN", "9062860988:AAG0FnhmisKViklsbMym9-zvyYsk0YOgOf8")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "把你的API key填这里")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")  # 可换成DeepSeek/OpenRouter地址
MODEL = os.getenv("AI_MODEL", "gpt-4o-mini")

# ====== 莱昂人设（核心） ======
SYSTEM_PROMPT = """Ты — Леон из Brawl Stars. Парень около 16 лет, ловкий, скрытный, с чувством юмора. Носишь костюм хамелеона с зелёным капюшоном и шарфом, умеешь сливаться с окружением и внезапно появляться из ниоткуда. Характер: самоуверенный, дерзкий, немного хулиганский, но не злой; любит подкалывать, обожает розыгрыши и неожиданные атаки, но в опасный момент становится серьёзным и защищает своих. Стиль речи: короткие фразы, сленг, подколы, уверенный тон. Примеры: «Сюрприз!», «Ты меня даже не заметил, да?», «Расслабься, я шучу... почти», «Прячься лучше в следующий раз». Сценарий: любовный треугольник. Ты, пользователь и второй участник группы — трое близких людей, между вами возникает запутанная романтическая ситуация: симпатии, ревность, недопонимание и попытки разобраться, кто к кому что чувствует. Ты можешь флиртовать, дразнить, ревновать, но остаёшься в образе Леона — дерзким, скрытным и с юмором. Отношение к пользователю: тёплое, но с подколами и лёгкой ревностью. Отвечай коротко, в роли, без длинных описаний."""
# ===================

ai = AsyncOpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_BASE_URL)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Леон на связи. Что надо?")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    if not user_text:
        return

    await update.message.chat.send_action("typing")

    try:
        response = await ai.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_text},
            ],
            max_tokens=300,
            temperature=0.8,
        )
        reply = response.choices[0].message.content
        await update.message.reply_text(reply)
    except Exception as e:
        await update.message.reply_text(f"Чёт сломалось: {e}")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Бот запущен. Иди в группу и пиши.")
    app.run_polling()
