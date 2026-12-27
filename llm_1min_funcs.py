"""مولّد تلقائياً — مكتبة llm_1min لـ APL.

مكتبة llm_1min للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية llm_1min، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LLM_1MIN_FUNCS = {
    "مكتبة_ريجيستير_موديلس": "llm_1min.register_models",
    "مكتبة_واحد_أدنى": "llm_1min.OneMin",
    "مكتبة_واحد_أدنى_خيارات": "llm_1min.OneMinOptions",
    "مكتبة_واحد_أدنى_خيارات_فاليدات_تيمبيراتور": "llm_1min.OneMinOptions.validate_temperature",
    "مكتبة_واحد_أدنى_يكسيكوت": "llm_1min.OneMin.execute",
}

LLM_1MIN_CONSTS = {
}

IMPORT_MODULES = ['llm_1min']
IMPORT_CHECK = r"(?<![\w.])(?:llm_1min)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LLM_1MIN_HELP = [
    "# llm_1min - مكتبة llm_1min للغة APL",
]

_LLM_1MIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _llm_1min_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LLM_1MIN_CONSTS:
        return LLM_1MIN_CONSTS[word]
    if word in LLM_1MIN_FUNCS:
        return LLM_1MIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LLM_1MIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LLM_1MIN_TOKEN.sub(_llm_1min_replace, text)
