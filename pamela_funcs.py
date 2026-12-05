"""مولّد تلقائياً — مكتبة pamela لـ APL.

مكتبة pamela للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pamela، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PAMELA_FUNCS = {
    "باميلا_PAM_خطأ": "pamela.PAMError",
    "باميلا_أغلق_سيسيون": "pamela.close_session",
    "باميلا_افتح_سيسيون": "pamela.open_session",
    "باميلا_اوثينتيكات": "pamela.authenticate",
    "باميلا_بام_بدء": "pamela.pam_start",
    "باميلا_بام_ريسبونس": "pamela.PamResponse",
    "باميلا_بام_ستريرور": "pamela.pam_strerror",
    "باميلا_بام_كونف": "pamela.PamConv",
    "باميلا_بام_ميساج": "pamela.PamMessage",
    "باميلا_بام_نهاية": "pamela.pam_end",
    "باميلا_بام_هاندل": "pamela.PamHandle",
    "باميلا_بام_هاندل_أغلق_سيسيون": "pamela.PamHandle.close_session",
    "باميلا_بام_هاندل_افتح_سيسيون": "pamela.PamHandle.open_session",
    "باميلا_بام_هاندل_بوت_ينف": "pamela.PamHandle.put_env",
    "باميلا_بام_هاندل_جلب_عنصر": "pamela.PamHandle.get_item",
    "باميلا_بام_هاندل_جلب_ينف": "pamela.PamHandle.get_env",
    "باميلا_بام_هاندل_جلب_ينفليست": "pamela.PamHandle.get_envlist",
    "باميلا_بام_هاندل_ديل_ينف": "pamela.PamHandle.del_env",
    "باميلا_بام_هاندل_ضبط_عنصر": "pamela.PamHandle.set_item",
    "باميلا_تشانج_باسورد": "pamela.change_password",
    "باميلا_تشيك_اكاونت": "pamela.check_account",
    "باميلا_جديد_سيمبل_باسورد_كونف": "pamela.new_simple_password_conv",
}

PAMELA_CONSTS = {
    "باميلا_PAM_BAD_ITEM": "pamela.PAM_BAD_ITEM",
    "باميلا_PAM_ERROR_MSG": "pamela.PAM_ERROR_MSG",
    "باميلا_PAM_RHOST": "pamela.PAM_RHOST",
    "باميلا_PAM_RUSER": "pamela.PAM_RUSER",
    "باميلا_PAM_TEXT_INFO": "pamela.PAM_TEXT_INFO",
    "باميلا_PAM_TTY": "pamela.PAM_TTY",
    "باميلا_PAM_USER": "pamela.PAM_USER",
    "باميلا_PAM_احذف_CRED": "pamela.PAM_DELETE_CRED",
    "باميلا_PAM_برومبت_ECHO_OFF": "pamela.PAM_PROMPT_ECHO_OFF",
    "باميلا_PAM_برومبت_ECHO_ON": "pamela.PAM_PROMPT_ECHO_ON",
    "باميلا_PAM_ريفريش_CRED": "pamela.PAM_REFRESH_CRED",
    "باميلا_PAM_رينيتياليز_CRED": "pamela.PAM_REINITIALIZE_CRED",
    "باميلا_PAM_سوكسيس": "pamela.PAM_SUCCESS",
    "باميلا_PAM_سيرفيك": "pamela.PAM_SERVICE",
    "باميلا_PAM_يستابليش_CRED": "pamela.PAM_ESTABLISH_CRED",
}

IMPORT_MODULES = ['pamela']
IMPORT_CHECK = r"(?<![\w.])(?:pamela)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PAMELA_HELP = [
    "# pamela - مكتبة pamela للغة APL",
]

_PAMELA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pamela_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PAMELA_CONSTS:
        return PAMELA_CONSTS[word]
    if word in PAMELA_FUNCS:
        return PAMELA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PAMELA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PAMELA_TOKEN.sub(_pamela_replace, text)
