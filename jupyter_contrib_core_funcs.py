"""مولّد تلقائياً — مكتبة jupyter_contrib_core لـ APL.

مكتبة jupyter_contrib_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupyter_contrib_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTER_CONTRIB_CORE_FUNCS = {
    "جوبيتير_كونتريب_كور_تيستينج_وتيلس_باتش_تريتليتس_اب_لوجس": "jupyter_contrib_core.testing_utils.patch_traitlets_app_logs",
    "جوبيتير_كونتريب_كور_تيستينج_وتيلس_جلب_لوجير": "jupyter_contrib_core.testing_utils.get_logger",
    "جوبيتير_كونتريب_كور_تيستينج_وتيلس_جلب_ورابيد_لوجير": "jupyter_contrib_core.testing_utils.get_wrapped_logger",
    "جوبيتير_كونتريب_كور_تيستينج_وتيلس_جلوبال_ميموري_هاندلير": "jupyter_contrib_core.testing_utils.GlobalMemoryHandler",
    "جوبيتير_كونتريب_كور_تيستينج_وتيلس_جلوبال_ميموري_هاندلير_أغلق": "jupyter_contrib_core.testing_utils.GlobalMemoryHandler.close",
    "جوبيتير_كونتريب_كور_تيستينج_وتيلس_جلوبال_ميموري_هاندلير_امسح_بوفير": "jupyter_contrib_core.testing_utils.GlobalMemoryHandler.clear_buffer",
    "جوبيتير_كونتريب_كور_تيستينج_وتيلس_جلوبال_ميموري_هاندلير_دوّر_بوفير": "jupyter_contrib_core.testing_utils.GlobalMemoryHandler.rotate_buffer",
    "جوبيتير_كونتريب_كور_تيستينج_وتيلس_جلوبال_ميموري_هاندلير_فلوش_إلى_تارجيت": "jupyter_contrib_core.testing_utils.GlobalMemoryHandler.flush_to_target",
    "جوبيتير_كونتريب_كور_تيستينج_وتيلس_جلوبال_ميموري_هاندلير_يميت": "jupyter_contrib_core.testing_utils.GlobalMemoryHandler.emit",
    "جوبيتير_كونتريب_كور_تيستينج_وتيلس_ريس_عند_باد_فيرسيون": "jupyter_contrib_core.testing_utils.raise_on_bad_version",
    "جوبيتير_كونتريب_كور_تيستينج_وتيلس_سترينجيفي_ينف": "jupyter_contrib_core.testing_utils.stringify_env",
    "جوبيتير_كونتريب_كور_تيستينج_وتيلس_وراب_لوجير_هاندليرس": "jupyter_contrib_core.testing_utils.wrap_logger_handlers",
}

JUPYTER_CONTRIB_CORE_CONSTS = {
}

IMPORT_MODULES = ['jupyter_contrib_core', 'jupyter_contrib_core.testing_utils']
IMPORT_CHECK = r"(?<![\w.])(?:jupyter_contrib_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTER_CONTRIB_CORE_HELP = [
    "# jupyter_contrib_core - مكتبة jupyter_contrib_core للغة APL",
]

_JUPYTER_CONTRIB_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyter_contrib_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTER_CONTRIB_CORE_CONSTS:
        return JUPYTER_CONTRIB_CORE_CONSTS[word]
    if word in JUPYTER_CONTRIB_CORE_FUNCS:
        return JUPYTER_CONTRIB_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTER_CONTRIB_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTER_CONTRIB_CORE_TOKEN.sub(_jupyter_contrib_core_replace, text)
