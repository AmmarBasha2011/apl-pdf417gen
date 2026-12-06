"""مولّد تلقائياً — مكتبة pdf417gen لـ APL.

مكتبة pdf417gen للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pdf417gen، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PDF417GEN_FUNCS = {
    "بدف_417_جين_بيانات_سوبمود": "pdf417gen.data.Submode",
    "بدف_417_جين_خطأ_كوريكتيون_كومبوت_خطأ_كوريكتيون_كود_كلمات": "pdf417gen.error_correction.compute_error_correction_code_words",
    "بدف_417_جين_رينديرينج_بارس_كولور": "pdf417gen.rendering.parse_color",
    "بدف_417_جين_رينديرينج_باركود_حجم": "pdf417gen.rendering.barcode_size",
    "بدف_417_جين_رينديرينج_رجب_إلى_هيكس": "pdf417gen.rendering.rgb_to_hex",
    "بدف_417_جين_رينديرينج_ريندير_سفج": "pdf417gen.rendering.render_svg",
    "بدف_417_جين_رينديرينج_ريندير_يماج": "pdf417gen.rendering.render_image",
    "بدف_417_جين_رينديرينج_مودوليس": "pdf417gen.rendering.modules",
    "بدف_417_جين_كوديس_طبّق_كود_كلمة": "pdf417gen.codes.map_code_word",
    "بدف_417_جين_كومباكتيون_بيت_كومباكت_بايتات": "pdf417gen.compaction.byte.compact_bytes",
    "بدف_417_جين_كومباكتيون_جلب_سويتش_كود": "pdf417gen.compaction.get_switch_code",
    "بدف_417_جين_كومباكتيون_جلب_وبتيمال_كومباكتور_فن": "pdf417gen.compaction.get_optimal_compactor_fn",
    "بدف_417_جين_كومباكتيون_كومباكت": "pdf417gen.compaction.compact",
    "بدف_417_جين_كومباكتيون_مقطع": "pdf417gen.compaction.Chunk",
    "بدف_417_جين_كومباكتيون_نص_كومباكت_نص": "pdf417gen.compaction.text.compact_text",
    "بدف_417_جين_كومباكتيون_نص_كومباكت_نص_ينتيريم": "pdf417gen.compaction.text.compact_text_interim",
    "بدف_417_جين_كومباكتيون_نوميريك_كومباكت_أرقام": "pdf417gen.compaction.numeric.compact_numbers",
    "بدف_417_جين_كومباكتيون_وبتيميزاتيونس_ريبلاك_شورت_نوميريك_تشونكس": "pdf417gen.compaction.optimizations.replace_short_numeric_chunks",
    "بدف_417_جين_كومباكتيون_وبتيميزاتيونس_ميرج_تشونكس_ويث_سام_كومباكت_فن": "pdf417gen.compaction.optimizations.merge_chunks_with_same_compact_fn",
    "بدف_417_جين_كونسول_برينت_وساج": "pdf417gen.console.print_usage",
    "بدف_417_جين_كونسول_برينت_ير": "pdf417gen.console.print_err",
    "بدف_417_جين_كونسول_جلب_بارسير": "pdf417gen.console.get_parser",
    "بدف_417_جين_كونسول_دو_ينكود": "pdf417gen.console.do_encode",
    "بدف_417_جين_كونسول_مين": "pdf417gen.console.main",
    "بدف_417_جين_وتيل_إلى_أساس": "pdf417gen.util.to_base",
    "بدف_417_جين_وتيل_إلى_بايتات": "pdf417gen.util.to_bytes",
    "بدف_417_جين_وتيل_تشونكس": "pdf417gen.util.chunks",
    "بدف_417_جين_وتيل_سويتش_أساس": "pdf417gen.util.switch_base",
    "بدف_417_جين_وتيل_فروم_أساس": "pdf417gen.util.from_base",
    "بدف_417_جين_وتيل_كرر_بريف_التالي": "pdf417gen.util.iterate_prev_next",
    "بدف_417_جين_ينكودينج_جلب_بادينج": "pdf417gen.encoding.get_padding",
    "بدف_417_جين_ينكودينج_جلب_يسار_كود_كلمة": "pdf417gen.encoding.get_left_code_word",
    "بدف_417_جين_ينكودينج_جلب_يمين_كود_كلمة": "pdf417gen.encoding.get_right_code_word",
    "بدف_417_جين_ينكودينج_فاليدات_باركود_حجم": "pdf417gen.encoding.validate_barcode_size",
    "بدف_417_جين_ينكودينج_ينكود": "pdf417gen.encoding.encode",
    "بدف_417_جين_ينكودينج_ينكود_رو": "pdf417gen.encoding.encode_row",
    "بدف_417_جين_ينكودينج_ينكود_روس": "pdf417gen.encoding.encode_rows",
    "بدف_417_جين_ينكودينج_ينكود_هيغ": "pdf417gen.encoding.encode_high",
}

PDF417GEN_CONSTS = {
    "بدف_417_جين_بيانات_LOWER": "pdf417gen.data.LOWER",
    "بدف_417_جين_بيانات_MIXED": "pdf417gen.data.MIXED",
    "بدف_417_جين_بيانات_PUNCT": "pdf417gen.data.PUNCT",
    "بدف_417_جين_بيانات_UPPER": "pdf417gen.data.UPPER",
    "بدف_417_جين_بيانات_سوبمود_LOWER": "pdf417gen.data.Submode.LOWER",
    "بدف_417_جين_بيانات_سوبمود_MIXED": "pdf417gen.data.Submode.MIXED",
    "بدف_417_جين_بيانات_سوبمود_PUNCT": "pdf417gen.data.Submode.PUNCT",
    "بدف_417_جين_بيانات_سوبمود_UPPER": "pdf417gen.data.Submode.UPPER",
    "بدف_417_جين_كومباكتيون_BYTE_LATCH": "pdf417gen.compaction.BYTE_LATCH",
    "بدف_417_جين_كومباكتيون_BYTE_LATCH_ALT": "pdf417gen.compaction.BYTE_LATCH_ALT",
    "بدف_417_جين_كومباكتيون_BYTE_سويتش": "pdf417gen.compaction.BYTE_SWITCH",
    "بدف_417_جين_كومباكتيون_TEXT_LATCH": "pdf417gen.compaction.TEXT_LATCH",
    "بدف_417_جين_كومباكتيون_نص_بادينج_ينتيريم_CODE": "pdf417gen.compaction.text.PADDING_INTERIM_CODE",
    "بدف_417_جين_كومباكتيون_نوميريك_LATCH": "pdf417gen.compaction.NUMERIC_LATCH",
    "بدف_417_جين_ينكودينج_MAX_CODE_WORDS": "pdf417gen.encoding.MAX_CODE_WORDS",
    "بدف_417_جين_ينكودينج_MAX_ROWS": "pdf417gen.encoding.MAX_ROWS",
    "بدف_417_جين_ينكودينج_MIN_ROWS": "pdf417gen.encoding.MIN_ROWS",
    "بدف_417_جين_ينكودينج_START_تشاراكتير": "pdf417gen.encoding.START_CHARACTER",
    "بدف_417_جين_ينكودينج_STOP_تشاراكتير": "pdf417gen.encoding.STOP_CHARACTER",
    "بدف_417_جين_ينكودينج_بادينج_CODE_WORD": "pdf417gen.encoding.PADDING_CODE_WORD",
}

IMPORT_MODULES = ['pdf417gen', 'pdf417gen.codes', 'pdf417gen.compaction', 'pdf417gen.compaction.byte', 'pdf417gen.compaction.numeric', 'pdf417gen.compaction.optimizations', 'pdf417gen.compaction.text', 'pdf417gen.console', 'pdf417gen.data', 'pdf417gen.encoding', 'pdf417gen.error_correction', 'pdf417gen.rendering', 'pdf417gen.util']
IMPORT_CHECK = r"(?<![\w.])(?:pdf417gen)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PDF417GEN_HELP = [
    "# pdf417gen - مكتبة pdf417gen للغة APL",
]

_PDF417GEN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pdf417gen_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PDF417GEN_CONSTS:
        return PDF417GEN_CONSTS[word]
    if word in PDF417GEN_FUNCS:
        return PDF417GEN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PDF417GEN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PDF417GEN_TOKEN.sub(_pdf417gen_replace, text)
