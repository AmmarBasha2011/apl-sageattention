"""مولّد تلقائياً — مكتبة sageattention لـ APL.

مكتبة sageattention للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sageattention، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SAGEATTENTION_FUNCS = {
    "ساجيتينتيون_اتن_قك_صحيح_8_بلوك_فارلين_فوروارد": "sageattention.attn_qk_int8_block_varlen.forward",
    "ساجيتينتيون_اتن_قك_صحيح_8_بير_بلوك_فوروارد": "sageattention.attn_qk_int8_per_block.forward",
    "ساجيتينتيون_اتن_قك_صحيح_8_بير_بلوك_كاوسال_فارلين_فوروارد": "sageattention.attn_qk_int8_per_block_causal_varlen.forward",
    "ساجيتينتيون_اتن_قك_صحيح_8_بير_بلوك_كاوسال_فوروارد": "sageattention.attn_qk_int8_per_block_causal.forward",
    "ساجيتينتيون_اتن_قك_صحيح_8_بير_بلوك_ه_96_فوروارد": "sageattention.attn_qk_int8_per_block_h96.forward",
    "ساجيتينتيون_اتن_قك_صحيح_8_بير_بلوك_ه_96_كاوسال_فوروارد": "sageattention.attn_qk_int8_per_block_h96_causal.forward",
    "ساجيتينتيون_كوانت_بير_بلوك_بير_بلوك_صحيح_8": "sageattention.quant_per_block.per_block_int8",
    "ساجيتينتيون_كوانت_بير_بلوك_فارلين_بير_بلوك_صحيح_8": "sageattention.quant_per_block_varlen.per_block_int8",
    "ساجيتينتيون_كوانت_بير_بلوك_هد_96_بير_بلوك_صحيح_8_هد_96": "sageattention.quant_per_block_hd96.per_block_int8_hd96",
    "ساجيتينتيون_كور_ساجيتن": "sageattention.core.sageattn",
    "ساجيتينتيون_كور_ساجيتن_فارلين": "sageattention.core.sageattn_varlen",
}

SAGEATTENTION_CONSTS = {
}

IMPORT_MODULES = ['sageattention', 'sageattention.attn_qk_int8_block_varlen', 'sageattention.attn_qk_int8_per_block', 'sageattention.attn_qk_int8_per_block_causal', 'sageattention.attn_qk_int8_per_block_causal_varlen', 'sageattention.attn_qk_int8_per_block_h96', 'sageattention.attn_qk_int8_per_block_h96_causal', 'sageattention.core', 'sageattention.quant_per_block', 'sageattention.quant_per_block_hd96', 'sageattention.quant_per_block_varlen']
IMPORT_CHECK = r"(?<![\w.])(?:sageattention)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SAGEATTENTION_HELP = [
    "# sageattention - مكتبة sageattention للغة APL",
]

_SAGEATTENTION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sageattention_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SAGEATTENTION_CONSTS:
        return SAGEATTENTION_CONSTS[word]
    if word in SAGEATTENTION_FUNCS:
        return SAGEATTENTION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SAGEATTENTION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SAGEATTENTION_TOKEN.sub(_sageattention_replace, text)
