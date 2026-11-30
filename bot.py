import json
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

TOKEN = "8918605348:AAFT42eN6_ahC59GFgfhd5Fd_cjWAXwhkbQ"

async def handle_web_app_data(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        # قراءة البيانات القادمة من التطبيق المصغر
        data_json = update.effective_message.web_app_data.data
        data = json.loads(data_json)
        
        video_url = data.get("url")
        user_id = data.get("userId")
        user_name = data.get("userName")
        
        # الرد على المستخدم في المحادثة مع تأكيد هويته
        reply_text = (
            f"✅ أهلاً بك يا {user_name} (ID: {user_id})\n"
            f"تم استلام رابط التحميل بنجاح:\n{video_url}\n"
            f"⏳ جاري معالجة الفيديو..."
        )
        await update.message.reply_text(reply_text)
        
        # [هنا تضع كود التحميل الفعلي باستخدام yt-dlp وإرسال الملف للمستخدم]
        
    except Exception as e:
        await update.message.reply_text("حدث خطأ أثناء معالجة الطلب.")

def main():
    app = Application.builder().token(TOKEN).build()
    
    # الاستماع للبيانات القادمة عبر الـ Web App
    app.add_handler(MessageHandler(filters.StatusUpdate.WEB_APP_DATA, handle_web_app_data))
    
    print("البوت يعمل الآن ويستقبل بيانات التطبيق...")
    app.run_polling()

if __name__ == "__main__":
    main()
    
