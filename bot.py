import json
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

TOKEN = "ضع_توكن_البوت_هنا"

async def handle_web_app_data(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # استقبال البيانات المرسلة من التطبيق المصغر
    data = json.loads(update.effective_message.web_app_data.data)
    video_url = data.get("url")
    
    await update.message.reply_text(f"تم استلام الرابط بنجاح:\n{video_url}\nجاري المعالجة...")
    # هنا تضع كود التحميل (مثل مكتبة yt-dlp) لإرسال الفيديو للمستخدم

def main():
    app = Application.builder().token(TOKEN).build()
    # الاستماع للبيانات القادمة من التطبيق المصغر
    app.add_handler(MessageHandler(filters.StatusUpdate.WEB_APP_DATA, handle_web_app_data))
    app.run_polling()

if __name__ == "__main__":
    main()
  
