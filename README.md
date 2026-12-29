Last updated: 2026-12-06

# مكتبة pyresilience للغة APL

مكتبة pyresilience للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyresilience`.

## التثبيت

```
عمار مكتبة تحميل pyresilience
```

أو من داخل مشروعك:

```apl
استورد pyresilience
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyresilience`، فلازم تكون متسطبة:

```
pip install pyresilience
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 20، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيريسيلينك_كونتريب_بروميثيوس_بروميثيوس_ليستينير` | `pyresilience.contrib.prometheus.PrometheusListener` | دالة |
| `بيريسيلينك_كونتريب_دجانجو_ريسيلينت_عرض` | `pyresilience.contrib.django.resilient_view` | دالة |
| `بيريسيلينك_كونتريب_دجانجو_ريسيلينت_ميدليوار` | `pyresilience.contrib.django.ResilientMiddleware` | دالة |
| `بيريسيلينك_كونتريب_ريديس_ريديس_باكيند` | `pyresilience.contrib.redis.RedisBackend` | دالة |
| `بيريسيلينك_كونتريب_ريديس_ريديس_باكيند_احذف` | `pyresilience.contrib.redis.RedisBackend.delete` | دالة |
| `بيريسيلينك_كونتريب_ريديس_ريديس_باكيند_جلب` | `pyresilience.contrib.redis.RedisBackend.get` | دالة |
| `بيريسيلينك_كونتريب_ريديس_ريديس_باكيند_ضبط` | `pyresilience.contrib.redis.RedisBackend.set` | دالة |
| `بيريسيلينك_كونتريب_ريديس_ريديس_باكيند_ينكر` | `pyresilience.contrib.redis.RedisBackend.incr` | دالة |
| `بيريسيلينك_كونتريب_فاستابي_ريسيلينت_ديبيندينسي` | `pyresilience.contrib.fastapi.ResilientDependency` | دالة |
| `بيريسيلينك_كونتريب_فاستابي_ريسيلينت_ديبيندينسي_2` | `pyresilience.contrib.fastapi.resilient_dependency` | دالة |
| `بيريسيلينك_كونتريب_فاستابي_ريسيلينت_ديبيندينسي_استدعاء` | `pyresilience.contrib.fastapi.ResilientDependency.call` | دالة |
| `بيريسيلينك_كونتريب_فاستابي_ريسيلينت_ميدليوار` | `pyresilience.contrib.fastapi.ResilientMiddleware` | دالة |
| `بيريسيلينك_كونتريب_فلاسك_ريسيلينت_راوت` | `pyresilience.contrib.flask.resilient_route` | دالة |
| `بيريسيلينك_كونتريب_فلاسك_ريسيلينك` | `pyresilience.contrib.flask.Resilience` | دالة |
| `بيريسيلينك_كونتريب_فلاسك_ريسيلينك_استدعاء` | `pyresilience.contrib.flask.Resilience.call` | دالة |
| `بيريسيلينك_كونتريب_فلاسك_ريسيلينك_ينيت_اب` | `pyresilience.contrib.flask.Resilience.init_app` | دالة |
| `بيريسيلينك_كونتريب_هتب_إعادة_محاولة_بعد_تأخير` | `pyresilience.contrib.http.retry_after_delay` | دالة |
| `بيريسيلينك_كونتريب_هتب_إعادة_محاولة_عند_ستاتوس` | `pyresilience.contrib.http.retry_on_status` | دالة |
| `بيريسيلينك_كونتريب_هتب_معدل_حد_فيدباك` | `pyresilience.contrib.http.rate_limit_feedback` | دالة |
| `بيريسيلينك_كونتريب_وتيل_افتح_تيليميتري_ليستينير` | `pyresilience.contrib.otel.OpenTelemetryListener` | دالة |
| `بيريسيلينك_كونتريب_بروميثيوس_TYPE_تشيكينج` | `pyresilience.contrib.prometheus.TYPE_CHECKING` | ثابت |
| `بيريسيلينك_كونتريب_هتب_بريماري_LIMIT_NAME` | `pyresilience.contrib.http.PRIMARY_LIMIT_NAME` | ثابت |
| `بيريسيلينك_كونتريب_وتيل_TYPE_تشيكينج` | `pyresilience.contrib.otel.TYPE_CHECKING` | ثابت |
