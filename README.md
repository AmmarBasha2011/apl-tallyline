# مكتبة tallyline للغة APL

مكتبة tallyline للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tallyline`.

## التثبيت

```
عمار مكتبة تحميل tallyline
```

أو من داخل مشروعك:

```apl
استورد tallyline
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tallyline`، فلازم تكون متسطبة:

```
pip install tallyline
```

## الكلمات اللي بتضيفها

**104 عنصراً عربياً** (الدوال: 73، الثوابت: 31).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تاليلين_إعداد_حمّل` | `tallyline.config.load` | دالة |
| `تاليلين_إعداد_ساف` | `tallyline.config.save` | دالة |
| `تاليلين_باثس_إعداد_مسار` | `tallyline.paths.config_path` | دالة |
| `تاليلين_باثس_بروجيكتس_دير` | `tallyline.paths.projects_dir` | دالة |
| `تاليلين_باثس_دب_مسار` | `tallyline.paths.db_path` | دالة |
| `تاليلين_باثس_سيتينجس_مسار` | `tallyline.paths.settings_path` | دالة |
| `تاليلين_باثس_كلاود_دير` | `tallyline.paths.claude_dir` | دالة |
| `تاليلين_بريسينج_بارس_بريسينج_باج` | `tallyline.pricing.parse_pricing_page` | دالة |
| `تاليلين_بريسينج_حمّل` | `tallyline.pricing.load` | دالة |
| `تاليلين_بريسينج_حمّل_بوندليد` | `tallyline.pricing.load_bundled` | دالة |
| `تاليلين_بريسينج_راتيس` | `tallyline.pricing.rates` | دالة |
| `تاليلين_بريسينج_كوست` | `tallyline.pricing.cost` | دالة |
| `تاليلين_بريسينج_نورماليز_موديل` | `tallyline.pricing.normalize_model` | دالة |
| `تاليلين_ترانسكريبت_بارس_تيميستامب` | `tallyline.transcript.parse_timestamp` | دالة |
| `تاليلين_ترانسكريبت_بارس_وساج` | `tallyline.transcript.parse_usage` | دالة |
| `تاليلين_ترانسكريبت_حمّل_سطر` | `tallyline.transcript.load_line` | دالة |
| `تاليلين_ترانسكريبت_رقم` | `tallyline.transcript.number` | دالة |
| `تاليلين_ترانسكريبت_نص` | `tallyline.transcript.text` | دالة |
| `تاليلين_ترانسكريبت_وساج` | `tallyline.transcript.Usage` | دالة |
| `تاليلين_حدّث_حالة_مسار` | `tallyline.update.state_path` | دالة |
| `تاليلين_حدّث_شغّل_تشيك` | `tallyline.update.run_check` | دالة |
| `تاليلين_حدّث_نوتيك` | `tallyline.update.notice` | دالة |
| `تاليلين_حدّث_ينابليد` | `tallyline.update.enabled` | دالة |
| `تاليلين_دياجنوس_استدعاء` | `tallyline.diagnose.Call` | دالة |
| `تاليلين_دياجنوس_اناليز` | `tallyline.diagnose.analyze` | دالة |
| `تاليلين_دياجنوس_بارس_ملف` | `tallyline.diagnose.parse_file` | دالة |
| `تاليلين_دياجنوس_تول_لابيل` | `tallyline.diagnose.tool_label` | دالة |
| `تاليلين_دياجنوس_ثريد` | `tallyline.diagnose.Thread` | دالة |
| `تاليلين_دياجنوس_جد_سيسيون` | `tallyline.diagnose.find_session` | دالة |
| `تاليلين_دياجنوس_جسون_ريبورت` | `tallyline.diagnose.json_report` | دالة |
| `تاليلين_دياجنوس_حمّل_ثريدس` | `tallyline.diagnose.load_threads` | دالة |
| `تاليلين_دياجنوس_سيسيون_ريبورت` | `tallyline.diagnose.session_report` | دالة |
| `تاليلين_دياجنوس_شغّل` | `tallyline.diagnose.run` | دالة |
| `تاليلين_دياجنوس_نص_ريبورت` | `tallyline.diagnose.text_report` | دالة |
| `تاليلين_ريندير_بيريود_لابيل` | `tallyline.render.period_label` | دالة |
| `تاليلين_ريندير_ريندير` | `tallyline.render.render` | دالة |
| `تاليلين_ريندير_ستيل` | `tallyline.render.Style` | دالة |
| `تاليلين_ريندير_ستيل_ديم` | `tallyline.render.Style.dim` | دالة |
| `تاليلين_ريندير_سوماريز` | `tallyline.render.summarize` | دالة |
| `تاليلين_ريندير_فمت_توكينس` | `tallyline.render.fmt_tokens` | دالة |
| `تاليلين_ريندير_فمت_كونتيكست` | `tallyline.render.fmt_context` | دالة |
| `تاليلين_ريندير_فمت_وسد` | `tallyline.render.fmt_usd` | دالة |
| `تاليلين_ريندير_كونتيكست_نص` | `tallyline.render.context_text` | دالة |
| `تاليلين_ريندير_مدى_بدء` | `tallyline.render.range_start` | دالة |
| `تاليلين_ريندير_معدل_ليميتس` | `tallyline.render.rate_limits` | دالة |
| `تاليلين_ريندير_وساج_نص` | `tallyline.render.usage_text` | دالة |
| `تاليلين_ستور_آخر_ريسبونس` | `tallyline.store.last_response` | دالة |
| `تاليلين_ستور_أول_يوم` | `tallyline.store.first_day` | دالة |
| `تاليلين_ستور_بارس_سطر` | `tallyline.store.parse_line` | دالة |
| `تاليلين_ستور_توتالس_سينك` | `tallyline.store.totals_since` | دالة |
| `تاليلين_ستور_توتالس_فور_سيسيون` | `tallyline.store.totals_for_session` | دالة |
| `تاليلين_ستور_حدّث_ليميتس` | `tallyline.store.update_limits` | دالة |
| `تاليلين_ستور_ريبويلد` | `tallyline.store.rebuild` | دالة |
| `تاليلين_ستور_ريفريش_ديلي` | `tallyline.store.refresh_daily` | دالة |
| `تاليلين_ستور_كونيكت` | `tallyline.store.connect` | دالة |
| `تاليلين_ستور_ليميتس` | `tallyline.store.limits` | دالة |
| `تاليلين_ستور_ليميتس_آخر_وبسيرفيد` | `tallyline.store.limits_last_observed` | دالة |
| `تاليلين_ستور_ينجيست` | `tallyline.store.ingest` | دالة |
| `تاليلين_سيسيونس_اقرأ_ترانسكريبت` | `tallyline.sessions.read_transcript` | دالة |
| `تاليلين_سيسيونس_جسون_ريبورت` | `tallyline.sessions.json_report` | دالة |
| `تاليلين_سيسيونس_شغّل` | `tallyline.sessions.run` | دالة |
| `تاليلين_سيسيونس_كوليكت` | `tallyline.sessions.collect` | دالة |
| `تاليلين_سيسيونس_نص_ريبورت` | `tallyline.sessions.text_report` | دالة |
| `تاليلين_كلي_ستاتوس_كوماند` | `tallyline.cli.status_command` | دالة |
| `تاليلين_كلي_كمد_إعداد` | `tallyline.cli.cmd_config` | دالة |
| `تاليلين_كلي_كمد_دياجنوس` | `tallyline.cli.cmd_diagnose` | دالة |
| `تاليلين_كلي_كمد_ريبويلد` | `tallyline.cli.cmd_rebuild` | دالة |
| `تاليلين_كلي_كمد_ريندير` | `tallyline.cli.cmd_render` | دالة |
| `تاليلين_كلي_كمد_سيسيونس` | `tallyline.cli.cmd_sessions` | دالة |
| `تاليلين_كلي_كمد_ونينستال` | `tallyline.cli.cmd_uninstall` | دالة |
| `تاليلين_كلي_كمد_ينيت` | `tallyline.cli.cmd_init` | دالة |
| `تاليلين_كلي_مين` | `tallyline.cli.main` | دالة |
| `تاليلين_كلي_هل_اورس` | `tallyline.cli.is_ours` | دالة |
| `تاليلين_بريسينج_MAX_PRICE` | `tallyline.pricing.MAX_PRICE` | ثابت |
| `تاليلين_بريسينج_MAX_مولتيبلير` | `tallyline.pricing.MAX_MULTIPLIER` | ثابت |
| `تاليلين_ترانسكريبت_MAX_توكينس` | `tallyline.transcript.MAX_TOKENS` | ثابت |
| `تاليلين_ترانسكريبت_MAX_تيميستامب` | `tallyline.transcript.MAX_TIMESTAMP` | ثابت |
| `تاليلين_حدّث_URL` | `tallyline.update.URL` | ثابت |
| `تاليلين_حدّث_ينتيرفال` | `tallyline.update.INTERVAL` | ثابت |
| `تاليلين_دياجنوس_CHARS_PER_TOKEN` | `tallyline.diagnose.CHARS_PER_TOKEN` | ثابت |
| `تاليلين_دياجنوس_IMAGE_CHARS` | `tallyline.diagnose.IMAGE_CHARS` | ثابت |
| `تاليلين_دياجنوس_LONG_كونتيكست` | `tallyline.diagnose.LONG_CONTEXT` | ثابت |
| `تاليلين_دياجنوس_MIN_CAUSE_SHARE` | `tallyline.diagnose.MIN_CAUSE_SHARE` | ثابت |
| `تاليلين_دياجنوس_TOP` | `tallyline.diagnose.TOP` | ثابت |
| `تاليلين_دياجنوس_ريسوميد_MIN_توكينس` | `tallyline.diagnose.RESUMED_MIN_TOKENS` | ثابت |
| `تاليلين_دياجنوس_كرر_MIN` | `tallyline.diagnose.REPEAT_MIN` | ثابت |
| `تاليلين_دياجنوس_منتهي_MIN_توكينس` | `tallyline.diagnose.EXPIRED_MIN_TOKENS` | ثابت |
| `تاليلين_ريندير_CYAN` | `tallyline.render.CYAN` | ثابت |
| `تاليلين_ريندير_DIM` | `tallyline.render.DIM` | ثابت |
| `تاليلين_ريندير_GAP` | `tallyline.render.GAP` | ثابت |
| `تاليلين_ريندير_RESET` | `tallyline.render.RESET` | ثابت |
| `تاليلين_ريندير_STALE_AFTER` | `tallyline.render.STALE_AFTER` | ثابت |
| `تاليلين_ريندير_ماجينتا` | `tallyline.render.MAGENTA` | ثابت |
| `تاليلين_ريندير_يلو` | `tallyline.render.YELLOW` | ثابت |
| `تاليلين_ستور_LOCAL_DAY` | `tallyline.store.LOCAL_DAY` | ثابت |
| `تاليلين_ستور_RESET_SLACK` | `tallyline.store.RESET_SLACK` | ثابت |
| `تاليلين_ستور_SUMS` | `tallyline.store.SUMS` | ثابت |
| `تاليلين_ستور_ريبويلد_WAIT_MS` | `tallyline.store.REBUILD_WAIT_MS` | ثابت |
| `تاليلين_ستور_ستشيما_فيرسيون` | `tallyline.store.SCHEMA_VERSION` | ثابت |
| `تاليلين_ستور_وبسيرت` | `tallyline.store.UPSERT` | ثابت |
| `تاليلين_ستور_ينجيست_WAIT_MS` | `tallyline.store.INGEST_WAIT_MS` | ثابت |
| `تاليلين_سيسيونس_MAX_PID` | `tallyline.sessions.MAX_PID` | ثابت |
| `تاليلين_سيسيونس_TAIL_BYTES` | `tallyline.sessions.TAIL_BYTES` | ثابت |
| `تاليلين_سيسيونس_نوافذ` | `tallyline.sessions.WINDOWS` | ثابت |
