"""مولّد تلقائياً — مكتبة textual_image لـ APL.

مكتبة textual_image للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية textual_image، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEXTUAL_IMAGE_FUNCS = {
    "تيكستوال_يماج_ديمو_رينديرابل_شغّل": "textual_image.demo.renderable.run",
    "تيكستوال_يماج_ديمو_ويدجيت_حجم_جاليري": "textual_image.demo.widget.SizeGallery",
    "تيكستوال_يماج_ديمو_ويدجيت_حجم_جاليري_كومبوس": "textual_image.demo.widget.SizeGallery.compose",
    "تيكستوال_يماج_ديمو_ويدجيت_ديمو_اب": "textual_image.demo.widget.DemoApp",
    "تيكستوال_يماج_ديمو_ويدجيت_ديمو_اب_اكتيون_سيليكت_رينديرينج_ميثود": "textual_image.demo.widget.DemoApp.action_select_rendering_method",
    "تيكستوال_يماج_ديمو_ويدجيت_ديمو_اب_ضبط_رينديرينج_ميثود": "textual_image.demo.widget.DemoApp.set_rendering_method",
    "تيكستوال_يماج_ديمو_ويدجيت_ديمو_اب_كومبوس": "textual_image.demo.widget.DemoApp.compose",
    "تيكستوال_يماج_ديمو_ويدجيت_رينديرينج_ميثود_سيليكتيون_سكرين": "textual_image.demo.widget.RenderingMethodSelectionScreen",
    "تيكستوال_يماج_ديمو_ويدجيت_رينديرينج_ميثود_سيليكتيون_سكرين_ضبط_رينديرينج_ميثود": "textual_image.demo.widget.RenderingMethodSelectionScreen.set_rendering_method",
    "تيكستوال_يماج_ديمو_ويدجيت_رينديرينج_ميثود_سيليكتيون_سكرين_كومبوس": "textual_image.demo.widget.RenderingMethodSelectionScreen.compose",
    "تيكستوال_يماج_ديمو_ويدجيت_سيزينج_بليجراوند": "textual_image.demo.widget.SizingPlayground",
    "تيكستوال_يماج_ديمو_ويدجيت_سيزينج_بليجراوند_حجم_تشانجيد": "textual_image.demo.widget.SizingPlayground.size_changed",
    "تيكستوال_يماج_ديمو_ويدجيت_سيزينج_بليجراوند_كومبوس": "textual_image.demo.widget.SizingPlayground.compose",
    "تيكستوال_يماج_ديمو_ويدجيت_شغّل": "textual_image.demo.widget.run",
    "تيكستوال_يماج_ديمو_ويدجيت_كثير_جاليري": "textual_image.demo.widget.ManyGallery",
    "تيكستوال_يماج_ديمو_ويدجيت_كثير_جاليري_أضف_يماج": "textual_image.demo.widget.ManyGallery.add_image",
    "تيكستوال_يماج_ديمو_ويدجيت_كثير_جاليري_احذف_يماج": "textual_image.demo.widget.ManyGallery.remove_image",
    "تيكستوال_يماج_ديمو_ويدجيت_كثير_جاليري_كومبوس": "textual_image.demo.widget.ManyGallery.compose",
    "تيكستوال_يماج_رينديرابل_تجب_كويري_تيرمينال_سوبورت": "textual_image.renderable.tgp.query_terminal_support",
    "تيكستوال_يماج_رينديرابل_تجب_يماج": "textual_image.renderable.tgp.Image",
    "تيكستوال_يماج_رينديرابل_تجب_يماج_كلينوب": "textual_image.renderable.tgp.Image.cleanup",
    "تيكستوال_يماج_رينديرابل_سيكسيل_كويري_تيرمينال_سوبورت": "textual_image.renderable.sixel.query_terminal_support",
    "تيكستوال_يماج_رينديرابل_سيكسيل_يماج": "textual_image.renderable.sixel.Image",
    "تيكستوال_يماج_رينديرابل_سيكسيل_يماج_كلينوب": "textual_image.renderable.sixel.Image.cleanup",
    "تيكستوال_يماج_رينديرابل_هالفسيل_يماج": "textual_image.renderable.halfcell.Image",
    "تيكستوال_يماج_رينديرابل_هالفسيل_يماج_كلينوب": "textual_image.renderable.halfcell.Image.cleanup",
    "تيكستوال_يماج_رينديرابل_ونيكود_يماج": "textual_image.renderable.unicode.Image",
    "تيكستوال_يماج_رينديرابل_ونيكود_يماج_كلينوب": "textual_image.renderable.unicode.Image.cleanup",
    "تيكستوال_يماج_ويدجيت_TGP_يماج": "textual_image.widget.TGPImage",
    "تيكستوال_يماج_ويدجيت_اوتو_يماج": "textual_image.widget.AutoImage",
    "تيكستوال_يماج_ويدجيت_سيكسيل_يماج": "textual_image.widget.sixel.Image",
    "تيكستوال_يماج_ويدجيت_سيكسيل_يماج_كومبوس": "textual_image.widget.sixel.Image.compose",
    "تيكستوال_يماج_ويدجيت_هالفسيل_يماج": "textual_image.widget.HalfcellImage",
    "تيكستوال_يماج_ويدجيت_ونيكود_يماج": "textual_image.widget.UnicodeImage",
}

TEXTUAL_IMAGE_CONSTS = {
    "تيكستوال_يماج_ديمو_ويدجيت_حجم_جاليري_افتراضي_CSS": "textual_image.demo.widget.SizeGallery.DEFAULT_CSS",
    "تيكستوال_يماج_ديمو_ويدجيت_ديمو_اب_CSS": "textual_image.demo.widget.DemoApp.CSS",
    "تيكستوال_يماج_ديمو_ويدجيت_رينديرينج_ميثود_سيليكتيون_سكرين_افتراضي_CSS": "textual_image.demo.widget.RenderingMethodSelectionScreen.DEFAULT_CSS",
    "تيكستوال_يماج_ديمو_ويدجيت_سيزينج_بليجراوند_افتراضي_CSS": "textual_image.demo.widget.SizingPlayground.DEFAULT_CSS",
    "تيكستوال_يماج_ديمو_ويدجيت_كثير_جاليري_افتراضي_CSS": "textual_image.demo.widget.ManyGallery.DEFAULT_CSS",
}

IMPORT_MODULES = ['textual_image', 'textual_image.demo.renderable', 'textual_image.demo.widget', 'textual_image.renderable.halfcell', 'textual_image.renderable.sixel', 'textual_image.renderable.tgp', 'textual_image.renderable.unicode', 'textual_image.widget', 'textual_image.widget.sixel']
IMPORT_CHECK = r"(?<![\w.])(?:textual_image)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEXTUAL_IMAGE_HELP = [
    "# textual_image - مكتبة textual_image للغة APL",
]

_TEXTUAL_IMAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _textual_image_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEXTUAL_IMAGE_CONSTS:
        return TEXTUAL_IMAGE_CONSTS[word]
    if word in TEXTUAL_IMAGE_FUNCS:
        return TEXTUAL_IMAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEXTUAL_IMAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEXTUAL_IMAGE_TOKEN.sub(_textual_image_replace, text)
