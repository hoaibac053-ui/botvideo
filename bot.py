<<<<<<< HEAD
import asyncio
import json
import os
from telegram import Update, InputMediaVideo
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    CommandHandler,
    ContextTypes,
    filters
)

#  CẤU HÌNH 
TOKEN = "8684445823:AAG71uhFJgs5Uvy9X_RIm2QtL1bVA2Q0vAQ"
CHANNEL_ID = -1003810367029
DELAY = 10800  # 3 tiếng

DATA_FILE = "videos.json"

#  LOAD / SAVE 
def load_data():
    if not os.path.exists(DATA_FILE):
        return {"videos": [], "index": 0}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

data = load_data()

# NHẬN VIDEO (forward từ kênh) 
async def handle_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.video:
        file_id = update.message.video.file_id

        if file_id not in data["videos"]:
            data["videos"].append(file_id)
            save_data(data)

            await update.message.reply_text(
                f"✅ Đã lưu video\n📦 Tổng: {len(data['videos'])}"
            )
        else:
            await update.message.reply_text("⚠️ Video đã tồn tại")

def get_caption():
    
    return "HÓT❤️\n\nKênh tin tức\n\nt.me/theanh28_Officialvn"

async def auto_post(context: ContextTypes.DEFAULT_TYPE):
    global data

    videos = data["videos"]
    index = data["index"]

    if index + 1 >= len(videos):
        print("⚠️ Không đủ video")
        return

    v1 = videos[index]
    v2 = videos[index + 1]

    media = [
        InputMediaVideo(media=v1, caption=get_caption()),
        InputMediaVideo(media=v2)
    ]

    try:
        await context.bot.send_media_group(
            chat_id=CHANNEL_ID,
            media=media
        )

        print(f"✅ Đã đăng {index} + {index+1}")

        data["index"] += 2
        save_data(data)

    except Exception as e:
        print("❌ Lỗi:", e)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Bot đăng video tự động\n\n"
        "👉 B1: Forward video từ kênh vào đây\n"
        "👉 B2: Gõ /run để chạy\n"
        "👉 /stop để dừng"
    )

async def run(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.job_queue.run_repeating(auto_post, interval=DELAY, first=5)
    await update.message.reply_text("🚀 Đã bật auto (3 tiếng / bài)")

async def stop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.job_queue.jobs().clear()
    await update.message.reply_text("🛑 Đã dừng")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("run", run))
app.add_handler(CommandHandler("stop", stop))
app.add_handler(MessageHandler(filters.VIDEO, handle_video))

print("🤖 Bot đang chạy...")
=======
import asyncio
import json
import os
from telegram import Update, InputMediaVideo
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    CommandHandler,
    ContextTypes,
    filters
)

#  CẤU HÌNH 
TOKEN = "YOUR_BOT_TOKEN"
CHANNEL_ID = -1001234567890
DELAY = 10800  # 3 tiếng

DATA_FILE = "videos.json"

#  LOAD / SAVE 
def load_data():
    if not os.path.exists(DATA_FILE):
        return {"videos": [], "index": 0}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

data = load_data()

# NHẬN VIDEO (forward từ kênh) 
async def handle_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.video:
        file_id = update.message.video.file_id

        if file_id not in data["videos"]:
            data["videos"].append(file_id)
            save_data(data)

            await update.message.reply_text(
                f"✅ Đã lưu video\n📦 Tổng: {len(data['videos'])}"
            )
        else:
            await update.message.reply_text("⚠️ Video đã tồn tại")

def get_caption():
    return "🔥 Video hot hôm nay\n📺 Xem ngay!"

async def auto_post(context: ContextTypes.DEFAULT_TYPE):
    global data

    videos = data["videos"]
    index = data["index"]

    if index + 1 >= len(videos):
        print("⚠️ Không đủ video")
        return

    v1 = videos[index]
    v2 = videos[index + 1]

    media = [
        InputMediaVideo(media=v1, caption=get_caption()),
        InputMediaVideo(media=v2)
    ]

    try:
        await context.bot.send_media_group(
            chat_id=CHANNEL_ID,
            media=media
        )

        print(f"✅ Đã đăng {index} + {index+1}")

        data["index"] += 2
        save_data(data)

    except Exception as e:
        print("❌ Lỗi:", e)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Bot đăng video tự động\n\n"
        "👉 B1: Forward video từ kênh vào đây\n"
        "👉 B2: Gõ /run để chạy\n"
        "👉 /stop để dừng"
    )

async def run(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.job_queue.run_repeating(auto_post, interval=DELAY, first=5)
    await update.message.reply_text("🚀 Đã bật auto (3 tiếng / bài)")

async def stop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.job_queue.jobs().clear()
    await update.message.reply_text("🛑 Đã dừng")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("run", run))
app.add_handler(CommandHandler("stop", stop))
app.add_handler(MessageHandler(filters.VIDEO, handle_video))

print("🤖 Bot đang chạy...")
>>>>>>> d8aa891eb2542a83df00e69d14c4973da91e91ad
app.run_polling()