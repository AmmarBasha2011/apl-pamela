Last updated: 2026-12-05

# مكتبة pamela للغة APL

مكتبة pamela للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pamela`.

## التثبيت

```
عمار مكتبة تحميل pamela
```

أو من داخل مشروعك:

```apl
استورد pamela
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pamela`، فلازم تكون متسطبة:

```
pip install pamela
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 22، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باميلا_PAM_خطأ` | `pamela.PAMError` | دالة |
| `باميلا_أغلق_سيسيون` | `pamela.close_session` | دالة |
| `باميلا_افتح_سيسيون` | `pamela.open_session` | دالة |
| `باميلا_اوثينتيكات` | `pamela.authenticate` | دالة |
| `باميلا_بام_بدء` | `pamela.pam_start` | دالة |
| `باميلا_بام_ريسبونس` | `pamela.PamResponse` | دالة |
| `باميلا_بام_ستريرور` | `pamela.pam_strerror` | دالة |
| `باميلا_بام_كونف` | `pamela.PamConv` | دالة |
| `باميلا_بام_ميساج` | `pamela.PamMessage` | دالة |
| `باميلا_بام_نهاية` | `pamela.pam_end` | دالة |
| `باميلا_بام_هاندل` | `pamela.PamHandle` | دالة |
| `باميلا_بام_هاندل_أغلق_سيسيون` | `pamela.PamHandle.close_session` | دالة |
| `باميلا_بام_هاندل_افتح_سيسيون` | `pamela.PamHandle.open_session` | دالة |
| `باميلا_بام_هاندل_بوت_ينف` | `pamela.PamHandle.put_env` | دالة |
| `باميلا_بام_هاندل_جلب_عنصر` | `pamela.PamHandle.get_item` | دالة |
| `باميلا_بام_هاندل_جلب_ينف` | `pamela.PamHandle.get_env` | دالة |
| `باميلا_بام_هاندل_جلب_ينفليست` | `pamela.PamHandle.get_envlist` | دالة |
| `باميلا_بام_هاندل_ديل_ينف` | `pamela.PamHandle.del_env` | دالة |
| `باميلا_بام_هاندل_ضبط_عنصر` | `pamela.PamHandle.set_item` | دالة |
| `باميلا_تشانج_باسورد` | `pamela.change_password` | دالة |
| `باميلا_تشيك_اكاونت` | `pamela.check_account` | دالة |
| `باميلا_جديد_سيمبل_باسورد_كونف` | `pamela.new_simple_password_conv` | دالة |
| `باميلا_PAM_BAD_ITEM` | `pamela.PAM_BAD_ITEM` | ثابت |
| `باميلا_PAM_ERROR_MSG` | `pamela.PAM_ERROR_MSG` | ثابت |
| `باميلا_PAM_RHOST` | `pamela.PAM_RHOST` | ثابت |
| `باميلا_PAM_RUSER` | `pamela.PAM_RUSER` | ثابت |
| `باميلا_PAM_TEXT_INFO` | `pamela.PAM_TEXT_INFO` | ثابت |
| `باميلا_PAM_TTY` | `pamela.PAM_TTY` | ثابت |
| `باميلا_PAM_USER` | `pamela.PAM_USER` | ثابت |
| `باميلا_PAM_احذف_CRED` | `pamela.PAM_DELETE_CRED` | ثابت |
| `باميلا_PAM_برومبت_ECHO_OFF` | `pamela.PAM_PROMPT_ECHO_OFF` | ثابت |
| `باميلا_PAM_برومبت_ECHO_ON` | `pamela.PAM_PROMPT_ECHO_ON` | ثابت |
| `باميلا_PAM_ريفريش_CRED` | `pamela.PAM_REFRESH_CRED` | ثابت |
| `باميلا_PAM_رينيتياليز_CRED` | `pamela.PAM_REINITIALIZE_CRED` | ثابت |
| `باميلا_PAM_سوكسيس` | `pamela.PAM_SUCCESS` | ثابت |
| `باميلا_PAM_سيرفيك` | `pamela.PAM_SERVICE` | ثابت |
| `باميلا_PAM_يستابليش_CRED` | `pamela.PAM_ESTABLISH_CRED` | ثابت |
