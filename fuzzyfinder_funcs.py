"""مولّد تلقائياً — مكتبة fuzzyfinder لـ APL.

مكتبة fuzzyfinder — مكتبة docs للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fuzzyfinder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FUZZYFINDER_FUNCS = {
    "دوكس_مين_فوزيفيندير": "fuzzyfinder.main.fuzzyfinder",
    "دوكس_مين_هيغليغت_سوبسترينج": "fuzzyfinder.main.highlight_substring",
    "دوكس_يكسبورت": "fuzzyfinder.export",
}

FUZZYFINDER_CONSTS = {
    "دوكس_مين_ANSI_RESET": "fuzzyfinder.main.ANSI_RESET",
}

IMPORT_MODULES = ['fuzzyfinder', 'fuzzyfinder.main']
IMPORT_CHECK = r"(?<![\w.])(?:fuzzyfinder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FUZZYFINDER_HELP = [
    "# fuzzyfinder - مكتبة fuzzyfinder — مكتبة docs للغة APL للغة APL",
]

_FUZZYFINDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fuzzyfinder_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FUZZYFINDER_CONSTS:
        return FUZZYFINDER_CONSTS[word]
    if word in FUZZYFINDER_FUNCS:
        return FUZZYFINDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FUZZYFINDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FUZZYFINDER_TOKEN.sub(_fuzzyfinder_replace, text)
