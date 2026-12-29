Last updated: 2026-12-08

# مكتبة mzl_init للغة APL

مكتبة mzl_init للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mzl_init`.

## التثبيت

```
عمار مكتبة تحميل mzl_init
```

أو من داخل مشروعك:

```apl
استورد mzl_init
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mzl_init`، فلازم تكون متسطبة:

```
pip install mzl-init
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 17، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مزل_ينيت_إعداد_بروجيكت_إعداد` | `mzl_init.config.ProjectConfig` | دالة |
| `مزل_ينيت_إعداد_بروجيكت_إعداد_اس_تيمبلات_كونتيكست` | `mzl_init.config.ProjectConfig.as_template_context` | دالة |
| `مزل_ينيت_برومبتس_جاثير_بروجيكت_إعداد` | `mzl_init.prompts.gather_project_config` | دالة |
| `مزل_ينيت_جينيراتور_بروجيكت_جينيراتور` | `mzl_init.generator.ProjectGenerator` | دالة |
| `مزل_ينيت_جينيراتور_بروجيكت_جينيراتور_برينت_تري` | `mzl_init.generator.ProjectGenerator.print_tree` | دالة |
| `مزل_ينيت_جينيراتور_بروجيكت_جينيراتور_جينيرات` | `mzl_init.generator.ProjectGenerator.generate` | دالة |
| `مزل_ينيت_دوكتور_شغّل_دوكتور` | `mzl_init.doctor.run_doctor` | دالة |
| `مزل_ينيت_رينديرير_تيمبلات_رينديرير` | `mzl_init.renderer.TemplateRenderer` | دالة |
| `مزل_ينيت_رينديرير_تيمبلات_رينديرير_تيمبلات_يكسيستس` | `mzl_init.renderer.TemplateRenderer.template_exists` | دالة |
| `مزل_ينيت_رينديرير_تيمبلات_رينديرير_ريندير` | `mzl_init.renderer.TemplateRenderer.render` | دالة |
| `مزل_ينيت_رينديرير_تيمبلات_رينديرير_ريندير_إلى_ملف` | `mzl_init.renderer.TemplateRenderer.render_to_file` | دالة |
| `مزل_ينيت_كلي_دوكتور` | `mzl_init.cli.doctor` | دالة |
| `مزل_ينيت_كلي_شغّل` | `mzl_init.cli.run` | دالة |
| `مزل_ينيت_كلي_مين` | `mzl_init.cli.main` | دالة |
| `مزل_ينيت_كلي_ينيت` | `mzl_init.cli.init` | دالة |
| `مزل_ينيت_كونستانتس_بروجيكت_نوع` | `mzl_init.constants.ProjectType` | دالة |
| `مزل_ينيت_كونستانتس_فراميورك` | `mzl_init.constants.Framework` | دالة |
| `مزل_ينيت_كونستانتس_بروجيكت_نوع_DEEP_ليرنينج` | `mzl_init.constants.ProjectType.DEEP_LEARNING` | ثابت |
| `مزل_ينيت_كونستانتس_بروجيكت_نوع_LLM_APP` | `mzl_init.constants.ProjectType.LLM_APP` | ثابت |
| `مزل_ينيت_كونستانتس_بروجيكت_نوع_NLP` | `mzl_init.constants.ProjectType.NLP` | ثابت |
| `مزل_ينيت_كونستانتس_بروجيكت_نوع_تابولار` | `mzl_init.constants.ProjectType.TABULAR` | ثابت |
| `مزل_ينيت_كونستانتس_بروجيكت_نوع_كومبوتير_فيسيون` | `mzl_init.constants.ProjectType.COMPUTER_VISION` | ثابت |
| `مزل_ينيت_كونستانتس_فراميورك_بيتورتش` | `mzl_init.constants.Framework.PYTORCH` | ثابت |
| `مزل_ينيت_كونستانتس_فراميورك_تينسورفلو` | `mzl_init.constants.Framework.TENSORFLOW` | ثابت |
| `مزل_ينيت_كونستانتس_فراميورك_سكليرن` | `mzl_init.constants.Framework.SKLEARN` | ثابت |
