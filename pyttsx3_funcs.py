"""مولّد تلقائياً — مكتبة pyttsx3 لـ APL.

مكتبة pyttsx3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyttsx3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTTSX3_FUNCS = {
    "بيتسكس_3_دريفير_دريفير_بروكسي": "pyttsx3.driver.DriverProxy",
    "بيتسكس_3_دريفير_دريفير_بروكسي_إيقاف": "pyttsx3.driver.DriverProxy.stop",
    "بيتسكس_3_دريفير_دريفير_بروكسي_بدء_لوب": "pyttsx3.driver.DriverProxy.startLoop",
    "بيتسكس_3_دريفير_دريفير_بروكسي_جلب_بروبيرتي": "pyttsx3.driver.DriverProxy.getProperty",
    "بيتسكس_3_دريفير_دريفير_بروكسي_ساف_إلى_ملف": "pyttsx3.driver.DriverProxy.save_to_file",
    "بيتسكس_3_دريفير_دريفير_بروكسي_سي": "pyttsx3.driver.DriverProxy.say",
    "بيتسكس_3_دريفير_دريفير_بروكسي_شغّل_اند_انتظار": "pyttsx3.driver.DriverProxy.runAndWait",
    "بيتسكس_3_دريفير_دريفير_بروكسي_ضبط_بروبيرتي": "pyttsx3.driver.DriverProxy.setProperty",
    "بيتسكس_3_دريفير_دريفير_بروكسي_ضبط_بوسي": "pyttsx3.driver.DriverProxy.setBusy",
    "بيتسكس_3_دريفير_دريفير_بروكسي_كرر": "pyttsx3.driver.DriverProxy.iterate",
    "بيتسكس_3_دريفير_دريفير_بروكسي_نهاية_لوب": "pyttsx3.driver.DriverProxy.endLoop",
    "بيتسكس_3_دريفير_دريفير_بروكسي_نوتيفي": "pyttsx3.driver.DriverProxy.notify",
    "بيتسكس_3_دريفير_دريفير_بروكسي_هل_بوسي": "pyttsx3.driver.DriverProxy.isBusy",
    "بيتسكس_3_دريفيرس_دومي_بويلد_دريفير": "pyttsx3.drivers.dummy.buildDriver",
    "بيتسكس_3_دريفيرس_دومي_دومي_دريفير": "pyttsx3.drivers.dummy.DummyDriver",
    "بيتسكس_3_دريفيرس_دومي_دومي_دريفير_إيقاف": "pyttsx3.drivers.dummy.DummyDriver.stop",
    "بيتسكس_3_دريفيرس_دومي_دومي_دريفير_بدء_لوب": "pyttsx3.drivers.dummy.DummyDriver.startLoop",
    "بيتسكس_3_دريفيرس_دومي_دومي_دريفير_جلب_بروبيرتي": "pyttsx3.drivers.dummy.DummyDriver.getProperty",
    "بيتسكس_3_دريفيرس_دومي_دومي_دريفير_ديستروي": "pyttsx3.drivers.dummy.DummyDriver.destroy",
    "بيتسكس_3_دريفيرس_دومي_دومي_دريفير_سي": "pyttsx3.drivers.dummy.DummyDriver.say",
    "بيتسكس_3_دريفيرس_دومي_دومي_دريفير_ضبط_بروبيرتي": "pyttsx3.drivers.dummy.DummyDriver.setProperty",
    "بيتسكس_3_دريفيرس_دومي_دومي_دريفير_كرر": "pyttsx3.drivers.dummy.DummyDriver.iterate",
    "بيتسكس_3_دريفيرس_دومي_دومي_دريفير_نهاية_لوب": "pyttsx3.drivers.dummy.DummyDriver.endLoop",
    "بيتسكس_3_سبيك": "pyttsx3.speak",
    "بيتسكس_3_فويك_فويك": "pyttsx3.voice.Voice",
    "بيتسكس_3_ينجين_افتراضي_ينجين_حسب_سيس_بلاتفورم": "pyttsx3.engine.default_engine_by_sys_platform",
    "بيتسكس_3_ينجين_ينجين": "pyttsx3.engine.Engine",
    "بيتسكس_3_ينجين_ينجين_إيقاف": "pyttsx3.engine.Engine.stop",
    "بيتسكس_3_ينجين_ينجين_بدء_لوب": "pyttsx3.engine.Engine.startLoop",
    "بيتسكس_3_ينجين_ينجين_جلب_بروبيرتي": "pyttsx3.engine.Engine.getProperty",
    "بيتسكس_3_ينجين_ينجين_ديسكونيكت": "pyttsx3.engine.Engine.disconnect",
    "بيتسكس_3_ينجين_ينجين_ساف_إلى_ملف": "pyttsx3.engine.Engine.save_to_file",
    "بيتسكس_3_ينجين_ينجين_سي": "pyttsx3.engine.Engine.say",
    "بيتسكس_3_ينجين_ينجين_شغّل_اند_انتظار": "pyttsx3.engine.Engine.runAndWait",
    "بيتسكس_3_ينجين_ينجين_ضبط_بروبيرتي": "pyttsx3.engine.Engine.setProperty",
    "بيتسكس_3_ينجين_ينجين_كرر": "pyttsx3.engine.Engine.iterate",
    "بيتسكس_3_ينجين_ينجين_كونيكت": "pyttsx3.engine.Engine.connect",
    "بيتسكس_3_ينجين_ينجين_نهاية_لوب": "pyttsx3.engine.Engine.endLoop",
    "بيتسكس_3_ينجين_ينجين_هل_بوسي": "pyttsx3.engine.Engine.isBusy",
    "بيتسكس_3_ينجين_ينجينيس_حسب_سيس_بلاتفورم": "pyttsx3.engine.engines_by_sys_platform",
    "بيتسكس_3_ينيت": "pyttsx3.init",
}

PYTTSX3_CONSTS = {
}

IMPORT_MODULES = ['pyttsx3', 'pyttsx3.driver', 'pyttsx3.drivers.dummy', 'pyttsx3.engine', 'pyttsx3.voice']
IMPORT_CHECK = r"(?<![\w.])(?:pyttsx3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTTSX3_HELP = [
    "# pyttsx3 - مكتبة pyttsx3 للغة APL",
]

_PYTTSX3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyttsx3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTTSX3_CONSTS:
        return PYTTSX3_CONSTS[word]
    if word in PYTTSX3_FUNCS:
        return PYTTSX3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTTSX3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTTSX3_TOKEN.sub(_pyttsx3_replace, text)
