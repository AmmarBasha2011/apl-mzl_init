"""مولّد تلقائياً — مكتبة mzl_init لـ APL.

مكتبة mzl_init للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mzl_init، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MZL_INIT_FUNCS = {
    "مزل_ينيت_إعداد_بروجيكت_إعداد": "mzl_init.config.ProjectConfig",
    "مزل_ينيت_إعداد_بروجيكت_إعداد_اس_تيمبلات_كونتيكست": "mzl_init.config.ProjectConfig.as_template_context",
    "مزل_ينيت_برومبتس_جاثير_بروجيكت_إعداد": "mzl_init.prompts.gather_project_config",
    "مزل_ينيت_جينيراتور_بروجيكت_جينيراتور": "mzl_init.generator.ProjectGenerator",
    "مزل_ينيت_جينيراتور_بروجيكت_جينيراتور_برينت_تري": "mzl_init.generator.ProjectGenerator.print_tree",
    "مزل_ينيت_جينيراتور_بروجيكت_جينيراتور_جينيرات": "mzl_init.generator.ProjectGenerator.generate",
    "مزل_ينيت_دوكتور_شغّل_دوكتور": "mzl_init.doctor.run_doctor",
    "مزل_ينيت_رينديرير_تيمبلات_رينديرير": "mzl_init.renderer.TemplateRenderer",
    "مزل_ينيت_رينديرير_تيمبلات_رينديرير_تيمبلات_يكسيستس": "mzl_init.renderer.TemplateRenderer.template_exists",
    "مزل_ينيت_رينديرير_تيمبلات_رينديرير_ريندير": "mzl_init.renderer.TemplateRenderer.render",
    "مزل_ينيت_رينديرير_تيمبلات_رينديرير_ريندير_إلى_ملف": "mzl_init.renderer.TemplateRenderer.render_to_file",
    "مزل_ينيت_كلي_دوكتور": "mzl_init.cli.doctor",
    "مزل_ينيت_كلي_شغّل": "mzl_init.cli.run",
    "مزل_ينيت_كلي_مين": "mzl_init.cli.main",
    "مزل_ينيت_كلي_ينيت": "mzl_init.cli.init",
    "مزل_ينيت_كونستانتس_بروجيكت_نوع": "mzl_init.constants.ProjectType",
    "مزل_ينيت_كونستانتس_فراميورك": "mzl_init.constants.Framework",
}

MZL_INIT_CONSTS = {
    "مزل_ينيت_كونستانتس_بروجيكت_نوع_DEEP_ليرنينج": "mzl_init.constants.ProjectType.DEEP_LEARNING",
    "مزل_ينيت_كونستانتس_بروجيكت_نوع_LLM_APP": "mzl_init.constants.ProjectType.LLM_APP",
    "مزل_ينيت_كونستانتس_بروجيكت_نوع_NLP": "mzl_init.constants.ProjectType.NLP",
    "مزل_ينيت_كونستانتس_بروجيكت_نوع_تابولار": "mzl_init.constants.ProjectType.TABULAR",
    "مزل_ينيت_كونستانتس_بروجيكت_نوع_كومبوتير_فيسيون": "mzl_init.constants.ProjectType.COMPUTER_VISION",
    "مزل_ينيت_كونستانتس_فراميورك_بيتورتش": "mzl_init.constants.Framework.PYTORCH",
    "مزل_ينيت_كونستانتس_فراميورك_تينسورفلو": "mzl_init.constants.Framework.TENSORFLOW",
    "مزل_ينيت_كونستانتس_فراميورك_سكليرن": "mzl_init.constants.Framework.SKLEARN",
}

IMPORT_MODULES = ['mzl_init', 'mzl_init.cli', 'mzl_init.config', 'mzl_init.constants', 'mzl_init.doctor', 'mzl_init.generator', 'mzl_init.prompts', 'mzl_init.renderer']
IMPORT_CHECK = r"(?<![\w.])(?:mzl_init)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MZL_INIT_HELP = [
    "# mzl_init - مكتبة mzl_init للغة APL",
]

_MZL_INIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mzl_init_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MZL_INIT_CONSTS:
        return MZL_INIT_CONSTS[word]
    if word in MZL_INIT_FUNCS:
        return MZL_INIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MZL_INIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MZL_INIT_TOKEN.sub(_mzl_init_replace, text)
