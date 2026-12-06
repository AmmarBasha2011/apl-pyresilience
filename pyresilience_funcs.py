"""مولّد تلقائياً — مكتبة pyresilience لـ APL.

مكتبة pyresilience للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyresilience، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYRESILIENCE_FUNCS = {
    "بيريسيلينك_كونتريب_بروميثيوس_بروميثيوس_ليستينير": "pyresilience.contrib.prometheus.PrometheusListener",
    "بيريسيلينك_كونتريب_دجانجو_ريسيلينت_عرض": "pyresilience.contrib.django.resilient_view",
    "بيريسيلينك_كونتريب_دجانجو_ريسيلينت_ميدليوار": "pyresilience.contrib.django.ResilientMiddleware",
    "بيريسيلينك_كونتريب_ريديس_ريديس_باكيند": "pyresilience.contrib.redis.RedisBackend",
    "بيريسيلينك_كونتريب_ريديس_ريديس_باكيند_احذف": "pyresilience.contrib.redis.RedisBackend.delete",
    "بيريسيلينك_كونتريب_ريديس_ريديس_باكيند_جلب": "pyresilience.contrib.redis.RedisBackend.get",
    "بيريسيلينك_كونتريب_ريديس_ريديس_باكيند_ضبط": "pyresilience.contrib.redis.RedisBackend.set",
    "بيريسيلينك_كونتريب_ريديس_ريديس_باكيند_ينكر": "pyresilience.contrib.redis.RedisBackend.incr",
    "بيريسيلينك_كونتريب_فاستابي_ريسيلينت_ديبيندينسي": "pyresilience.contrib.fastapi.ResilientDependency",
    "بيريسيلينك_كونتريب_فاستابي_ريسيلينت_ديبيندينسي_2": "pyresilience.contrib.fastapi.resilient_dependency",
    "بيريسيلينك_كونتريب_فاستابي_ريسيلينت_ديبيندينسي_استدعاء": "pyresilience.contrib.fastapi.ResilientDependency.call",
    "بيريسيلينك_كونتريب_فاستابي_ريسيلينت_ميدليوار": "pyresilience.contrib.fastapi.ResilientMiddleware",
    "بيريسيلينك_كونتريب_فلاسك_ريسيلينت_راوت": "pyresilience.contrib.flask.resilient_route",
    "بيريسيلينك_كونتريب_فلاسك_ريسيلينك": "pyresilience.contrib.flask.Resilience",
    "بيريسيلينك_كونتريب_فلاسك_ريسيلينك_استدعاء": "pyresilience.contrib.flask.Resilience.call",
    "بيريسيلينك_كونتريب_فلاسك_ريسيلينك_ينيت_اب": "pyresilience.contrib.flask.Resilience.init_app",
    "بيريسيلينك_كونتريب_هتب_إعادة_محاولة_بعد_تأخير": "pyresilience.contrib.http.retry_after_delay",
    "بيريسيلينك_كونتريب_هتب_إعادة_محاولة_عند_ستاتوس": "pyresilience.contrib.http.retry_on_status",
    "بيريسيلينك_كونتريب_هتب_معدل_حد_فيدباك": "pyresilience.contrib.http.rate_limit_feedback",
    "بيريسيلينك_كونتريب_وتيل_افتح_تيليميتري_ليستينير": "pyresilience.contrib.otel.OpenTelemetryListener",
}

PYRESILIENCE_CONSTS = {
    "بيريسيلينك_كونتريب_بروميثيوس_TYPE_تشيكينج": "pyresilience.contrib.prometheus.TYPE_CHECKING",
    "بيريسيلينك_كونتريب_هتب_بريماري_LIMIT_NAME": "pyresilience.contrib.http.PRIMARY_LIMIT_NAME",
    "بيريسيلينك_كونتريب_وتيل_TYPE_تشيكينج": "pyresilience.contrib.otel.TYPE_CHECKING",
}

IMPORT_MODULES = ['pyresilience', 'pyresilience.contrib.django', 'pyresilience.contrib.fastapi', 'pyresilience.contrib.flask', 'pyresilience.contrib.http', 'pyresilience.contrib.otel', 'pyresilience.contrib.prometheus', 'pyresilience.contrib.redis']
IMPORT_CHECK = r"(?<![\w.])(?:pyresilience)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYRESILIENCE_HELP = [
    "# pyresilience - مكتبة pyresilience للغة APL",
]

_PYRESILIENCE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyresilience_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYRESILIENCE_CONSTS:
        return PYRESILIENCE_CONSTS[word]
    if word in PYRESILIENCE_FUNCS:
        return PYRESILIENCE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYRESILIENCE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYRESILIENCE_TOKEN.sub(_pyresilience_replace, text)
