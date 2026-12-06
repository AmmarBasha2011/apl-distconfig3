"""مولّد تلقائياً — مكتبة distconfig3 لـ APL.

مكتبة distconfig للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية distconfig، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DISTCONFIG3_FUNCS = {
    "ديستكونفيج_إعداد_إعداد": "distconfig.config.Config",
    "ديستكونفيج_إعداد_إعداد_جلب": "distconfig.config.Config.get",
    "ديستكونفيج_إعداد_إعداد_جلب_إعداد": "distconfig.config.Config.get_config",
    "ديستكونفيج_إعداد_إعداد_جلب_بايتات": "distconfig.config.Config.get_bytes",
    "ديستكونفيج_إعداد_إعداد_جلب_بولين": "distconfig.config.Config.get_boolean",
    "ديستكونفيج_إعداد_إعداد_جلب_صحيح": "distconfig.config.Config.get_int",
    "ديستكونفيج_إعداد_إعداد_جلب_عشري": "distconfig.config.Config.get_float",
    "ديستكونفيج_إعداد_إعداد_جلب_نص": "distconfig.config.Config.get_string",
    "ديستكونفيج_ابي_بروكسي": "distconfig.api.Proxy",
    "ديستكونفيج_ابي_بروكسي_جلب_إعداد": "distconfig.api.Proxy.get_config",
    "ديستكونفيج_ابي_بروكسي_كونفيجور": "distconfig.api.Proxy.configure",
    "ديستكونفيج_باكيندس_أساس_أساس_باكيند": "distconfig.backends.base.BaseBackend",
    "ديستكونفيج_باكيندس_أساس_أساس_باكيند_أضف_ليستينير": "distconfig.backends.base.BaseBackend.add_listener",
    "ديستكونفيج_باكيندس_أساس_أساس_باكيند_احذف_ليستينير": "distconfig.backends.base.BaseBackend.remove_listener",
    "ديستكونفيج_باكيندس_أساس_أساس_باكيند_جلب": "distconfig.backends.base.BaseBackend.get",
    "ديستكونفيج_باكيندس_أساس_أساس_باكيند_جلب_راو": "distconfig.backends.base.BaseBackend.get_raw",
    "ديستكونفيج_باكيندس_كونسول_كونسول_باكيند": "distconfig.backends.consul.ConsulBackend",
    "ديستكونفيج_باكيندس_كونسول_كونسول_باكيند_جلب_راو": "distconfig.backends.consul.ConsulBackend.get_raw",
    "ديستكونفيج_باكيندس_يكسيكوتيون_كونتيكست_ثريدينج_يكسيكوتيون_كونتيكست": "distconfig.backends.execution_context.ThreadingExecutionContext",
    "ديستكونفيج_باكيندس_يكسيكوتيون_كونتيكست_ثريدينج_يكسيكوتيون_كونتيكست_شغّل": "distconfig.backends.execution_context.ThreadingExecutionContext.run",
    "ديستكونفيج_باكيندس_يكسيكوتيون_كونتيكست_جيفينت_يكسيكوتيون_كونتيكست": "distconfig.backends.execution_context.GeventExecutionContext",
    "ديستكونفيج_باكيندس_يكسيكوتيون_كونتيكست_جيفينت_يكسيكوتيون_كونتيكست_شغّل": "distconfig.backends.execution_context.GeventExecutionContext.run",
    "ديستكونفيج_باكيندس_يكسيكوتيون_كونتيكست_يكسيكوتيون_كونتيكست": "distconfig.backends.execution_context.ExecutionContext",
    "ديستكونفيج_باكيندس_يكسيكوتيون_كونتيكست_يكسيكوتيون_كونتيكست_شغّل": "distconfig.backends.execution_context.ExecutionContext.run",
    "ديستكونفيج_وتيلس_ريسولف_دوتيد_اسم": "distconfig.utils.resolve_dotted_name",
}

DISTCONFIG3_CONSTS = {
}

IMPORT_MODULES = ['distconfig', 'distconfig.api', 'distconfig.backends.base', 'distconfig.backends.consul', 'distconfig.backends.execution_context', 'distconfig.config', 'distconfig.utils']
IMPORT_CHECK = r"(?<![\w.])(?:distconfig)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DISTCONFIG3_HELP = [
    "# distconfig3 - مكتبة distconfig للغة APL",
]

_DISTCONFIG3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _distconfig3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DISTCONFIG3_CONSTS:
        return DISTCONFIG3_CONSTS[word]
    if word in DISTCONFIG3_FUNCS:
        return DISTCONFIG3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DISTCONFIG3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DISTCONFIG3_TOKEN.sub(_distconfig3_replace, text)
