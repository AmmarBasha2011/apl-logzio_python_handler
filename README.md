Last updated: 2026-12-04

# مكتبة logzio_python_handler للغة APL

مكتبة logzio للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `logzio`.

## التثبيت

```
عمار مكتبة تحميل logzio_python_handler
```

أو من داخل مشروعك:

```apl
استورد logzio
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `logzio`، فلازم تكون متسطبة:

```
pip install logzio-python-handler
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 17، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لوجزيو_سيندير_باكوب_لوجس` | `logzio.sender.backup_logs` | دالة |
| `لوجزيو_سيندير_لوجزيو_سيندير` | `logzio.sender.LogzioSender` | دالة |
| `لوجزيو_سيندير_لوجزيو_سيندير_ألحق` | `logzio.sender.LogzioSender.append` | دالة |
| `لوجزيو_سيندير_لوجزيو_سيندير_فلوش` | `logzio.sender.LogzioSender.flush` | دالة |
| `لوجزيو_فلوشير_لوجزيو_فلوشير` | `logzio.flusher.LogzioFlusher` | دالة |
| `لوجزيو_لوجير_جلب_ستداوت_لوجير` | `logzio.logger.get_stdout_logger` | دالة |
| `لوجزيو_لوجير_جلب_لوجير` | `logzio.logger.get_logger` | دالة |
| `لوجزيو_هاندلير_لوجزيو_هاندلير` | `logzio.handler.LogzioHandler` | دالة |
| `لوجزيو_هاندلير_لوجزيو_هاندلير_فلوش` | `logzio.handler.LogzioHandler.flush` | دالة |
| `لوجزيو_هاندلير_لوجزيو_هاندلير_فورمات` | `logzio.handler.LogzioHandler.format` | دالة |
| `لوجزيو_هاندلير_لوجزيو_هاندلير_فورمات_استثناء` | `logzio.handler.LogzioHandler.format_exception` | دالة |
| `لوجزيو_هاندلير_لوجزيو_هاندلير_فورمات_ميساج` | `logzio.handler.LogzioHandler.format_message` | دالة |
| `لوجزيو_هاندلير_لوجزيو_هاندلير_يكسترا_فيلدس` | `logzio.handler.LogzioHandler.extra_fields` | دالة |
| `لوجزيو_هاندلير_لوجزيو_هاندلير_يميت` | `logzio.handler.LogzioHandler.emit` | دالة |
| `لوجزيو_هاندلير_يكسترا_فيلدس_سجل_صفّي` | `logzio.handler.ExtraFieldsLogFilter` | دالة |
| `لوجزيو_هاندلير_يكسترا_فيلدس_سجل_صفّي_صفّي` | `logzio.handler.ExtraFieldsLogFilter.filter` | دالة |
| `لوجزيو_يكسيبتيونس_لوجزيو_استثناء` | `logzio.exceptions.LogzioException` | دالة |
| `لوجزيو_سيندير_MAX_BULK_SIZE_IN_BYTES` | `logzio.sender.MAX_BULK_SIZE_IN_BYTES` | ثابت |
| `لوجزيو_سيندير_باكاج_NAME` | `logzio.sender.PACKAGE_NAME` | ثابت |
| `لوجزيو_سيندير_باكاج_فيرسيون` | `logzio.sender.PACKAGE_VERSION` | ثابت |
