# مكتبة bc_python_hcl2 للغة APL

مكتبة hcl2 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hcl2`.

## التثبيت

```
عمار مكتبة تحميل bc_python_hcl2
```

أو من داخل مشروعك:

```apl
استورد hcl2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hcl2`، فلازم تكون متسطبة:

```
pip install bc-python-hcl2
```

## الكلمات اللي بتضيفها

**49 عنصراً عربياً** (الدوال: 43، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هكل_2_ابي_حمّل` | `hcl2.api.load` | دالة |
| `هكل_2_ابي_لودس` | `hcl2.api.loads` | دالة |
| `هكل_2_بارسير_ستريب_سطر_كومينت` | `hcl2.parser.strip_line_comment` | دالة |
| `هكل_2_بارسير_هكل_2` | `hcl2.parser.Hcl2` | دالة |
| `هكل_2_بارسير_هكل_2_بارس` | `hcl2.parser.Hcl2.parse` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير` | `hcl2.transformer.DictTransformer` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_إلى_نص_دولار` | `hcl2.transformer.DictTransformer.to_string_dollar` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_اتر_سبلات` | `hcl2.transformer.DictTransformer.attr_splat` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_اتر_سبلات_يكسبر_تيرم` | `hcl2.transformer.DictTransformer.attr_splat_expr_term` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_اتريبوت` | `hcl2.transformer.DictTransformer.attribute` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_ارجومينتس` | `hcl2.transformer.DictTransformer.arguments` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_بدء` | `hcl2.transformer.DictTransformer.start` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_بروفيدير_فونكتيون_استدعاء` | `hcl2.transformer.DictTransformer.provider_function_call` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_بلوك` | `hcl2.transformer.DictTransformer.block` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_بودي` | `hcl2.transformer.DictTransformer.body` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_بيناري_تيرم` | `hcl2.transformer.DictTransformer.binary_term` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_بيناري_وب` | `hcl2.transformer.DictTransformer.binary_op` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_بيناري_وبيراتور` | `hcl2.transformer.DictTransformer.binary_operator` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_جلب_اتر` | `hcl2.transformer.DictTransformer.get_attr` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_جلب_اتر_يكسبر_تيرم` | `hcl2.transformer.DictTransformer.get_attr_expr_term` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_ستريب_جديد_سطر_توكينس` | `hcl2.transformer.DictTransformer.strip_new_line_tokens` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_ستريب_كوتيس` | `hcl2.transformer.DictTransformer.strip_quotes` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_صحيح_ليت` | `hcl2.transformer.DictTransformer.int_lit` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_صف` | `hcl2.transformer.DictTransformer.tuple` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_عشري_ليت` | `hcl2.transformer.DictTransformer.float_lit` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_فهرس` | `hcl2.transformer.DictTransformer.index` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_فهرس_يكسبر_تيرم` | `hcl2.transformer.DictTransformer.index_expr_term` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_فور_صف_يكسبر` | `hcl2.transformer.DictTransformer.for_tuple_expr` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_فور_كوند` | `hcl2.transformer.DictTransformer.for_cond` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_فور_وبجيكت_يكسبر` | `hcl2.transformer.DictTransformer.for_object_expr` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_فور_ينترو` | `hcl2.transformer.DictTransformer.for_intro` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_فول_سبلات` | `hcl2.transformer.DictTransformer.full_splat` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_فول_سبلات_يكسبر_تيرم` | `hcl2.transformer.DictTransformer.full_splat_expr_term` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_فونكتيون_استدعاء` | `hcl2.transformer.DictTransformer.function_call` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_كونديتيونال` | `hcl2.transformer.DictTransformer.conditional` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_هيريدوك_تيمبلات` | `hcl2.transformer.DictTransformer.heredoc_template` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_هيريدوك_تيمبلات_تريم` | `hcl2.transformer.DictTransformer.heredoc_template_trim` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_وبجيكت` | `hcl2.transformer.DictTransformer.object` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_وبجيكت_يليم` | `hcl2.transformer.DictTransformer.object_elem` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_وناري_وب` | `hcl2.transformer.DictTransformer.unary_op` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_يدينتيفير` | `hcl2.transformer.DictTransformer.identifier` | دالة |
| `هكل_2_ترانسفورمير_قاموس_ترانسفورمير_يكسبر_تيرم` | `hcl2.transformer.DictTransformer.expr_term` | دالة |
| `هكل_2_ترانسفورمير_هيريدوك` | `hcl2.transformer.Heredoc` | دالة |
| `هكل_2_END_LINE` | `hcl2.END_LINE` | ثابت |
| `هكل_2_START_LINE` | `hcl2.START_LINE` | ثابت |
| `هكل_2_بارسير_LARK_جرامار` | `hcl2.parser.LARK_GRAMMAR` | ثابت |
| `هكل_2_ترانسفورمير_END_LINE` | `hcl2.transformer.END_LINE` | ثابت |
| `هكل_2_ترانسفورمير_START_LINE` | `hcl2.transformer.START_LINE` | ثابت |
| `هكل_2_ترانسفورمير_TYPE_تشيكينج` | `hcl2.transformer.TYPE_CHECKING` | ثابت |
