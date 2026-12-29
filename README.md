Last updated: 2026-12-06

# مكتبة distconfig3 للغة APL

مكتبة distconfig للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `distconfig`.

## التثبيت

```
عمار مكتبة تحميل distconfig3
```

أو من داخل مشروعك:

```apl
استورد distconfig
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `distconfig`، فلازم تكون متسطبة:

```
pip install distconfig3
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 25، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديستكونفيج_إعداد_إعداد` | `distconfig.config.Config` | دالة |
| `ديستكونفيج_إعداد_إعداد_جلب` | `distconfig.config.Config.get` | دالة |
| `ديستكونفيج_إعداد_إعداد_جلب_إعداد` | `distconfig.config.Config.get_config` | دالة |
| `ديستكونفيج_إعداد_إعداد_جلب_بايتات` | `distconfig.config.Config.get_bytes` | دالة |
| `ديستكونفيج_إعداد_إعداد_جلب_بولين` | `distconfig.config.Config.get_boolean` | دالة |
| `ديستكونفيج_إعداد_إعداد_جلب_صحيح` | `distconfig.config.Config.get_int` | دالة |
| `ديستكونفيج_إعداد_إعداد_جلب_عشري` | `distconfig.config.Config.get_float` | دالة |
| `ديستكونفيج_إعداد_إعداد_جلب_نص` | `distconfig.config.Config.get_string` | دالة |
| `ديستكونفيج_ابي_بروكسي` | `distconfig.api.Proxy` | دالة |
| `ديستكونفيج_ابي_بروكسي_جلب_إعداد` | `distconfig.api.Proxy.get_config` | دالة |
| `ديستكونفيج_ابي_بروكسي_كونفيجور` | `distconfig.api.Proxy.configure` | دالة |
| `ديستكونفيج_باكيندس_أساس_أساس_باكيند` | `distconfig.backends.base.BaseBackend` | دالة |
| `ديستكونفيج_باكيندس_أساس_أساس_باكيند_أضف_ليستينير` | `distconfig.backends.base.BaseBackend.add_listener` | دالة |
| `ديستكونفيج_باكيندس_أساس_أساس_باكيند_احذف_ليستينير` | `distconfig.backends.base.BaseBackend.remove_listener` | دالة |
| `ديستكونفيج_باكيندس_أساس_أساس_باكيند_جلب` | `distconfig.backends.base.BaseBackend.get` | دالة |
| `ديستكونفيج_باكيندس_أساس_أساس_باكيند_جلب_راو` | `distconfig.backends.base.BaseBackend.get_raw` | دالة |
| `ديستكونفيج_باكيندس_كونسول_كونسول_باكيند` | `distconfig.backends.consul.ConsulBackend` | دالة |
| `ديستكونفيج_باكيندس_كونسول_كونسول_باكيند_جلب_راو` | `distconfig.backends.consul.ConsulBackend.get_raw` | دالة |
| `ديستكونفيج_باكيندس_يكسيكوتيون_كونتيكست_ثريدينج_يكسيكوتيون_كونتيكست` | `distconfig.backends.execution_context.ThreadingExecutionContext` | دالة |
| `ديستكونفيج_باكيندس_يكسيكوتيون_كونتيكست_ثريدينج_يكسيكوتيون_كونتيكست_شغّل` | `distconfig.backends.execution_context.ThreadingExecutionContext.run` | دالة |
| `ديستكونفيج_باكيندس_يكسيكوتيون_كونتيكست_جيفينت_يكسيكوتيون_كونتيكست` | `distconfig.backends.execution_context.GeventExecutionContext` | دالة |
| `ديستكونفيج_باكيندس_يكسيكوتيون_كونتيكست_جيفينت_يكسيكوتيون_كونتيكست_شغّل` | `distconfig.backends.execution_context.GeventExecutionContext.run` | دالة |
| `ديستكونفيج_باكيندس_يكسيكوتيون_كونتيكست_يكسيكوتيون_كونتيكست` | `distconfig.backends.execution_context.ExecutionContext` | دالة |
| `ديستكونفيج_باكيندس_يكسيكوتيون_كونتيكست_يكسيكوتيون_كونتيكست_شغّل` | `distconfig.backends.execution_context.ExecutionContext.run` | دالة |
| `ديستكونفيج_وتيلس_ريسولف_دوتيد_اسم` | `distconfig.utils.resolve_dotted_name` | دالة |
