"""مولّد تلقائياً — مكتبة faker_vehicle لـ APL.

مكتبة faker_vehicle للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية faker_vehicle، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FAKER_VEHICLE_FUNCS = {
    "فاكير_فيهيكل_فيهيكل_بروفيدير": "faker_vehicle.VehicleProvider",
    "فاكير_فيهيكل_فيهيكل_بروفيدير_فيهيكل_سنة": "faker_vehicle.VehicleProvider.vehicle_year",
    "فاكير_فيهيكل_فيهيكل_بروفيدير_فيهيكل_سنة_ماك_موديل": "faker_vehicle.VehicleProvider.vehicle_year_make_model",
    "فاكير_فيهيكل_فيهيكل_بروفيدير_فيهيكل_سنة_ماك_موديل_كات": "faker_vehicle.VehicleProvider.vehicle_year_make_model_cat",
    "فاكير_فيهيكل_فيهيكل_بروفيدير_فيهيكل_كاتيجوري": "faker_vehicle.VehicleProvider.vehicle_category",
    "فاكير_فيهيكل_فيهيكل_بروفيدير_فيهيكل_ماك": "faker_vehicle.VehicleProvider.vehicle_make",
    "فاكير_فيهيكل_فيهيكل_بروفيدير_فيهيكل_ماك_موديل": "faker_vehicle.VehicleProvider.vehicle_make_model",
    "فاكير_فيهيكل_فيهيكل_بروفيدير_فيهيكل_موديل": "faker_vehicle.VehicleProvider.vehicle_model",
    "فاكير_فيهيكل_فيهيكل_بروفيدير_فيهيكل_وبجيكت": "faker_vehicle.VehicleProvider.vehicle_object",
    "فاكير_فيهيكل_فيهيكل_بروفيدير_ماتشين_سنة": "faker_vehicle.VehicleProvider.machine_year",
    "فاكير_فيهيكل_فيهيكل_بروفيدير_ماتشين_سنة_ماك_موديل": "faker_vehicle.VehicleProvider.machine_year_make_model",
    "فاكير_فيهيكل_فيهيكل_بروفيدير_ماتشين_سنة_ماك_موديل_كات": "faker_vehicle.VehicleProvider.machine_year_make_model_cat",
    "فاكير_فيهيكل_فيهيكل_بروفيدير_ماتشين_كاتيجوري": "faker_vehicle.VehicleProvider.machine_category",
    "فاكير_فيهيكل_فيهيكل_بروفيدير_ماتشين_ماك": "faker_vehicle.VehicleProvider.machine_make",
    "فاكير_فيهيكل_فيهيكل_بروفيدير_ماتشين_ماك_موديل": "faker_vehicle.VehicleProvider.machine_make_model",
    "فاكير_فيهيكل_فيهيكل_بروفيدير_ماتشين_موديل": "faker_vehicle.VehicleProvider.machine_model",
    "فاكير_فيهيكل_فيهيكل_بروفيدير_ماتشين_وبجيكت": "faker_vehicle.VehicleProvider.machine_object",
}

FAKER_VEHICLE_CONSTS = {
}

IMPORT_MODULES = ['faker_vehicle']
IMPORT_CHECK = r"(?<![\w.])(?:faker_vehicle)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FAKER_VEHICLE_HELP = [
    "# faker_vehicle - مكتبة faker_vehicle للغة APL",
]

_FAKER_VEHICLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _faker_vehicle_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FAKER_VEHICLE_CONSTS:
        return FAKER_VEHICLE_CONSTS[word]
    if word in FAKER_VEHICLE_FUNCS:
        return FAKER_VEHICLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FAKER_VEHICLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FAKER_VEHICLE_TOKEN.sub(_faker_vehicle_replace, text)
