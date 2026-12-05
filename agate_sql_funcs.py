"""مولّد تلقائياً — مكتبة agate_sql لـ APL.

مكتبة agatesql للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية agatesql، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AGATE_SQL_FUNCS = {
    "اجاتيسقل_تابل_إلى_سقل": "agatesql.table.to_sql",
    "اجاتيسقل_تابل_إلى_سقل_إنشاء_ستاتيمينت": "agatesql.table.to_sql_create_statement",
    "اجاتيسقل_تابل_جلب_ينجين_اند_كونيكتيون": "agatesql.table.get_engine_and_connection",
    "اجاتيسقل_تابل_سقل_كويري": "agatesql.table.sql_query",
    "اجاتيسقل_تابل_فروم_سقل": "agatesql.table.from_sql",
    "اجاتيسقل_تابل_فروم_سقل_كويري": "agatesql.table.from_sql_query",
    "اجاتيسقل_تابل_ماك_سقل_تابل": "agatesql.table.make_sql_table",
    "اجاتيسقل_تابل_ماك_سقل_كولومن": "agatesql.table.make_sql_column",
}

AGATE_SQL_CONSTS = {
}

IMPORT_MODULES = ['agatesql', 'agatesql.table']
IMPORT_CHECK = r"(?<![\w.])(?:agatesql)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AGATE_SQL_HELP = [
    "# agate_sql - مكتبة agatesql للغة APL",
]

_AGATE_SQL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _agate_sql_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AGATE_SQL_CONSTS:
        return AGATE_SQL_CONSTS[word]
    if word in AGATE_SQL_FUNCS:
        return AGATE_SQL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AGATE_SQL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AGATE_SQL_TOKEN.sub(_agate_sql_replace, text)
