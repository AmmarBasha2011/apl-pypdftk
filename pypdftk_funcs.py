"""مولّد تلقائياً — مكتبة pypdftk لـ APL.

مكتبة pypdftk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pypdftk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYPDFTK_FUNCS = {
    "بيبدفتك_بدفتك_كمد_وتيل": "pypdftk.pdftk_cmd_util",
    "بيبدفتك_تشيك_اوتبوت": "pypdftk.check_output",
    "بيبدفتك_جلب_باجيس": "pypdftk.get_pages",
    "بيبدفتك_جلب_نوم_باجيس": "pypdftk.get_num_pages",
    "بيبدفتك_جين_كسفدف": "pypdftk.gen_xfdf",
    "بيبدفتك_ريبلاك_باج": "pypdftk.replace_page",
    "بيبدفتك_ستامب": "pypdftk.stamp",
    "بيبدفتك_شغّل_كوماند": "pypdftk.run_command",
    "بيبدفتك_فرّغ_بيانات_فيلدس": "pypdftk.dump_data_fields",
    "بيبدفتك_فيل_فورم": "pypdftk.fill_form",
    "بيبدفتك_قسّم": "pypdftk.split",
    "بيبدفتك_كومبريس": "pypdftk.compress",
    "بيبدفتك_كونكات": "pypdftk.concat",
    "بيبدفتك_ونكومبريس": "pypdftk.uncompress",
}

PYPDFTK_CONSTS = {
    "بيبدفتك_PDFTK_PATH": "pypdftk.PDFTK_PATH",
}

IMPORT_MODULES = ['pypdftk']
IMPORT_CHECK = r"(?<![\w.])(?:pypdftk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYPDFTK_HELP = [
    "# pypdftk - مكتبة pypdftk للغة APL",
]

_PYPDFTK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pypdftk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYPDFTK_CONSTS:
        return PYPDFTK_CONSTS[word]
    if word in PYPDFTK_FUNCS:
        return PYPDFTK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYPDFTK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYPDFTK_TOKEN.sub(_pypdftk_replace, text)
