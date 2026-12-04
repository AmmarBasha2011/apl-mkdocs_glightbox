"""مولّد تلقائياً — مكتبة mkdocs_glightbox لـ APL.

مكتبة mkdocs_glightbox للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_glightbox، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_GLIGHTBOX_FUNCS = {
    "مكدوكس_جليغتبوكس_بلوجين_ليغتبوكس_بلوجين": "mkdocs_glightbox.plugin.LightboxPlugin",
    "مكدوكس_جليغتبوكس_بلوجين_ليغتبوكس_بلوجين_عند_إعداد": "mkdocs_glightbox.plugin.LightboxPlugin.on_config",
    "مكدوكس_جليغتبوكس_بلوجين_ليغتبوكس_بلوجين_عند_باج_كونتينت": "mkdocs_glightbox.plugin.LightboxPlugin.on_page_content",
    "مكدوكس_جليغتبوكس_بلوجين_ليغتبوكس_بلوجين_عند_بوست_باج": "mkdocs_glightbox.plugin.LightboxPlugin.on_post_page",
    "مكدوكس_جليغتبوكس_بلوجين_ليغتبوكس_بلوجين_عند_بوست_بويلد": "mkdocs_glightbox.plugin.LightboxPlugin.on_post_build",
    "مكدوكس_جليغتبوكس_بلوجين_ليغتبوكس_بلوجين_وراب_يمج_ويث_انتشور_سيليكتولاكس": "mkdocs_glightbox.plugin.LightboxPlugin.wrap_img_with_anchor_selectolax",
}

MKDOCS_GLIGHTBOX_CONSTS = {
}

IMPORT_MODULES = ['mkdocs_glightbox', 'mkdocs_glightbox.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_glightbox)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_GLIGHTBOX_HELP = [
    "# mkdocs_glightbox - مكتبة mkdocs_glightbox للغة APL",
]

_MKDOCS_GLIGHTBOX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_glightbox_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_GLIGHTBOX_CONSTS:
        return MKDOCS_GLIGHTBOX_CONSTS[word]
    if word in MKDOCS_GLIGHTBOX_FUNCS:
        return MKDOCS_GLIGHTBOX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_GLIGHTBOX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_GLIGHTBOX_TOKEN.sub(_mkdocs_glightbox_replace, text)
