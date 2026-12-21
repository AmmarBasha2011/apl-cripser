"""مولّد تلقائياً — مكتبة cripser لـ APL.

مكتبة cripser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cripser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRIPSER_FUNCS = {
    "كريبسر_بلوتس_بلوت_دورة": "cripser.plots.plot_cycle",
    "كريبسر_بلوتس_بلوت_دياجرامس": "cripser.plots.plot_diagrams",
    "كريبسر_بلوتس_بلوت_سيكليس": "cripser.plots.plot_cycles",
    "كريبسر_ترانسفورم_ابلي_ترانسفورم": "cripser.transform.apply_transform",
    "كريبسر_ترانسفورم_بريبروسيس_يماج": "cripser.transform.preprocess_image",
    "كريبسر_ترانسفورم_بيناريز": "cripser.transform.binarize",
    "كريبسر_داتاسيتس_توروس": "cripser.datasets.torus",
    "كريبسر_داتاسيتس_جاوسيان_عشوائي_فيلد": "cripser.datasets.gaussian_random_field",
    "كريبسر_داتاسيتس_ديستانك_إلى_بوينتس": "cripser.datasets.distance_to_points",
    "كريبسر_داتاسيتس_سفير": "cripser.datasets.sphere",
    "كريبسر_داتاسيتس_فولوم": "cripser.datasets.Volume",
    "كريبسر_داتاسيتس_فيتش": "cripser.datasets.fetch",
    "كريبسر_داتاسيتس_ونيفورم_نويس": "cripser.datasets.uniform_noise",
    "كريبسر_ريبس_وتيلس_فيتوريس_ريبس_كومبليكس": "cripser.rips_utils.VietorisRipsComplex",
    "كريبسر_ريبس_وتيلس_كومبوت_ف": "cripser.rips_utils.compute_ph",
    "كريبسر_زيجزاج_كومبوت_زيجزاج": "cripser.zigzag.compute_zigzag",
    "كريبسر_فيكتوريزاتيون_إنشاء_PH_هيستوجرام_فولوم": "cripser.vectorization.create_PH_histogram_volume",
    "كريبسر_فيكتوريزاتيون_بيرسيستينك_يماج": "cripser.vectorization.persistence_image",
    "كريبسر_وتيلس_إلى_جودهي_بيرسيستينك": "cripser.utils.to_gudhi_persistence",
    "كريبسر_وتيلس_إلى_جودهي_دياجرامس": "cripser.utils.to_gudhi_diagrams",
    "كريبسر_وتيلس_جمّع_حسب_ديم": "cripser.utils.group_by_dim",
    "كريبسر_وتيلس_دوال_يمبيدينج": "cripser.utils.dual_embedding",
    "كريبسر_وتيلس_كومبوت_ف": "cripser.utils.compute_ph",
    "كريبسر_يماج_لودير_حمّل_بيرسيوس": "cripser.image_loader.load_perseus",
    "كريبسر_يماج_لودير_حمّل_ديفا_كومبليكس": "cripser.image_loader.load_dipha_complex",
    "كريبسر_يماج_لودير_حمّل_سيريس": "cripser.image_loader.load_series",
    "كريبسر_يماج_لودير_حمّل_يماج": "cripser.image_loader.load_image",
    "كريبسر_يماج_لودير_ديتيكت_فورمات": "cripser.image_loader.detect_format",
    "كريبسر_يماج_لودير_ساف_بيرسيوس": "cripser.image_loader.save_perseus",
    "كريبسر_يماج_لودير_ساف_ديفا_كومبليكس": "cripser.image_loader.save_dipha_complex",
    "كريبسر_يماج_لودير_ساف_يماج": "cripser.image_loader.save_image",
}

CRIPSER_CONSTS = {
    "كريبسر_فيكتوريزاتيون_TYPE_تشيكينج": "cripser.vectorization.TYPE_CHECKING",
}

IMPORT_MODULES = ['cripser', 'cripser.datasets', 'cripser.image_loader', 'cripser.plots', 'cripser.rips_utils', 'cripser.transform', 'cripser.utils', 'cripser.vectorization', 'cripser.zigzag']
IMPORT_CHECK = r"(?<![\w.])(?:cripser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRIPSER_HELP = [
    "# cripser - مكتبة cripser للغة APL",
]

_CRIPSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cripser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRIPSER_CONSTS:
        return CRIPSER_CONSTS[word]
    if word in CRIPSER_FUNCS:
        return CRIPSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRIPSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRIPSER_TOKEN.sub(_cripser_replace, text)
