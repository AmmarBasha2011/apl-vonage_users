"""مولّد تلقائياً — مكتبة vonage_users لـ APL.

مكتبة vonage_users للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vonage_users، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VONAGE_USERS_FUNCS = {
    "فوناج_وسيرس_ريسبونسيس_قائمة_وسيرس_ريسبونس": "vonage_users.responses.ListUsersResponse",
    "فوناج_وسيرس_ريسبونسيس_لينكس": "vonage_users.responses.Links",
    "فوناج_وسيرس_ريسبونسيس_وسير_سوماري": "vonage_users.responses.UserSummary",
    "فوناج_وسيرس_ريسبونسيس_وسير_سوماري_جلب_لينك": "vonage_users.responses.UserSummary.get_link",
    "فوناج_وسيرس_ريسبونسيس_يمبيديد": "vonage_users.responses.Embedded",
    "فوناج_وسيرس_ريكويستس_قائمة_وسيرس_صفّي": "vonage_users.requests.ListUsersFilter",
    "فوناج_وسيرس_كومون_بروبيرتيس": "vonage_users.common.Properties",
    "فوناج_وسيرس_كومون_بستن_تشانيل": "vonage_users.common.PstnChannel",
    "فوناج_وسيرس_كومون_تشانيلس": "vonage_users.common.Channels",
    "فوناج_وسيرس_كومون_سمس_تشانيل": "vonage_users.common.SmsChannel",
    "فوناج_وسيرس_كومون_سيب_تشانيل": "vonage_users.common.SipChannel",
    "فوناج_وسيرس_كومون_فبك_تشانيل": "vonage_users.common.VbcChannel",
    "فوناج_وسيرس_كومون_فيبير_تشانيل": "vonage_users.common.ViberChannel",
    "فوناج_وسيرس_كومون_مس_تشانيل": "vonage_users.common.MmsChannel",
    "فوناج_وسيرس_كومون_ميسينجير_تشانيل": "vonage_users.common.MessengerChannel",
    "فوناج_وسيرس_كومون_وسير": "vonage_users.common.User",
    "فوناج_وسيرس_كومون_وسير_جلب_لينك": "vonage_users.common.User.get_link",
    "فوناج_وسيرس_كومون_وهاتساب_تشانيل": "vonage_users.common.WhatsappChannel",
    "فوناج_وسيرس_كومون_ويبسوكيت_تشانيل": "vonage_users.common.WebsocketChannel",
    "فوناج_وسيرس_وسيرس_وسيرس": "vonage_users.users.Users",
    "فوناج_وسيرس_وسيرس_وسيرس_إنشاء_وسير": "vonage_users.users.Users.create_user",
    "فوناج_وسيرس_وسيرس_وسيرس_احذف_وسير": "vonage_users.users.Users.delete_user",
    "فوناج_وسيرس_وسيرس_وسيرس_جلب_وسير": "vonage_users.users.Users.get_user",
    "فوناج_وسيرس_وسيرس_وسيرس_حدّث_وسير": "vonage_users.users.Users.update_user",
    "فوناج_وسيرس_وسيرس_وسيرس_قائمة_وسيرس": "vonage_users.users.Users.list_users",
}

VONAGE_USERS_CONSTS = {
}

IMPORT_MODULES = ['vonage_users', 'vonage_users.common', 'vonage_users.requests', 'vonage_users.responses', 'vonage_users.users']
IMPORT_CHECK = r"(?<![\w.])(?:vonage_users)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VONAGE_USERS_HELP = [
    "# vonage_users - مكتبة vonage_users للغة APL",
]

_VONAGE_USERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vonage_users_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VONAGE_USERS_CONSTS:
        return VONAGE_USERS_CONSTS[word]
    if word in VONAGE_USERS_FUNCS:
        return VONAGE_USERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VONAGE_USERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VONAGE_USERS_TOKEN.sub(_vonage_users_replace, text)
