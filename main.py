import os
from instagrapi import Client
from dotenv import load_dotenv
import time
import random

load_dotenv()

# إعدادات الحساب
USERNAME = os.getenv("INSTA_USER")
PASSWORD = os.getenv("INSTA_PASS")

cl = Client()

def start_bot():
    print("جاري تسجيل الدخول...")
    cl.login(USERNAME, PASSWORD)
    
    # اختيار هاشتاق مستهدف (مثلاً: forex أو تداول)
    hashtag = "trading" 
    print(f"جاري البحث عن منشورات في #{hashtag}...")
    
    medias = cl.hashtag_medias_recent(hashtag, amount=10)
    
    for media in medias:
        try:
            # عمل إعجاب
            cl.media_like(media.id)
            print(f"تم الإعجاب بالمنشور: {media.id}")
            
            # متابعة صاحب المنشور
            cl.user_follow(media.user.pk)
            print(f"تمت متابعة: {media.user.username}")
            
            # انتظار عشوائي لتجنب الحظر (مهم جداً)
            sleep_time = random.randint(60, 120)
            time.sleep(sleep_time)
            
        except Exception as e:
            print(f"خطأ: {e}")
            continue

if __name__ == "__main__":
    start_bot()
