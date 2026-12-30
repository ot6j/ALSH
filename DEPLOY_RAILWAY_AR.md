# تنصيب سورس علش ALSH على Railway

## 1) رفع المشروع
ارفع محتويات هذا المجلد إلى مستودع GitHub الخاص بك، ثم اربط المستودع بمشروع Railway.

## 2) إعداد متغيرات Railway
من Railway افتح الخدمة ثم Variables وأضف المتغيرات التالية:

- `ENV` = `true`
- `APP_ID` = رقم API ID من my.telegram.org
- `API_HASH` = API HASH من my.telegram.org
- `STRING_SESSION` = جلسة Telethon الخاصة بحسابك
- `TG_BOT_TOKEN` = توكن بوت أنشأته عبر BotFather
- `TZ` = `Asia/Baghdad`

المتغيرات الاختيارية مثل `OWNER_ID` و`PRIVATE_GROUP_BOT_API_ID` و`PM_LOGGER_GROUP_ID` يمكن ضبطها لاحقاً حسب استخدامك.

## 3) التشغيل
ملف Procfile يشغل الأمر: `ENV=true python3 -m sbb_b`

راقب Deploy Logs. إذا ظهرت رسالة متغيرات ناقصة، أضف المتغير المذكور في Railway Variables ثم أعد النشر.

## تنبيه أمني
لا تضع API_HASH أو STRING_SESSION أو TG_BOT_TOKEN داخل ملفات GitHub أو ترسلها في المحادثة. أضفها فقط في Variables داخل Railway. من يمتلك STRING_SESSION يستطيع التحكم بحساب Telegram المرتبط بها.
