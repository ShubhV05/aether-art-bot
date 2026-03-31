from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, CommandHandler, ContextTypes
import requests
from io import BytesIO
import urllib.parse

# -----------------------------
# CONFIGURATION
# -----------------------------
BOT_TOKEN = "8642666553:AAE6rnYNsY62mdDs1iTxK7AhBOCJ9tCJSGM"

# -----------------------------
# START COMMAND
# -----------------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎨 Welcome to Aether Art Bot (FREE MODE)!\nSend me any idea and I'll generate an image!"
    )

# -----------------------------
# HANDLE MESSAGES
# -----------------------------
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_prompt = update.message.text

    await update.message.reply_text("⚡ Generating image...")

    try:
        # Step 1: Enhance prompt
        enhanced_prompt = f"{user_prompt}, ultra detailed, 4k, cinematic lighting"

        # Step 2: Encode prompt for URL
        encoded_prompt = urllib.parse.quote(enhanced_prompt)

        # Step 3: Pollinations API URL
        image_url = f"https://gen.pollinations.ai/image/{encoded_prompt}?model=flux&width=1024&height=1024&seed=0&enhance=false&key=sk_wcA5Dw4cMDKgsriwb8iqvJxYARq8HGKr"

        # Step 4: Fetch image
        response = requests.get(image_url)

        if response.status_code == 200:
            image_bytes = BytesIO(response.content)
            image_bytes.name = "image.jpg"

            # Step 5: Send image
            await update.message.reply_photo(photo=image_bytes)
        else:
            await update.message.reply_text("❌ Failed to generate image.")

    except Exception as e:
        print("ERROR:", e)
        await update.message.reply_text("❌ Something went wrong.")

# -----------------------------
# SETUP BOT
# -----------------------------
app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

# -----------------------------
# RUN BOT
# -----------------------------
print("Bot is running...")
app.run_polling()