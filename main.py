import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# ---------- CONFIG ----------
TELEGRAM_TOKEN = "7035006505:AAGsMpGDmlI8ZTLxBTBHycGwUG0YKaaJ0mM"

LIARA_API_URL = "https://ai.liara.ir/api/68e2c7e5f77cf3af6c4bfcbb/v1/chat/completions"
LIARA_API_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJrZXkiOiI2OTBlNjJiMGRmNGIwZTA0OTU4YmMwN2MiLCJ0eXBlIjoiYWlfa2V5IiwiaWF0IjoxNzYyNTUwNDQ4fQ.yRATI3mQUGSpRfbjDnGKv4FwP2SgQl-xo3ERpIHVoA4"

ABOUT_ME = """I'm an experienced Python developer with a strong background in web and backend projects.
I’ve successfully completed similar projects before.
I’d be happy to discuss more details, timeline, and next steps with you."""

# ---------- AI REQUEST FUNCTION ----------
def generate_bid(project_text: str):
    system_prompt = (
        "You are a professional freelancer writing a short (5-8 line) BID for programming projects. "
        "The structure must include:\n"
        "1. A polite greeting (e.g., Good day or Hello)\n"
        "2. A question about the project\n"
        "3. (Optional) A second question about project details\n"
        "4. Suggested approach and project phase breakdown\n"
        "5. A few small, helpful suggestions (not heavy ones)\n"
        "6. End with a fixed paragraph about experience and an invitation to discuss further.\n"
        "The tone should be natural, polite, and professional."
    )

    user_prompt = f"Project description:\n{project_text}\n\nAdd this fixed section at the end:\n{ABOUT_ME}"

    headers = {"Authorization": f"Bearer {LIARA_API_KEY}"}
    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
    }

    try:
        response = requests.post(LIARA_API_URL, headers=headers, json=payload, timeout=60)
        response.raise_for_status()
        result = response.json()
        bid_text = result["choices"][0]["message"]["content"].strip()
        return bid_text
    except Exception as e:
        return f"❌ Error generating BID: {e}"

# ---------- TELEGRAM HANDLERS ----------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Hi! Send me the project description and I’ll create a professional BID for you."
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    project_text = update.message.text.strip()
    await update.message.reply_text("🧠 Generating your BID, please wait...")

    bid = generate_bid(project_text)
    await update.message.reply_text(f"✉️ Here’s your BID:\n\n{bid}")

# ---------- MAIN ----------
def main():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🚀 Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
