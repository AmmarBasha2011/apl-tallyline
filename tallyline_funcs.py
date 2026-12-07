"""مولّد تلقائياً — مكتبة tallyline لـ APL.

مكتبة tallyline للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tallyline، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TALLYLINE_FUNCS = {
    "تاليلين_إعداد_حمّل": "tallyline.config.load",
    "تاليلين_إعداد_ساف": "tallyline.config.save",
    "تاليلين_باثس_إعداد_مسار": "tallyline.paths.config_path",
    "تاليلين_باثس_بروجيكتس_دير": "tallyline.paths.projects_dir",
    "تاليلين_باثس_دب_مسار": "tallyline.paths.db_path",
    "تاليلين_باثس_سيتينجس_مسار": "tallyline.paths.settings_path",
    "تاليلين_باثس_كلاود_دير": "tallyline.paths.claude_dir",
    "تاليلين_بريسينج_بارس_بريسينج_باج": "tallyline.pricing.parse_pricing_page",
    "تاليلين_بريسينج_حمّل": "tallyline.pricing.load",
    "تاليلين_بريسينج_حمّل_بوندليد": "tallyline.pricing.load_bundled",
    "تاليلين_بريسينج_راتيس": "tallyline.pricing.rates",
    "تاليلين_بريسينج_كوست": "tallyline.pricing.cost",
    "تاليلين_بريسينج_نورماليز_موديل": "tallyline.pricing.normalize_model",
    "تاليلين_ترانسكريبت_بارس_تيميستامب": "tallyline.transcript.parse_timestamp",
    "تاليلين_ترانسكريبت_بارس_وساج": "tallyline.transcript.parse_usage",
    "تاليلين_ترانسكريبت_حمّل_سطر": "tallyline.transcript.load_line",
    "تاليلين_ترانسكريبت_رقم": "tallyline.transcript.number",
    "تاليلين_ترانسكريبت_نص": "tallyline.transcript.text",
    "تاليلين_ترانسكريبت_وساج": "tallyline.transcript.Usage",
    "تاليلين_حدّث_حالة_مسار": "tallyline.update.state_path",
    "تاليلين_حدّث_شغّل_تشيك": "tallyline.update.run_check",
    "تاليلين_حدّث_نوتيك": "tallyline.update.notice",
    "تاليلين_حدّث_ينابليد": "tallyline.update.enabled",
    "تاليلين_دياجنوس_استدعاء": "tallyline.diagnose.Call",
    "تاليلين_دياجنوس_اناليز": "tallyline.diagnose.analyze",
    "تاليلين_دياجنوس_بارس_ملف": "tallyline.diagnose.parse_file",
    "تاليلين_دياجنوس_تول_لابيل": "tallyline.diagnose.tool_label",
    "تاليلين_دياجنوس_ثريد": "tallyline.diagnose.Thread",
    "تاليلين_دياجنوس_جد_سيسيون": "tallyline.diagnose.find_session",
    "تاليلين_دياجنوس_جسون_ريبورت": "tallyline.diagnose.json_report",
    "تاليلين_دياجنوس_حمّل_ثريدس": "tallyline.diagnose.load_threads",
    "تاليلين_دياجنوس_سيسيون_ريبورت": "tallyline.diagnose.session_report",
    "تاليلين_دياجنوس_شغّل": "tallyline.diagnose.run",
    "تاليلين_دياجنوس_نص_ريبورت": "tallyline.diagnose.text_report",
    "تاليلين_ريندير_بيريود_لابيل": "tallyline.render.period_label",
    "تاليلين_ريندير_ريندير": "tallyline.render.render",
    "تاليلين_ريندير_ستيل": "tallyline.render.Style",
    "تاليلين_ريندير_ستيل_ديم": "tallyline.render.Style.dim",
    "تاليلين_ريندير_سوماريز": "tallyline.render.summarize",
    "تاليلين_ريندير_فمت_توكينس": "tallyline.render.fmt_tokens",
    "تاليلين_ريندير_فمت_كونتيكست": "tallyline.render.fmt_context",
    "تاليلين_ريندير_فمت_وسد": "tallyline.render.fmt_usd",
    "تاليلين_ريندير_كونتيكست_نص": "tallyline.render.context_text",
    "تاليلين_ريندير_مدى_بدء": "tallyline.render.range_start",
    "تاليلين_ريندير_معدل_ليميتس": "tallyline.render.rate_limits",
    "تاليلين_ريندير_وساج_نص": "tallyline.render.usage_text",
    "تاليلين_ستور_آخر_ريسبونس": "tallyline.store.last_response",
    "تاليلين_ستور_أول_يوم": "tallyline.store.first_day",
    "تاليلين_ستور_بارس_سطر": "tallyline.store.parse_line",
    "تاليلين_ستور_توتالس_سينك": "tallyline.store.totals_since",
    "تاليلين_ستور_توتالس_فور_سيسيون": "tallyline.store.totals_for_session",
    "تاليلين_ستور_حدّث_ليميتس": "tallyline.store.update_limits",
    "تاليلين_ستور_ريبويلد": "tallyline.store.rebuild",
    "تاليلين_ستور_ريفريش_ديلي": "tallyline.store.refresh_daily",
    "تاليلين_ستور_كونيكت": "tallyline.store.connect",
    "تاليلين_ستور_ليميتس": "tallyline.store.limits",
    "تاليلين_ستور_ليميتس_آخر_وبسيرفيد": "tallyline.store.limits_last_observed",
    "تاليلين_ستور_ينجيست": "tallyline.store.ingest",
    "تاليلين_سيسيونس_اقرأ_ترانسكريبت": "tallyline.sessions.read_transcript",
    "تاليلين_سيسيونس_جسون_ريبورت": "tallyline.sessions.json_report",
    "تاليلين_سيسيونس_شغّل": "tallyline.sessions.run",
    "تاليلين_سيسيونس_كوليكت": "tallyline.sessions.collect",
    "تاليلين_سيسيونس_نص_ريبورت": "tallyline.sessions.text_report",
    "تاليلين_كلي_ستاتوس_كوماند": "tallyline.cli.status_command",
    "تاليلين_كلي_كمد_إعداد": "tallyline.cli.cmd_config",
    "تاليلين_كلي_كمد_دياجنوس": "tallyline.cli.cmd_diagnose",
    "تاليلين_كلي_كمد_ريبويلد": "tallyline.cli.cmd_rebuild",
    "تاليلين_كلي_كمد_ريندير": "tallyline.cli.cmd_render",
    "تاليلين_كلي_كمد_سيسيونس": "tallyline.cli.cmd_sessions",
    "تاليلين_كلي_كمد_ونينستال": "tallyline.cli.cmd_uninstall",
    "تاليلين_كلي_كمد_ينيت": "tallyline.cli.cmd_init",
    "تاليلين_كلي_مين": "tallyline.cli.main",
    "تاليلين_كلي_هل_اورس": "tallyline.cli.is_ours",
}

TALLYLINE_CONSTS = {
    "تاليلين_بريسينج_MAX_PRICE": "tallyline.pricing.MAX_PRICE",
    "تاليلين_بريسينج_MAX_مولتيبلير": "tallyline.pricing.MAX_MULTIPLIER",
    "تاليلين_ترانسكريبت_MAX_توكينس": "tallyline.transcript.MAX_TOKENS",
    "تاليلين_ترانسكريبت_MAX_تيميستامب": "tallyline.transcript.MAX_TIMESTAMP",
    "تاليلين_حدّث_URL": "tallyline.update.URL",
    "تاليلين_حدّث_ينتيرفال": "tallyline.update.INTERVAL",
    "تاليلين_دياجنوس_CHARS_PER_TOKEN": "tallyline.diagnose.CHARS_PER_TOKEN",
    "تاليلين_دياجنوس_IMAGE_CHARS": "tallyline.diagnose.IMAGE_CHARS",
    "تاليلين_دياجنوس_LONG_كونتيكست": "tallyline.diagnose.LONG_CONTEXT",
    "تاليلين_دياجنوس_MIN_CAUSE_SHARE": "tallyline.diagnose.MIN_CAUSE_SHARE",
    "تاليلين_دياجنوس_TOP": "tallyline.diagnose.TOP",
    "تاليلين_دياجنوس_ريسوميد_MIN_توكينس": "tallyline.diagnose.RESUMED_MIN_TOKENS",
    "تاليلين_دياجنوس_كرر_MIN": "tallyline.diagnose.REPEAT_MIN",
    "تاليلين_دياجنوس_منتهي_MIN_توكينس": "tallyline.diagnose.EXPIRED_MIN_TOKENS",
    "تاليلين_ريندير_CYAN": "tallyline.render.CYAN",
    "تاليلين_ريندير_DIM": "tallyline.render.DIM",
    "تاليلين_ريندير_GAP": "tallyline.render.GAP",
    "تاليلين_ريندير_RESET": "tallyline.render.RESET",
    "تاليلين_ريندير_STALE_AFTER": "tallyline.render.STALE_AFTER",
    "تاليلين_ريندير_ماجينتا": "tallyline.render.MAGENTA",
    "تاليلين_ريندير_يلو": "tallyline.render.YELLOW",
    "تاليلين_ستور_LOCAL_DAY": "tallyline.store.LOCAL_DAY",
    "تاليلين_ستور_RESET_SLACK": "tallyline.store.RESET_SLACK",
    "تاليلين_ستور_SUMS": "tallyline.store.SUMS",
    "تاليلين_ستور_ريبويلد_WAIT_MS": "tallyline.store.REBUILD_WAIT_MS",
    "تاليلين_ستور_ستشيما_فيرسيون": "tallyline.store.SCHEMA_VERSION",
    "تاليلين_ستور_وبسيرت": "tallyline.store.UPSERT",
    "تاليلين_ستور_ينجيست_WAIT_MS": "tallyline.store.INGEST_WAIT_MS",
    "تاليلين_سيسيونس_MAX_PID": "tallyline.sessions.MAX_PID",
    "تاليلين_سيسيونس_TAIL_BYTES": "tallyline.sessions.TAIL_BYTES",
    "تاليلين_سيسيونس_نوافذ": "tallyline.sessions.WINDOWS",
}

IMPORT_MODULES = ['tallyline', 'tallyline.cli', 'tallyline.config', 'tallyline.diagnose', 'tallyline.paths', 'tallyline.pricing', 'tallyline.render', 'tallyline.sessions', 'tallyline.store', 'tallyline.transcript', 'tallyline.update']
IMPORT_CHECK = r"(?<![\w.])(?:tallyline)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TALLYLINE_HELP = [
    "# tallyline - مكتبة tallyline للغة APL",
]

_TALLYLINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tallyline_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TALLYLINE_CONSTS:
        return TALLYLINE_CONSTS[word]
    if word in TALLYLINE_FUNCS:
        return TALLYLINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TALLYLINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TALLYLINE_TOKEN.sub(_tallyline_replace, text)
