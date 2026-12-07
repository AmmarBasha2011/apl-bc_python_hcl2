"""مولّد تلقائياً — مكتبة bc_python_hcl2 لـ APL.

مكتبة hcl2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hcl2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BC_PYTHON_HCL2_FUNCS = {
    "هكل_2_ابي_حمّل": "hcl2.api.load",
    "هكل_2_ابي_لودس": "hcl2.api.loads",
    "هكل_2_بارسير_ستريب_سطر_كومينت": "hcl2.parser.strip_line_comment",
    "هكل_2_بارسير_هكل_2": "hcl2.parser.Hcl2",
    "هكل_2_بارسير_هكل_2_بارس": "hcl2.parser.Hcl2.parse",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير": "hcl2.transformer.DictTransformer",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_إلى_نص_دولار": "hcl2.transformer.DictTransformer.to_string_dollar",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_اتر_سبلات": "hcl2.transformer.DictTransformer.attr_splat",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_اتر_سبلات_يكسبر_تيرم": "hcl2.transformer.DictTransformer.attr_splat_expr_term",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_اتريبوت": "hcl2.transformer.DictTransformer.attribute",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_ارجومينتس": "hcl2.transformer.DictTransformer.arguments",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_بدء": "hcl2.transformer.DictTransformer.start",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_بروفيدير_فونكتيون_استدعاء": "hcl2.transformer.DictTransformer.provider_function_call",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_بلوك": "hcl2.transformer.DictTransformer.block",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_بودي": "hcl2.transformer.DictTransformer.body",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_بيناري_تيرم": "hcl2.transformer.DictTransformer.binary_term",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_بيناري_وب": "hcl2.transformer.DictTransformer.binary_op",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_بيناري_وبيراتور": "hcl2.transformer.DictTransformer.binary_operator",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_جلب_اتر": "hcl2.transformer.DictTransformer.get_attr",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_جلب_اتر_يكسبر_تيرم": "hcl2.transformer.DictTransformer.get_attr_expr_term",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_ستريب_جديد_سطر_توكينس": "hcl2.transformer.DictTransformer.strip_new_line_tokens",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_ستريب_كوتيس": "hcl2.transformer.DictTransformer.strip_quotes",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_صحيح_ليت": "hcl2.transformer.DictTransformer.int_lit",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_صف": "hcl2.transformer.DictTransformer.tuple",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_عشري_ليت": "hcl2.transformer.DictTransformer.float_lit",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_فهرس": "hcl2.transformer.DictTransformer.index",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_فهرس_يكسبر_تيرم": "hcl2.transformer.DictTransformer.index_expr_term",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_فور_صف_يكسبر": "hcl2.transformer.DictTransformer.for_tuple_expr",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_فور_كوند": "hcl2.transformer.DictTransformer.for_cond",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_فور_وبجيكت_يكسبر": "hcl2.transformer.DictTransformer.for_object_expr",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_فور_ينترو": "hcl2.transformer.DictTransformer.for_intro",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_فول_سبلات": "hcl2.transformer.DictTransformer.full_splat",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_فول_سبلات_يكسبر_تيرم": "hcl2.transformer.DictTransformer.full_splat_expr_term",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_فونكتيون_استدعاء": "hcl2.transformer.DictTransformer.function_call",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_كونديتيونال": "hcl2.transformer.DictTransformer.conditional",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_هيريدوك_تيمبلات": "hcl2.transformer.DictTransformer.heredoc_template",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_هيريدوك_تيمبلات_تريم": "hcl2.transformer.DictTransformer.heredoc_template_trim",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_وبجيكت": "hcl2.transformer.DictTransformer.object",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_وبجيكت_يليم": "hcl2.transformer.DictTransformer.object_elem",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_وناري_وب": "hcl2.transformer.DictTransformer.unary_op",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_يدينتيفير": "hcl2.transformer.DictTransformer.identifier",
    "هكل_2_ترانسفورمير_قاموس_ترانسفورمير_يكسبر_تيرم": "hcl2.transformer.DictTransformer.expr_term",
    "هكل_2_ترانسفورمير_هيريدوك": "hcl2.transformer.Heredoc",
}

BC_PYTHON_HCL2_CONSTS = {
    "هكل_2_END_LINE": "hcl2.END_LINE",
    "هكل_2_START_LINE": "hcl2.START_LINE",
    "هكل_2_بارسير_LARK_جرامار": "hcl2.parser.LARK_GRAMMAR",
    "هكل_2_ترانسفورمير_END_LINE": "hcl2.transformer.END_LINE",
    "هكل_2_ترانسفورمير_START_LINE": "hcl2.transformer.START_LINE",
    "هكل_2_ترانسفورمير_TYPE_تشيكينج": "hcl2.transformer.TYPE_CHECKING",
}

IMPORT_MODULES = ['hcl2', 'hcl2.api', 'hcl2.parser', 'hcl2.transformer']
IMPORT_CHECK = r"(?<![\w.])(?:hcl2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BC_PYTHON_HCL2_HELP = [
    "# bc_python_hcl2 - مكتبة hcl2 للغة APL",
]

_BC_PYTHON_HCL2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bc_python_hcl2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BC_PYTHON_HCL2_CONSTS:
        return BC_PYTHON_HCL2_CONSTS[word]
    if word in BC_PYTHON_HCL2_FUNCS:
        return BC_PYTHON_HCL2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BC_PYTHON_HCL2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BC_PYTHON_HCL2_TOKEN.sub(_bc_python_hcl2_replace, text)
