Last updated: 2026-12-07

# مكتبة pvanalytics للغة APL

مكتبة pvanalytics للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pvanalytics`.

## التثبيت

```
عمار مكتبة تحميل pvanalytics
```

أو من داخل مشروعك:

```apl
استورد pvanalytics
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pvanalytics`، فلازم تكون متسطبة:

```
pip install pvanalytics
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 51، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بفاناليتيكس_سيستيم_تراكير` | `pvanalytics.system.Tracker` | دالة |
| `بفاناليتيكس_سيستيم_هل_تراكينج_ينفيلوب` | `pvanalytics.system.is_tracking_envelope` | دالة |
| `بفاناليتيكس_سيستيم_ينفير_ورينتاتيون_ديلي_بيك` | `pvanalytics.system.infer_orientation_daily_peak` | دالة |
| `بفاناليتيكس_سيستيم_ينفير_ورينتاتيون_فيت_بفواتس` | `pvanalytics.system.infer_orientation_fit_pvwatts` | دالة |
| `بفاناليتيكس_فيتوريس_ديتيم_بوير_ور_يراديانك` | `pvanalytics.features.daytime.power_or_irradiance` | دالة |
| `بفاناليتيكس_فيتوريس_ديتيم_جلب_سونريس` | `pvanalytics.features.daytime.get_sunrise` | دالة |
| `بفاناليتيكس_فيتوريس_ديتيم_جلب_سونسيت` | `pvanalytics.features.daytime.get_sunset` | دالة |
| `بفاناليتيكس_فيتوريس_سنو_جلب_ترانسميسيون` | `pvanalytics.features.snow.get_transmission` | دالة |
| `بفاناليتيكس_فيتوريس_سنو_جلب_يراديانك_سابم` | `pvanalytics.features.snow.get_irradiance_sapm` | دالة |
| `بفاناليتيكس_فيتوريس_سنو_جلب_يراديانك_يمب` | `pvanalytics.features.snow.get_irradiance_imp` | دالة |
| `بفاناليتيكس_فيتوريس_سنو_كاتيجوريز` | `pvanalytics.features.snow.categorize` | دالة |
| `بفاناليتيكس_فيتوريس_شادينج_ثابت` | `pvanalytics.features.shading.fixed` | دالة |
| `بفاناليتيكس_فيتوريس_كليبينج_ثريشولد` | `pvanalytics.features.clipping.threshold` | دالة |
| `بفاناليتيكس_فيتوريس_كليبينج_جيوميتريك` | `pvanalytics.features.clipping.geometric` | دالة |
| `بفاناليتيكس_فيتوريس_كليبينج_ليفيلس` | `pvanalytics.features.clipping.levels` | دالة |
| `بفاناليتيكس_فيتوريس_كليرسكي_رينو` | `pvanalytics.features.clearsky.reno` | دالة |
| `بفاناليتيكس_فيتوريس_ورينتاتيون_تراكينج_نريل` | `pvanalytics.features.orientation.tracking_nrel` | دالة |
| `بفاناليتيكس_فيتوريس_ورينتاتيون_ثابت_نريل` | `pvanalytics.features.orientation.fixed_nrel` | دالة |
| `بفاناليتيكس_كواليتي_اوتليرس_توكي` | `pvanalytics.quality.outliers.tukey` | دالة |
| `بفاناليتيكس_كواليتي_اوتليرس_زسكور` | `pvanalytics.quality.outliers.zscore` | دالة |
| `بفاناليتيكس_كواليتي_اوتليرس_هامبيل` | `pvanalytics.quality.outliers.hampel` | دالة |
| `بفاناليتيكس_كواليتي_بيانات_شيفتس_جلب_الأطول_شيفت_سيجمينت_داتيس` | `pvanalytics.quality.data_shifts.get_longest_shift_segment_dates` | دالة |
| `بفاناليتيكس_كواليتي_بيانات_شيفتس_ديتيكت_بيانات_شيفتس` | `pvanalytics.quality.data_shifts.detect_data_shifts` | دالة |
| `بفاناليتيكس_كواليتي_جابس_بدء_إيقاف_داتيس` | `pvanalytics.quality.gaps.start_stop_dates` | دالة |
| `بفاناليتيكس_كواليتي_جابس_تريم` | `pvanalytics.quality.gaps.trim` | دالة |
| `بفاناليتيكس_كواليتي_جابس_تريم_ينكومبليت` | `pvanalytics.quality.gaps.trim_incomplete` | دالة |
| `بفاناليتيكس_كواليتي_جابس_ستال_قيم_ديف` | `pvanalytics.quality.gaps.stale_values_diff` | دالة |
| `بفاناليتيكس_كواليتي_جابس_ستال_قيم_راوند` | `pvanalytics.quality.gaps.stale_values_round` | دالة |
| `بفاناليتيكس_كواليتي_جابس_كومبليت` | `pvanalytics.quality.gaps.complete` | دالة |
| `بفاناليتيكس_كواليتي_جابس_كومبليتينيس_سكور` | `pvanalytics.quality.gaps.completeness_score` | دالة |
| `بفاناليتيكس_كواليتي_جابس_ينتيربولاتيون_ديف` | `pvanalytics.quality.gaps.interpolation_diff` | دالة |
| `بفاناليتيكس_كواليتي_وتيل_تشيك_ليميتس` | `pvanalytics.quality.util.check_limits` | دالة |
| `بفاناليتيكس_كواليتي_وتيل_ديلي_أدنى` | `pvanalytics.quality.util.daily_min` | دالة |
| `بفاناليتيكس_كواليتي_وقت_دست_داتيس` | `pvanalytics.quality.time.dst_dates` | دالة |
| `بفاناليتيكس_كواليتي_وقت_سباسينج` | `pvanalytics.quality.time.spacing` | دالة |
| `بفاناليتيكس_كواليتي_وقت_شيفتس_روبتوريس` | `pvanalytics.quality.time.shifts_ruptures` | دالة |
| `بفاناليتيكس_كواليتي_وقت_يملك_دست` | `pvanalytics.quality.time.has_dst` | دالة |
| `بفاناليتيكس_كواليتي_ويثير_تيمبيراتور_ليميتس` | `pvanalytics.quality.weather.temperature_limits` | دالة |
| `بفاناليتيكس_كواليتي_ويثير_ريلاتيف_هوميديتي_ليميتس` | `pvanalytics.quality.weather.relative_humidity_limits` | دالة |
| `بفاناليتيكس_كواليتي_ويثير_مودول_تيمبيراتور_تشيك` | `pvanalytics.quality.weather.module_temperature_check` | دالة |
| `بفاناليتيكس_كواليتي_ويثير_ويند_ليميتس` | `pvanalytics.quality.weather.wind_limits` | دالة |
| `بفاناليتيكس_كواليتي_يراديانك_تشيك_دني_ليميتس_قكراد` | `pvanalytics.quality.irradiance.check_dni_limits_qcrad` | دالة |
| `بفاناليتيكس_كواليتي_يراديانك_تشيك_دهي_ليميتس_قكراد` | `pvanalytics.quality.irradiance.check_dhi_limits_qcrad` | دالة |
| `بفاناليتيكس_كواليتي_يراديانك_تشيك_غي_ليميتس_قكراد` | `pvanalytics.quality.irradiance.check_ghi_limits_qcrad` | دالة |
| `بفاناليتيكس_كواليتي_يراديانك_تشيك_يراديانك_كونسيستينسي_قكراد` | `pvanalytics.quality.irradiance.check_irradiance_consistency_qcrad` | دالة |
| `بفاناليتيكس_كواليتي_يراديانك_تشيك_يراديانك_ليميتس_قكراد` | `pvanalytics.quality.irradiance.check_irradiance_limits_qcrad` | دالة |
| `بفاناليتيكس_كواليتي_يراديانك_ديلي_ينسولاتيون_ليميتس` | `pvanalytics.quality.irradiance.daily_insolation_limits` | دالة |
| `بفاناليتيكس_كواليتي_يراديانك_كالكولات_كومبونينت_مجموع_سيريس` | `pvanalytics.quality.irradiance.calculate_component_sum_series` | دالة |
| `بفاناليتيكس_كواليتي_يراديانك_كليرسكي_ليميتس` | `pvanalytics.quality.irradiance.clearsky_limits` | دالة |
| `بفاناليتيكس_ميتريكس_بيرفورمانك_راتيو_نريل` | `pvanalytics.metrics.performance_ratio_nrel` | دالة |
| `بفاناليتيكس_ميتريكس_فاريابيليتي_فهرس` | `pvanalytics.metrics.variability_index` | دالة |
