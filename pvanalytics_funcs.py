"""مولّد تلقائياً — مكتبة pvanalytics لـ APL.

مكتبة pvanalytics للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pvanalytics، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PVANALYTICS_FUNCS = {
    "بفاناليتيكس_سيستيم_تراكير": "pvanalytics.system.Tracker",
    "بفاناليتيكس_سيستيم_هل_تراكينج_ينفيلوب": "pvanalytics.system.is_tracking_envelope",
    "بفاناليتيكس_سيستيم_ينفير_ورينتاتيون_ديلي_بيك": "pvanalytics.system.infer_orientation_daily_peak",
    "بفاناليتيكس_سيستيم_ينفير_ورينتاتيون_فيت_بفواتس": "pvanalytics.system.infer_orientation_fit_pvwatts",
    "بفاناليتيكس_فيتوريس_ديتيم_بوير_ور_يراديانك": "pvanalytics.features.daytime.power_or_irradiance",
    "بفاناليتيكس_فيتوريس_ديتيم_جلب_سونريس": "pvanalytics.features.daytime.get_sunrise",
    "بفاناليتيكس_فيتوريس_ديتيم_جلب_سونسيت": "pvanalytics.features.daytime.get_sunset",
    "بفاناليتيكس_فيتوريس_سنو_جلب_ترانسميسيون": "pvanalytics.features.snow.get_transmission",
    "بفاناليتيكس_فيتوريس_سنو_جلب_يراديانك_سابم": "pvanalytics.features.snow.get_irradiance_sapm",
    "بفاناليتيكس_فيتوريس_سنو_جلب_يراديانك_يمب": "pvanalytics.features.snow.get_irradiance_imp",
    "بفاناليتيكس_فيتوريس_سنو_كاتيجوريز": "pvanalytics.features.snow.categorize",
    "بفاناليتيكس_فيتوريس_شادينج_ثابت": "pvanalytics.features.shading.fixed",
    "بفاناليتيكس_فيتوريس_كليبينج_ثريشولد": "pvanalytics.features.clipping.threshold",
    "بفاناليتيكس_فيتوريس_كليبينج_جيوميتريك": "pvanalytics.features.clipping.geometric",
    "بفاناليتيكس_فيتوريس_كليبينج_ليفيلس": "pvanalytics.features.clipping.levels",
    "بفاناليتيكس_فيتوريس_كليرسكي_رينو": "pvanalytics.features.clearsky.reno",
    "بفاناليتيكس_فيتوريس_ورينتاتيون_تراكينج_نريل": "pvanalytics.features.orientation.tracking_nrel",
    "بفاناليتيكس_فيتوريس_ورينتاتيون_ثابت_نريل": "pvanalytics.features.orientation.fixed_nrel",
    "بفاناليتيكس_كواليتي_اوتليرس_توكي": "pvanalytics.quality.outliers.tukey",
    "بفاناليتيكس_كواليتي_اوتليرس_زسكور": "pvanalytics.quality.outliers.zscore",
    "بفاناليتيكس_كواليتي_اوتليرس_هامبيل": "pvanalytics.quality.outliers.hampel",
    "بفاناليتيكس_كواليتي_بيانات_شيفتس_جلب_الأطول_شيفت_سيجمينت_داتيس": "pvanalytics.quality.data_shifts.get_longest_shift_segment_dates",
    "بفاناليتيكس_كواليتي_بيانات_شيفتس_ديتيكت_بيانات_شيفتس": "pvanalytics.quality.data_shifts.detect_data_shifts",
    "بفاناليتيكس_كواليتي_جابس_بدء_إيقاف_داتيس": "pvanalytics.quality.gaps.start_stop_dates",
    "بفاناليتيكس_كواليتي_جابس_تريم": "pvanalytics.quality.gaps.trim",
    "بفاناليتيكس_كواليتي_جابس_تريم_ينكومبليت": "pvanalytics.quality.gaps.trim_incomplete",
    "بفاناليتيكس_كواليتي_جابس_ستال_قيم_ديف": "pvanalytics.quality.gaps.stale_values_diff",
    "بفاناليتيكس_كواليتي_جابس_ستال_قيم_راوند": "pvanalytics.quality.gaps.stale_values_round",
    "بفاناليتيكس_كواليتي_جابس_كومبليت": "pvanalytics.quality.gaps.complete",
    "بفاناليتيكس_كواليتي_جابس_كومبليتينيس_سكور": "pvanalytics.quality.gaps.completeness_score",
    "بفاناليتيكس_كواليتي_جابس_ينتيربولاتيون_ديف": "pvanalytics.quality.gaps.interpolation_diff",
    "بفاناليتيكس_كواليتي_وتيل_تشيك_ليميتس": "pvanalytics.quality.util.check_limits",
    "بفاناليتيكس_كواليتي_وتيل_ديلي_أدنى": "pvanalytics.quality.util.daily_min",
    "بفاناليتيكس_كواليتي_وقت_دست_داتيس": "pvanalytics.quality.time.dst_dates",
    "بفاناليتيكس_كواليتي_وقت_سباسينج": "pvanalytics.quality.time.spacing",
    "بفاناليتيكس_كواليتي_وقت_شيفتس_روبتوريس": "pvanalytics.quality.time.shifts_ruptures",
    "بفاناليتيكس_كواليتي_وقت_يملك_دست": "pvanalytics.quality.time.has_dst",
    "بفاناليتيكس_كواليتي_ويثير_تيمبيراتور_ليميتس": "pvanalytics.quality.weather.temperature_limits",
    "بفاناليتيكس_كواليتي_ويثير_ريلاتيف_هوميديتي_ليميتس": "pvanalytics.quality.weather.relative_humidity_limits",
    "بفاناليتيكس_كواليتي_ويثير_مودول_تيمبيراتور_تشيك": "pvanalytics.quality.weather.module_temperature_check",
    "بفاناليتيكس_كواليتي_ويثير_ويند_ليميتس": "pvanalytics.quality.weather.wind_limits",
    "بفاناليتيكس_كواليتي_يراديانك_تشيك_دني_ليميتس_قكراد": "pvanalytics.quality.irradiance.check_dni_limits_qcrad",
    "بفاناليتيكس_كواليتي_يراديانك_تشيك_دهي_ليميتس_قكراد": "pvanalytics.quality.irradiance.check_dhi_limits_qcrad",
    "بفاناليتيكس_كواليتي_يراديانك_تشيك_غي_ليميتس_قكراد": "pvanalytics.quality.irradiance.check_ghi_limits_qcrad",
    "بفاناليتيكس_كواليتي_يراديانك_تشيك_يراديانك_كونسيستينسي_قكراد": "pvanalytics.quality.irradiance.check_irradiance_consistency_qcrad",
    "بفاناليتيكس_كواليتي_يراديانك_تشيك_يراديانك_ليميتس_قكراد": "pvanalytics.quality.irradiance.check_irradiance_limits_qcrad",
    "بفاناليتيكس_كواليتي_يراديانك_ديلي_ينسولاتيون_ليميتس": "pvanalytics.quality.irradiance.daily_insolation_limits",
    "بفاناليتيكس_كواليتي_يراديانك_كالكولات_كومبونينت_مجموع_سيريس": "pvanalytics.quality.irradiance.calculate_component_sum_series",
    "بفاناليتيكس_كواليتي_يراديانك_كليرسكي_ليميتس": "pvanalytics.quality.irradiance.clearsky_limits",
    "بفاناليتيكس_ميتريكس_بيرفورمانك_راتيو_نريل": "pvanalytics.metrics.performance_ratio_nrel",
    "بفاناليتيكس_ميتريكس_فاريابيليتي_فهرس": "pvanalytics.metrics.variability_index",
}

PVANALYTICS_CONSTS = {
}

IMPORT_MODULES = ['pvanalytics', 'pvanalytics.features.clearsky', 'pvanalytics.features.clipping', 'pvanalytics.features.daytime', 'pvanalytics.features.orientation', 'pvanalytics.features.shading', 'pvanalytics.features.snow', 'pvanalytics.metrics', 'pvanalytics.quality.data_shifts', 'pvanalytics.quality.gaps', 'pvanalytics.quality.irradiance', 'pvanalytics.quality.outliers', 'pvanalytics.quality.time', 'pvanalytics.quality.util', 'pvanalytics.quality.weather', 'pvanalytics.system']
IMPORT_CHECK = r"(?<![\w.])(?:pvanalytics)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PVANALYTICS_HELP = [
    "# pvanalytics - مكتبة pvanalytics للغة APL",
]

_PVANALYTICS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pvanalytics_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PVANALYTICS_CONSTS:
        return PVANALYTICS_CONSTS[word]
    if word in PVANALYTICS_FUNCS:
        return PVANALYTICS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PVANALYTICS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PVANALYTICS_TOKEN.sub(_pvanalytics_replace, text)
