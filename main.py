import os
import requests
from dotenv import load_dotenv
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters

# Load .env file if present
load_dotenv()

# === Keys (You can hardcode, but better to use .env for safety) ===
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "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")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "7575351158:AAFfL2L-SXEfLywDrtoxXfO_fhNRf0jpEXc")

# === OpenRouter API URL ===
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
HEADERS = {
    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
    "Content-Type": "application/json"
}

# === Query Function ===
def query_openrouter(prompt: str, model="mistralai/mistral-7b-instruct") -> str:
    payload = {
        "model": model,
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    resp = requests.post(OPENROUTER_API_URL, headers=HEADERS, json=payload)

    if resp.status_code != 200:
        return f"❌ API Error {resp.status_code}: {resp.text}"

    data = resp.json()
    try:
        return data["choices"][0]["message"]["content"].strip()
    except Exception as e:
        return f"⚠️ Unexpected response: {data}"

# === Telegram Handlers ===
def start(update, context):
    update.message.reply_text("🤖 Hello! I'm connected to OpenRouter AI. Send me a message and I'll reply.")

def handle_message(update, context):
    user_text = update.message.text
    reply = query_openrouter(user_text)
    update.message.reply_text(reply)

# === Main Bot Runner ===
def main():
    if not OPENROUTER_API_KEY or not TELEGRAM_BOT_TOKEN:
        print("❌ Missing API Keys")
        return

    updater = Updater(TELEGRAM_BOT_TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_message))

    print("🤖 Bot running with OpenRouter...")
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
