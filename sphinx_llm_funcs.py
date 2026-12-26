"""مولّد تلقائياً — مكتبة sphinx_llm لـ APL.

مكتبة sphinx_llm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sphinx_llm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPHINX_LLM_FUNCS = {
    "مكتبة_إعداد_تولس_ابلي_بريماري_إعداد": "sphinx_llm.config_tools.apply_primary_config",
    "مكتبة_إعداد_تولس_اكتب_بريماري_إعداد": "sphinx_llm.config_tools.write_primary_config",
    "مكتبة_إعداد_تولس_بريماري_إعداد_تشانج": "sphinx_llm.config_tools.PrimaryConfigChange",
    "مكتبة_إعداد_تولس_تشانجيد_ينف_إعداد": "sphinx_llm.config_tools.changed_env_config",
    "مكتبة_إعداد_تولس_حمّل_بريماري_إعداد": "sphinx_llm.config_tools.load_primary_config",
    "مكتبة_إعداد_تولس_ديكود_إعداد_قيمة": "sphinx_llm.config_tools.decode_config_value",
    "مكتبة_إعداد_تولس_سنابشوت_ينف_إعداد": "sphinx_llm.config_tools.snapshot_env_config",
    "مكتبة_إعداد_تولس_فرّغ_بريماري_إعداد": "sphinx_llm.config_tools.dump_primary_config",
    "مكتبة_إعداد_تولس_ينف_إعداد_قيم": "sphinx_llm.config_tools.env_config_values",
    "مكتبة_إعداد_تولس_ينكود_إعداد_قيمة": "sphinx_llm.config_tools.encode_config_value",
    "مكتبة_تكست_جلب_لمس_تكست_فهرس_مسار": "sphinx_llm.txt.get_llms_txt_index_path",
    "مكتبة_تكست_ريسولف_ماركدون_تارجيتس": "sphinx_llm.txt.resolve_markdown_targets",
    "مكتبة_تكست_سوماري_خيارات": "sphinx_llm.txt.SummaryOptions",
    "مكتبة_تكست_سيتوب": "sphinx_llm.txt.setup",
    "مكتبة_تكست_ماركدون_جينيراتور": "sphinx_llm.txt.MarkdownGenerator",
    "مكتبة_تكست_ماركدون_جينيراتور_أضف_ديسكوفيري_ميتاداتا": "sphinx_llm.txt.MarkdownGenerator.add_discovery_metadata",
    "مكتبة_تكست_ماركدون_جينيراتور_إنشاء_سيتيماب": "sphinx_llm.txt.MarkdownGenerator.create_sitemap",
    "مكتبة_تكست_ماركدون_جينيراتور_إنشاء_نيستيد_سيتيمابس": "sphinx_llm.txt.MarkdownGenerator.create_nested_sitemaps",
    "مكتبة_تكست_ماركدون_جينيراتور_انسخ_ماركدون_فيليس": "sphinx_llm.txt.MarkdownGenerator.copy_markdown_files",
    "مكتبة_تكست_ماركدون_جينيراتور_بويلد_كوستوم_لمس_تكست": "sphinx_llm.txt.MarkdownGenerator.build_custom_llms_txt",
    "مكتبة_تكست_ماركدون_جينيراتور_بويلد_لمس_تكست": "sphinx_llm.txt.MarkdownGenerator.build_llms_txt",
    "مكتبة_تكست_ماركدون_جينيراتور_بويلد_لمس_فول_تكست": "sphinx_llm.txt.MarkdownGenerator.build_llms_full_txt",
    "مكتبة_تكست_ماركدون_جينيراتور_بويلد_ماركدون_فيليس": "sphinx_llm.txt.MarkdownGenerator.build_markdown_files",
    "مكتبة_تكست_ماركدون_جينيراتور_جلب_باج_ديسكريبتيون": "sphinx_llm.txt.MarkdownGenerator.get_page_description",
    "مكتبة_تكست_ماركدون_جينيراتور_جلب_بروجيكت_ديسكريبتيون": "sphinx_llm.txt.MarkdownGenerator.get_project_description",
    "مكتبة_تكست_ماركدون_جينيراتور_جينيرات_باج_سوماري": "sphinx_llm.txt.MarkdownGenerator.generate_page_summary",
    "مكتبة_تكست_ماركدون_جينيراتور_سيتوب": "sphinx_llm.txt.MarkdownGenerator.setup",
    "مكتبة_تكست_ماركدون_جينيراتور_كومبين_بويلدس": "sphinx_llm.txt.MarkdownGenerator.combine_builds",
    "مكتبة_تكست_ماركدون_جينيراتور_يكستراكت_تيتل_فروم_ماركدون": "sphinx_llm.txt.MarkdownGenerator.extract_title_from_markdown",
    "مكتبة_تكست_ماركدون_جينيراتور_يكستراكت_ديسكريبتيون_فروم_ماركدون": "sphinx_llm.txt.MarkdownGenerator.extract_description_from_markdown",
    "مكتبة_تكست_ماركدون_لياوت": "sphinx_llm.txt.MarkdownLayout",
    "مكتبة_تكست_نورماليز_سوفيكس_نمط": "sphinx_llm.txt.normalize_suffix_mode",
    "مكتبة_دوكريف_اكتب_سوماري_ريبورت": "sphinx_llm.docref.write_summary_report",
    "مكتبة_دوكريف_بورج_دوكريف_بيانات": "sphinx_llm.docref.purge_docref_data",
    "مكتبة_دوكريف_جينيرات_سوماري": "sphinx_llm.docref.generate_summary",
    "مكتبة_دوكريف_حدّث_سوماريس": "sphinx_llm.docref.update_summaries",
    "مكتبة_دوكريف_دوكريف": "sphinx_llm.docref.Docref",
    "مكتبة_دوكريف_دوكريف_شغّل": "sphinx_llm.docref.Docref.run",
    "مكتبة_دوكريف_دوكريف_نود": "sphinx_llm.docref.DocrefNode",
    "مكتبة_دوكريف_ريسولف_دوكريفس": "sphinx_llm.docref.resolve_docrefs",
    "مكتبة_دوكريف_سيتوب": "sphinx_llm.docref.setup",
    "مكتبة_دوكريف_ميرج_دوكريف_بيانات": "sphinx_llm.docref.merge_docref_data",
    "مكتبة_سوماري_سوماري_فينجيربرينت": "sphinx_llm.summary.summary_fingerprint",
    "مكتبة_سوماري_سوماريز_نص": "sphinx_llm.summary.summarize_text",
    "مكتبة_سوماري_سيتوب": "sphinx_llm.summary.setup",
    "مكتبة_سوماري_مالفورميد_سوماري_ريسبونس_خطأ": "sphinx_llm.summary.MalformedSummaryResponseError",
    "مكتبة_سوماري_ميسينج_جينيراتيون_ديبيندينسيس_خطأ": "sphinx_llm.summary.MissingGenerationDependenciesError",
    "مكتبة_سوماري_ينسيكور_يندبوينت_خطأ": "sphinx_llm.summary.InsecureEndpointError",
    "مكتبة_ماركدون_بويلدير_سفينكس_لم_ماركدون_بويلدير": "sphinx_llm.markdown_builder.SphinxLlmMarkdownBuilder",
    "مكتبة_ماركدون_بويلدير_سفينكس_لم_ماركدون_بويلدير_جلب_تارجيت_وري": "sphinx_llm.markdown_builder.SphinxLlmMarkdownBuilder.get_target_uri",
    "مكتبة_ماركدون_بويلدير_سفينكس_لم_ماركدون_بويلدير_جلب_ريلاتيف_وري": "sphinx_llm.markdown_builder.SphinxLlmMarkdownBuilder.get_relative_uri",
    "مكتبة_ماركدون_بويلدير_سفينكس_لم_ماركدون_بويلدير_فينيش": "sphinx_llm.markdown_builder.SphinxLlmMarkdownBuilder.finish",
    "مكتبة_ماركدون_بويلدير_سفينكس_لم_ماركدون_بويلدير_لينك_توكين": "sphinx_llm.markdown_builder.SphinxLlmMarkdownBuilder.link_token",
    "مكتبة_ماركدون_بويلدير_سفينكس_لم_ماركدون_ترانسلاتور": "sphinx_llm.markdown_builder.SphinxLlmMarkdownTranslator",
    "مكتبة_ماركدون_بويلدير_سفينكس_لم_ماركدون_ترانسلاتور_ديبارت_ديسك_سيجناتور": "sphinx_llm.markdown_builder.SphinxLlmMarkdownTranslator.depart_desc_signature",
    "مكتبة_ماركدون_بويلدير_سفينكس_لم_ماركدون_ترانسلاتور_فيسيت_ديسك_سيجناتور": "sphinx_llm.markdown_builder.SphinxLlmMarkdownTranslator.visit_desc_signature",
    "مكتبة_ماركدون_بويلدير_سفينكس_لم_ماركدون_ترانسلاتور_فيسيت_راو": "sphinx_llm.markdown_builder.SphinxLlmMarkdownTranslator.visit_raw",
    "مكتبة_ماركدون_بويلدير_سفينكس_لم_ماركدون_ترانسلاتور_ونكنون_فيسيت": "sphinx_llm.markdown_builder.SphinxLlmMarkdownTranslator.unknown_visit",
    "مكتبة_ماركدون_بويلدير_فاليدات_سوبريس_ونكنون_نود_وارنينجس": "sphinx_llm.markdown_builder.validate_suppress_unknown_node_warnings",
    "مكتبة_ماركدون_بويلدير_لينك_تارجيت": "sphinx_llm.markdown_builder.LinkTarget",
    "مكتبة_يكستراكت_بروس_ماركدون_أسطر_إلى_بلين_نص": "sphinx_llm.extract_prose.markdown_lines_to_plain_text",
    "مكتبة_يكستراكت_بروس_ماركدون_إلى_بلين_نص": "sphinx_llm.extract_prose.markdown_to_plain_text",
    "مكتبة_يكستراكت_بروس_يكستراكت_بروس": "sphinx_llm.extract_prose.extract_prose",
}

SPHINX_LLM_CONSTS = {
    "مكتبة_إعداد_تولس_إعداد_سنابشوت_بريوريتي": "sphinx_llm.config_tools.CONFIG_SNAPSHOT_PRIORITY",
    "مكتبة_إعداد_تولس_بريماري_إعداد_ENV": "sphinx_llm.config_tools.PRIMARY_CONFIG_ENV",
    "مكتبة_إعداد_تولس_بريماري_إعداد_TYPE_KEY": "sphinx_llm.config_tools.PRIMARY_CONFIG_TYPE_KEY",
    "مكتبة_إعداد_تولس_بريماري_إعداد_فيلينام": "sphinx_llm.config_tools.PRIMARY_CONFIG_FILENAME",
    "مكتبة_تكست_EXTRA_BODY_ENV": "sphinx_llm.txt.EXTRA_BODY_ENV",
    "مكتبة_تكست_EXTRA_BODY_إعداد": "sphinx_llm.txt.EXTRA_BODY_CONFIG",
    "مكتبة_تكست_LINK_TOKEN_بريفيكس": "sphinx_llm.txt.LINK_TOKEN_PREFIX",
    "مكتبة_تكست_LINK_تارجيتس_فيلينام": "sphinx_llm.txt.LINK_TARGETS_FILENAME",
    "مكتبة_تكست_إعداد_سنابشوت_بريوريتي": "sphinx_llm.txt.CONFIG_SNAPSHOT_PRIORITY",
    "مكتبة_تكست_افتراضي_API_KEY_ENV": "sphinx_llm.txt.DEFAULT_API_KEY_ENV",
    "مكتبة_تكست_افتراضي_ريسونينج_يفورت": "sphinx_llm.txt.DEFAULT_REASONING_EFFORT",
    "مكتبة_تكست_بريسيرف_ونكنون_NODES_إعداد": "sphinx_llm.txt.PRESERVE_UNKNOWN_NODES_CONFIG",
    "مكتبة_تكست_بريماري_إعداد_ENV": "sphinx_llm.txt.PRIMARY_CONFIG_ENV",
    "مكتبة_تكست_سوبريس_ونكنون_NODE_وارنينجس_إعداد": "sphinx_llm.txt.SUPPRESS_UNKNOWN_NODE_WARNINGS_CONFIG",
    "مكتبة_تكست_سوماري_CACHE_فيرسيون": "sphinx_llm.txt.SUMMARY_CACHE_VERSION",
    "مكتبة_تكست_ماركدون_لياوت_ألحق": "sphinx_llm.txt.MarkdownLayout.APPEND",
    "مكتبة_تكست_ماركدون_لياوت_ألحق_NO_SLASH": "sphinx_llm.txt.MarkdownLayout.APPEND_NO_SLASH",
    "مكتبة_تكست_ماركدون_لياوت_ريبلاك": "sphinx_llm.txt.MarkdownLayout.REPLACE",
    "مكتبة_دوكريف_CACHE_اتريبوت": "sphinx_llm.docref.CACHE_ATTRIBUTE",
    "مكتبة_دوكريف_ENV_فيرسيون": "sphinx_llm.docref.ENV_VERSION",
    "مكتبة_دوكريف_افتراضي_TITLE_بريفيكس": "sphinx_llm.docref.DEFAULT_TITLE_PREFIX",
    "مكتبة_دوكريف_افتراضي_VISIT_LINK_CLASS": "sphinx_llm.docref.DEFAULT_VISIT_LINK_CLASS",
    "مكتبة_دوكريف_افتراضي_VISIT_LINK_TEXT": "sphinx_llm.docref.DEFAULT_VISIT_LINK_TEXT",
    "مكتبة_دوكريف_ريبورت_فيلينام": "sphinx_llm.docref.REPORT_FILENAME",
    "مكتبة_دوكريف_ريكويستس_اتريبوت": "sphinx_llm.docref.REQUESTS_ATTRIBUTE",
    "مكتبة_دوكريف_يفيكتيف_اتريبوت": "sphinx_llm.docref.EFFECTIVE_ATTRIBUTE",
    "مكتبة_سوماري_افتراضي_API_KEY_ENV": "sphinx_llm.summary.DEFAULT_API_KEY_ENV",
    "مكتبة_سوماري_افتراضي_MODEL": "sphinx_llm.summary.DEFAULT_MODEL",
    "مكتبة_سوماري_افتراضي_MODEL_ENV": "sphinx_llm.summary.DEFAULT_MODEL_ENV",
    "مكتبة_سوماري_افتراضي_ريسونينج_يفورت": "sphinx_llm.summary.DEFAULT_REASONING_EFFORT",
    "مكتبة_سوماري_افتراضي_ريسونينج_يفورت_ENV": "sphinx_llm.summary.DEFAULT_REASONING_EFFORT_ENV",
    "مكتبة_سوماري_سوماري_برومبت": "sphinx_llm.summary.SUMMARY_PROMPT",
    "مكتبة_سوماري_سوماري_برومبت_فيرسيون": "sphinx_llm.summary.SUMMARY_PROMPT_VERSION",
    "مكتبة_سوماري_سوماري_تيمبيراتور": "sphinx_llm.summary.SUMMARY_TEMPERATURE",
    "مكتبة_سوماري_سيستيم_برومبت": "sphinx_llm.summary.SYSTEM_PROMPT",
    "مكتبة_ماركدون_بويلدير_LINK_TOKEN_بريفيكس": "sphinx_llm.markdown_builder.LINK_TOKEN_PREFIX",
    "مكتبة_ماركدون_بويلدير_LINK_تارجيتس_فيلينام": "sphinx_llm.markdown_builder.LINK_TARGETS_FILENAME",
    "مكتبة_ماركدون_بويلدير_بريسيرف_ونكنون_NODES_إعداد": "sphinx_llm.markdown_builder.PRESERVE_UNKNOWN_NODES_CONFIG",
    "مكتبة_ماركدون_بويلدير_سوبريس_ونكنون_NODE_وارنينجس_إعداد": "sphinx_llm.markdown_builder.SUPPRESS_UNKNOWN_NODE_WARNINGS_CONFIG",
}

IMPORT_MODULES = ['sphinx_llm', 'sphinx_llm.config_tools', 'sphinx_llm.docref', 'sphinx_llm.extract_prose', 'sphinx_llm.markdown_builder', 'sphinx_llm.summary', 'sphinx_llm.txt']
IMPORT_CHECK = r"(?<![\w.])(?:sphinx_llm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPHINX_LLM_HELP = [
    "# sphinx_llm - مكتبة sphinx_llm للغة APL",
]

_SPHINX_LLM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sphinx_llm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPHINX_LLM_CONSTS:
        return SPHINX_LLM_CONSTS[word]
    if word in SPHINX_LLM_FUNCS:
        return SPHINX_LLM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPHINX_LLM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPHINX_LLM_TOKEN.sub(_sphinx_llm_replace, text)
