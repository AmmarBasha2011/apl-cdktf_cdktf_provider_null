"""مولّد تلقائياً — مكتبة cdktf_cdktf_provider_null لـ APL.

مكتبة cdktf_cdktf_provider_null للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cdktf_cdktf_provider_null، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CDKTF_CDKTF_PROVIDER_NULL_FUNCS = {
    "كدكتف_كدكتف_بروفيدير_نول_بروفيدير_نول_بروفيدير": "cdktf_cdktf_provider_null.provider.NullProvider",
    "كدكتف_كدكتف_بروفيدير_نول_بروفيدير_نول_بروفيدير_إعداد": "cdktf_cdktf_provider_null.provider.NullProviderConfig",
    "كدكتف_كدكتف_بروفيدير_نول_بروفيدير_نول_بروفيدير_جينيرات_إعداد_فور_يمبورت": "cdktf_cdktf_provider_null.provider.NullProvider.generate_config_for_import",
    "كدكتف_كدكتف_بروفيدير_نول_بروفيدير_نول_بروفيدير_ريسيت_الياس": "cdktf_cdktf_provider_null.provider.NullProvider.reset_alias",
    "كدكتف_كدكتف_بروفيدير_نول_بيانات_نول_بيانات_ساورك_بيانات_نول_بيانات_ساورك": "cdktf_cdktf_provider_null.data_null_data_source.DataNullDataSource",
    "كدكتف_كدكتف_بروفيدير_نول_بيانات_نول_بيانات_ساورك_بيانات_نول_بيانات_ساورك_إعداد": "cdktf_cdktf_provider_null.data_null_data_source.DataNullDataSourceConfig",
    "كدكتف_كدكتف_بروفيدير_نول_بيانات_نول_بيانات_ساورك_بيانات_نول_بيانات_ساورك_جينيرات_إعداد_فور_يمبورت": "cdktf_cdktf_provider_null.data_null_data_source.DataNullDataSource.generate_config_for_import",
    "كدكتف_كدكتف_بروفيدير_نول_بيانات_نول_بيانات_ساورك_بيانات_نول_بيانات_ساورك_ريسيت_يملك_كومبوتيد_افتراضي": "cdktf_cdktf_provider_null.data_null_data_source.DataNullDataSource.reset_has_computed_default",
    "كدكتف_كدكتف_بروفيدير_نول_بيانات_نول_بيانات_ساورك_بيانات_نول_بيانات_ساورك_ريسيت_ينبوتس": "cdktf_cdktf_provider_null.data_null_data_source.DataNullDataSource.reset_inputs",
    "كدكتف_كدكتف_بروفيدير_نول_ريساورك_ريساورك": "cdktf_cdktf_provider_null.resource.Resource",
    "كدكتف_كدكتف_بروفيدير_نول_ريساورك_ريساورك_إعداد": "cdktf_cdktf_provider_null.resource.ResourceConfig",
    "كدكتف_كدكتف_بروفيدير_نول_ريساورك_ريساورك_جينيرات_إعداد_فور_يمبورت": "cdktf_cdktf_provider_null.resource.Resource.generate_config_for_import",
    "كدكتف_كدكتف_بروفيدير_نول_ريساورك_ريساورك_ريسيت_تريجيرس": "cdktf_cdktf_provider_null.resource.Resource.reset_triggers",
}

CDKTF_CDKTF_PROVIDER_NULL_CONSTS = {
}

IMPORT_MODULES = ['cdktf_cdktf_provider_null', 'cdktf_cdktf_provider_null.data_null_data_source', 'cdktf_cdktf_provider_null.provider', 'cdktf_cdktf_provider_null.resource']
IMPORT_CHECK = r"(?<![\w.])(?:cdktf_cdktf_provider_null)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CDKTF_CDKTF_PROVIDER_NULL_HELP = [
    "# cdktf_cdktf_provider_null - مكتبة cdktf_cdktf_provider_null للغة APL",
]

_CDKTF_CDKTF_PROVIDER_NULL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cdktf_cdktf_provider_null_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CDKTF_CDKTF_PROVIDER_NULL_CONSTS:
        return CDKTF_CDKTF_PROVIDER_NULL_CONSTS[word]
    if word in CDKTF_CDKTF_PROVIDER_NULL_FUNCS:
        return CDKTF_CDKTF_PROVIDER_NULL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CDKTF_CDKTF_PROVIDER_NULL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CDKTF_CDKTF_PROVIDER_NULL_TOKEN.sub(_cdktf_cdktf_provider_null_replace, text)
