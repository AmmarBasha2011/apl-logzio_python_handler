"""مولّد تلقائياً — مكتبة logzio_python_handler لـ APL.

مكتبة logzio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية logzio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOGZIO_PYTHON_HANDLER_FUNCS = {
    "لوجزيو_سيندير_باكوب_لوجس": "logzio.sender.backup_logs",
    "لوجزيو_سيندير_لوجزيو_سيندير": "logzio.sender.LogzioSender",
    "لوجزيو_سيندير_لوجزيو_سيندير_ألحق": "logzio.sender.LogzioSender.append",
    "لوجزيو_سيندير_لوجزيو_سيندير_فلوش": "logzio.sender.LogzioSender.flush",
    "لوجزيو_فلوشير_لوجزيو_فلوشير": "logzio.flusher.LogzioFlusher",
    "لوجزيو_لوجير_جلب_ستداوت_لوجير": "logzio.logger.get_stdout_logger",
    "لوجزيو_لوجير_جلب_لوجير": "logzio.logger.get_logger",
    "لوجزيو_هاندلير_لوجزيو_هاندلير": "logzio.handler.LogzioHandler",
    "لوجزيو_هاندلير_لوجزيو_هاندلير_فلوش": "logzio.handler.LogzioHandler.flush",
    "لوجزيو_هاندلير_لوجزيو_هاندلير_فورمات": "logzio.handler.LogzioHandler.format",
    "لوجزيو_هاندلير_لوجزيو_هاندلير_فورمات_استثناء": "logzio.handler.LogzioHandler.format_exception",
    "لوجزيو_هاندلير_لوجزيو_هاندلير_فورمات_ميساج": "logzio.handler.LogzioHandler.format_message",
    "لوجزيو_هاندلير_لوجزيو_هاندلير_يكسترا_فيلدس": "logzio.handler.LogzioHandler.extra_fields",
    "لوجزيو_هاندلير_لوجزيو_هاندلير_يميت": "logzio.handler.LogzioHandler.emit",
    "لوجزيو_هاندلير_يكسترا_فيلدس_سجل_صفّي": "logzio.handler.ExtraFieldsLogFilter",
    "لوجزيو_هاندلير_يكسترا_فيلدس_سجل_صفّي_صفّي": "logzio.handler.ExtraFieldsLogFilter.filter",
    "لوجزيو_يكسيبتيونس_لوجزيو_استثناء": "logzio.exceptions.LogzioException",
}

LOGZIO_PYTHON_HANDLER_CONSTS = {
    "لوجزيو_سيندير_MAX_BULK_SIZE_IN_BYTES": "logzio.sender.MAX_BULK_SIZE_IN_BYTES",
    "لوجزيو_سيندير_باكاج_NAME": "logzio.sender.PACKAGE_NAME",
    "لوجزيو_سيندير_باكاج_فيرسيون": "logzio.sender.PACKAGE_VERSION",
}

IMPORT_MODULES = ['logzio', 'logzio.exceptions', 'logzio.flusher', 'logzio.handler', 'logzio.logger', 'logzio.sender']
IMPORT_CHECK = r"(?<![\w.])(?:logzio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOGZIO_PYTHON_HANDLER_HELP = [
    "# logzio_python_handler - مكتبة logzio للغة APL",
]

_LOGZIO_PYTHON_HANDLER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _logzio_python_handler_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOGZIO_PYTHON_HANDLER_CONSTS:
        return LOGZIO_PYTHON_HANDLER_CONSTS[word]
    if word in LOGZIO_PYTHON_HANDLER_FUNCS:
        return LOGZIO_PYTHON_HANDLER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOGZIO_PYTHON_HANDLER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOGZIO_PYTHON_HANDLER_TOKEN.sub(_logzio_python_handler_replace, text)
