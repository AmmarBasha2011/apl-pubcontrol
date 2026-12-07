"""مولّد تلقائياً — مكتبة pubcontrol لـ APL.

مكتبة pubcontrol للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pubcontrol، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PUBCONTROL_FUNCS = {
    "بوبكونترول_بكبهاندلير_بوب_كونترول_كلينت_رد_نداء_هاندلير": "pubcontrol.pcccbhandler.PubControlClientCallbackHandler",
    "بوبكونترول_بكبهاندلير_بوب_كونترول_كلينت_رد_نداء_هاندلير_هاندلير": "pubcontrol.pcccbhandler.PubControlClientCallbackHandler.handler",
    "بوبكونترول_بوبسوبمونيتور_بوب_سوب_مونيتور": "pubcontrol.pubsubmonitor.PubSubMonitor",
    "بوبكونترول_بوبسوبمونيتور_بوب_سوب_مونيتور_أغلق": "pubcontrol.pubsubmonitor.PubSubMonitor.close",
    "بوبكونترول_بوبسوبمونيتور_بوب_سوب_مونيتور_هل_تشانيل_سوبسكريبيد_إلى": "pubcontrol.pubsubmonitor.PubSubMonitor.is_channel_subscribed_to",
    "بوبكونترول_بوبسوبمونيتور_بوب_سوب_مونيتور_هل_كلوسيد": "pubcontrol.pubsubmonitor.PubSubMonitor.is_closed",
    "بوبكونترول_بوبكونترول_بوب_كونترول": "pubcontrol.pubcontrol.PubControl",
    "بوبكونترول_بوبكونترول_بوب_كونترول_أضف_كلينت": "pubcontrol.pubcontrol.PubControl.add_client",
    "بوبكونترول_بوبكونترول_بوب_كونترول_أغلق": "pubcontrol.pubcontrol.PubControl.close",
    "بوبكونترول_بوبكونترول_بوب_كونترول_ابلي_إعداد": "pubcontrol.pubcontrol.PubControl.apply_config",
    "بوبكونترول_بوبكونترول_بوب_كونترول_احذف_كل_كلينتس": "pubcontrol.pubcontrol.PubControl.remove_all_clients",
    "بوبكونترول_بوبكونترول_بوب_كونترول_انتظار_كل_سينت": "pubcontrol.pubcontrol.PubControl.wait_all_sent",
    "بوبكونترول_بوبكونترول_بوب_كونترول_بوبليش": "pubcontrol.pubcontrol.PubControl.publish",
    "بوبكونترول_بوبكونترول_بوب_كونترول_فينيش": "pubcontrol.pubcontrol.PubControl.finish",
    "بوبكونترول_بوبكونترول_بوب_كونترول_هتب_استدعاء": "pubcontrol.pubcontrol.PubControl.http_call",
    "بوبكونترول_بوبكونترولكلينت_بوب_كونترول_كلينت": "pubcontrol.pubcontrolclient.PubControlClient",
    "بوبكونترول_بوبكونترولكلينت_بوب_كونترول_كلينت_أغلق": "pubcontrol.pubcontrolclient.PubControlClient.close",
    "بوبكونترول_بوبكونترولكلينت_بوب_كونترول_كلينت_انتظار_كل_سينت": "pubcontrol.pubcontrolclient.PubControlClient.wait_all_sent",
    "بوبكونترول_بوبكونترولكلينت_بوب_كونترول_كلينت_بوبليش": "pubcontrol.pubcontrolclient.PubControlClient.publish",
    "بوبكونترول_بوبكونترولكلينت_بوب_كونترول_كلينت_ضبط_اوث_باسيك": "pubcontrol.pubcontrolclient.PubControlClient.set_auth_basic",
    "بوبكونترول_بوبكونترولكلينت_بوب_كونترول_كلينت_ضبط_اوث_بيرير": "pubcontrol.pubcontrolclient.PubControlClient.set_auth_bearer",
    "بوبكونترول_بوبكونترولكلينت_بوب_كونترول_كلينت_ضبط_اوث_جوت": "pubcontrol.pubcontrolclient.PubControlClient.set_auth_jwt",
    "بوبكونترول_بوبكونترولكلينت_بوب_كونترول_كلينت_فينيش": "pubcontrol.pubcontrolclient.PubControlClient.finish",
    "بوبكونترول_بوبكونترولكلينت_بوب_كونترول_كلينت_هتب_استدعاء": "pubcontrol.pubcontrolclient.PubControlClient.http_call",
    "بوبكونترول_زمقبوبكونترولكلينت_زمق_بوب_كونترول_كلينت": "pubcontrol.zmqpubcontrolclient.ZmqPubControlClient",
    "بوبكونترول_زمقبوبكونترولكلينت_زمق_بوب_كونترول_كلينت_أغلق": "pubcontrol.zmqpubcontrolclient.ZmqPubControlClient.close",
    "بوبكونترول_زمقبوبكونترولكلينت_زمق_بوب_كونترول_كلينت_انتظار_كل_سينت": "pubcontrol.zmqpubcontrolclient.ZmqPubControlClient.wait_all_sent",
    "بوبكونترول_زمقبوبكونترولكلينت_زمق_بوب_كونترول_كلينت_بوبليش": "pubcontrol.zmqpubcontrolclient.ZmqPubControlClient.publish",
    "بوبكونترول_زمقبوبكونترولكلينت_زمق_بوب_كونترول_كلينت_كونيكت_زمق": "pubcontrol.zmqpubcontrolclient.ZmqPubControlClient.connect_zmq",
    "بوبكونترول_زمقبوبكونترولير_زمق_بوب_كونترولير": "pubcontrol.zmqpubcontroller.ZmqPubController",
    "بوبكونترول_زمقبوبكونترولير_زمق_بوب_كونترولير_إيقاف": "pubcontrol.zmqpubcontroller.ZmqPubController.stop",
    "بوبكونترول_زمقبوبكونترولير_زمق_بوب_كونترولير_بوبليش": "pubcontrol.zmqpubcontroller.ZmqPubController.publish",
    "بوبكونترول_زمقبوبكونترولير_زمق_بوب_كونترولير_ديسكونيكت": "pubcontrol.zmqpubcontroller.ZmqPubController.disconnect",
    "بوبكونترول_زمقبوبكونترولير_زمق_بوب_كونترولير_كونيكت": "pubcontrol.zmqpubcontroller.ZmqPubController.connect",
    "بوبكونترول_زمقبوبكونترولير_زمق_بوب_كونترولير_هل_تشانيل_سوبسكريبيد_إلى": "pubcontrol.zmqpubcontroller.ZmqPubController.is_channel_subscribed_to",
    "بوبكونترول_عنصر_عنصر": "pubcontrol.item.Item",
    "بوبكونترول_عنصر_عنصر_يكسبورت": "pubcontrol.item.Item.export",
    "بوبكونترول_فورمات_فورمات": "pubcontrol.format.Format",
    "بوبكونترول_فورمات_فورمات_اسم": "pubcontrol.format.Format.name",
    "بوبكونترول_فورمات_فورمات_يكسبورت": "pubcontrol.format.Format.export",
}

PUBCONTROL_CONSTS = {
}

IMPORT_MODULES = ['pubcontrol', 'pubcontrol.format', 'pubcontrol.item', 'pubcontrol.pcccbhandler', 'pubcontrol.pubcontrol', 'pubcontrol.pubcontrolclient', 'pubcontrol.pubsubmonitor', 'pubcontrol.zmqpubcontrolclient', 'pubcontrol.zmqpubcontroller']
IMPORT_CHECK = r"(?<![\w.])(?:pubcontrol)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PUBCONTROL_HELP = [
    "# pubcontrol - مكتبة pubcontrol للغة APL",
]

_PUBCONTROL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pubcontrol_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PUBCONTROL_CONSTS:
        return PUBCONTROL_CONSTS[word]
    if word in PUBCONTROL_FUNCS:
        return PUBCONTROL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PUBCONTROL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PUBCONTROL_TOKEN.sub(_pubcontrol_replace, text)
