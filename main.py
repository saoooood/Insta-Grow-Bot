import os
import time
import random
from instagrapi import Client
from dotenv import load_dotenv

# تحميل البيانات من الـ Secrets
load_dotenv()

def run_bot():
    username = os.getenv("INSTA_USER")
    password = os.getenv("INSTA_PASS")
    
    cl = Client()
    
    # --- إعدادات لمحاكاة جوال حقيقي وتجنب البلوك ---
    cl.set_device_id("android_device_yemen_967")
    cl.set_user_agent("Instagram 314.0.0.33.102 (iPhone17,2; iOS 18_2; en_US; en-US; scale=3.00; 1290x2796; 634455845)")
    
    try:
        print(f"محاولة تسجيل الدخول للحساب: {username}...")
        cl.login(username, password)
        print("✅ تم تسجيل الدخول بنجاح!")
        
        # قائمة هاشتاقات مهتم بها (تقدر تغيرها)
        hashtags = ["تداول", "forex", "gold", "yemen"]
        
        # البوت بيشتغل في حلقة مستمرة
        while True:
            target_tag = random.choice(hashtags)
            print(f"🔍 البحث في هاشتاق: #{target_tag}")
            
            # سحب آخر 5 منشورات فقط (عشان ما نثقل)
            medias = cl.hashtag_medias_recent(target_tag, amount=5)
            
            for media in medias:
                try:
                    # 1. عمل إعجاب
                    cl.media_like(media.id)
                    print(f"❤️ لايك للمنشور: {media.id}")
                    
                    # 2. متابعة الشخص (بشكل عشوائي عشان ما ننكشف)
                    if random.choice([True, False]):
                        cl.user_follow(media.user.pk)
                        print(f"👤 متابعة المستخدم: {media.user.username}")
                    
                    # 3. انتظار طويل (بين 5 إلى 10 دقائق) بين كل عملية
                    wait_time = random.randint(300, 600)
                    print(f"💤 انتظار {wait_time // 60} دقائق لتجنب الحظر...")
                    time.sleep(wait_time)
                    
                except Exception as e:
                    print(f"⚠️ خطأ بسيط أثناء التفاعل: {e}")
                    time.sleep(60) # انتظر دقيقة وواصل
                    continue
                    
    except Exception as e:
        print(f"❌ فشل تسجيل الدخول الرئيسي: {e}")
        print("تأكد من ضغط 'هذا أنا' في تطبيق إنستجرام بجوالك.")

if __name__ == "__main__":
    run_bot()
