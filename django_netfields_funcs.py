"""مولّد تلقائياً — مكتبة django_netfields لـ APL.

مكتبة netfields للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية netfields، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_NETFIELDS_FUNCS = {
    "نيتفيلدس_ابس_نيتفيلدس_إعداد": "netfields.apps.NetfieldsConfig",
    "نيتفيلدس_بسيكوبج_2_أنواع_ماكادر": "netfields.psycopg2_types.Macaddr",
    "نيتفيلدس_بسيكوبج_2_أنواع_ماكادر_8": "netfields.psycopg2_types.Macaddr8",
    "نيتفيلدس_بسيكوبج_2_أنواع_ماكادر_8_جيتكوتيد": "netfields.psycopg2_types.Macaddr8.getquoted",
    "نيتفيلدس_بسيكوبج_2_أنواع_ماكادر_جيتكوتيد": "netfields.psycopg2_types.Macaddr.getquoted",
    "نيتفيلدس_بسيكوبج_3_أنواع_ماكادر": "netfields.psycopg3_types.Macaddr",
    "نيتفيلدس_بسيكوبج_3_أنواع_ماكادر_8": "netfields.psycopg3_types.Macaddr8",
    "نيتفيلدس_بسيكوبج_3_أنواع_ينيت": "netfields.psycopg3_types.Inet",
    "نيتفيلدس_ريست_فراميورك_MAC_ادريس_8_فيلد": "netfields.rest_framework.MACAddress8Field",
    "نيتفيلدس_ريست_فراميورك_MAC_ادريس_8_فيلد_إلى_ريبريسينتاتيون": "netfields.rest_framework.MACAddress8Field.to_representation",
    "نيتفيلدس_ريست_فراميورك_MAC_ادريس_8_فيلد_إلى_ينتيرنال_قيمة": "netfields.rest_framework.MACAddress8Field.to_internal_value",
    "نيتفيلدس_ريست_فراميورك_MAC_ادريس_فيلد": "netfields.rest_framework.MACAddressField",
    "نيتفيلدس_ريست_فراميورك_MAC_ادريس_فيلد_إلى_ريبريسينتاتيون": "netfields.rest_framework.MACAddressField.to_representation",
    "نيتفيلدس_ريست_فراميورك_MAC_ادريس_فيلد_إلى_ينتيرنال_قيمة": "netfields.rest_framework.MACAddressField.to_internal_value",
    "نيتفيلدس_ريست_فراميورك_سيدر_ادريس_فيلد": "netfields.rest_framework.CidrAddressField",
    "نيتفيلدس_ريست_فراميورك_سيدر_ادريس_فيلد_إلى_ريبريسينتاتيون": "netfields.rest_framework.CidrAddressField.to_representation",
    "نيتفيلدس_ريست_فراميورك_سيدر_ادريس_فيلد_إلى_ينتيرنال_قيمة": "netfields.rest_framework.CidrAddressField.to_internal_value",
    "نيتفيلدس_ريست_فراميورك_نيت_موديل_سيرياليزير": "netfields.rest_framework.NetModelSerializer",
    "نيتفيلدس_ريست_فراميورك_ينيت_ادريس_فيلد": "netfields.rest_framework.InetAddressField",
    "نيتفيلدس_ريست_فراميورك_ينيت_ادريس_فيلد_إلى_ريبريسينتاتيون": "netfields.rest_framework.InetAddressField.to_representation",
    "نيتفيلدس_ريست_فراميورك_ينيت_ادريس_فيلد_إلى_ينتيرنال_قيمة": "netfields.rest_framework.InetAddressField.to_internal_value",
    "نيتفيلدس_فورمس_MAC_ادريس_8_فورم_فيلد": "netfields.forms.MACAddress8FormField",
    "نيتفيلدس_فورمس_MAC_ادريس_8_فورم_فيلد_إلى_بيثون": "netfields.forms.MACAddress8FormField.to_python",
    "نيتفيلدس_فورمس_MAC_ادريس_8_فورم_فيلد_ويدجيت_اترس": "netfields.forms.MACAddress8FormField.widget_attrs",
    "نيتفيلدس_فورمس_MAC_ادريس_فورم_فيلد": "netfields.forms.MACAddressFormField",
    "نيتفيلدس_فورمس_MAC_ادريس_فورم_فيلد_إلى_بيثون": "netfields.forms.MACAddressFormField.to_python",
    "نيتفيلدس_فورمس_MAC_ادريس_فورم_فيلد_ويدجيت_اترس": "netfields.forms.MACAddressFormField.widget_attrs",
    "نيتفيلدس_فورمس_سيدر_ادريس_فورم_فيلد": "netfields.forms.CidrAddressFormField",
    "نيتفيلدس_فورمس_سيدر_ادريس_فورم_فيلد_إلى_بيثون": "netfields.forms.CidrAddressFormField.to_python",
    "نيتفيلدس_فورمس_نو_بريفيكس_ينيت_ادريس_فورم_فيلد": "netfields.forms.NoPrefixInetAddressFormField",
    "نيتفيلدس_فورمس_نو_بريفيكس_ينيت_ادريس_فورم_فيلد_إلى_بيثون": "netfields.forms.NoPrefixInetAddressFormField.to_python",
    "نيتفيلدس_فورمس_ينيت_ادريس_فورم_فيلد": "netfields.forms.InetAddressFormField",
    "نيتفيلدس_فورمس_ينيت_ادريس_فورم_فيلد_إلى_بيثون": "netfields.forms.InetAddressFormField.to_python",
    "نيتفيلدس_فونكتيونس_ابريف": "netfields.functions.Abbrev",
    "نيتفيلدس_فونكتيونس_اس_نص": "netfields.functions.AsText",
    "نيتفيلدس_فونكتيونس_برودكاست": "netfields.functions.Broadcast",
    "نيتفيلدس_فونكتيونس_ترونك": "netfields.functions.Trunc",
    "نيتفيلدس_فونكتيونس_ضبط_ماسكلين": "netfields.functions.SetMasklen",
    "نيتفيلدس_فونكتيونس_فاميلي": "netfields.functions.Family",
    "نيتفيلدس_فونكتيونس_ماسكلين": "netfields.functions.Masklen",
    "نيتفيلدس_فونكتيونس_ماكادر_8_ضبط_7_بيت": "netfields.functions.Macaddr8Set7bit",
    "نيتفيلدس_فونكتيونس_ميرج": "netfields.functions.Merge",
    "نيتفيلدس_فونكتيونس_نيتماسك": "netfields.functions.Netmask",
    "نيتفيلدس_فونكتيونس_نيتورك": "netfields.functions.Network",
    "نيتفيلدس_فونكتيونس_هل_سام_فاميلي": "netfields.functions.IsSameFamily",
    "نيتفيلدس_فونكتيونس_هوست": "netfields.functions.Host",
    "نيتفيلدس_فونكتيونس_هوستماسك": "netfields.functions.Hostmask",
    "نيتفيلدس_فيلدس_MAC_ادريس_8_فيلد": "netfields.fields.MACAddress8Field",
    "نيتفيلدس_فيلدس_MAC_ادريس_8_فيلد_إلى_بيثون": "netfields.fields.MACAddress8Field.to_python",
    "نيتفيلدس_فيلدس_MAC_ادريس_8_فيلد_جلب_بريب_قيمة": "netfields.fields.MACAddress8Field.get_prep_value",
    "نيتفيلدس_فيلدس_MAC_ادريس_8_فيلد_جلب_دب_بريب_قيمة": "netfields.fields.MACAddress8Field.get_db_prep_value",
    "نيتفيلدس_فيلدس_MAC_ادريس_8_فيلد_دب_نوع": "netfields.fields.MACAddress8Field.db_type",
    "نيتفيلدس_فيلدس_MAC_ادريس_8_فيلد_فروم_دب_قيمة": "netfields.fields.MACAddress8Field.from_db_value",
    "نيتفيلدس_فيلدس_MAC_ادريس_8_فيلد_فورمفيلد": "netfields.fields.MACAddress8Field.formfield",
    "نيتفيلدس_فيلدس_MAC_ادريس_فيلد": "netfields.fields.MACAddressField",
    "نيتفيلدس_فيلدس_MAC_ادريس_فيلد_إلى_بيثون": "netfields.fields.MACAddressField.to_python",
    "نيتفيلدس_فيلدس_MAC_ادريس_فيلد_جلب_بريب_قيمة": "netfields.fields.MACAddressField.get_prep_value",
    "نيتفيلدس_فيلدس_MAC_ادريس_فيلد_جلب_دب_بريب_قيمة": "netfields.fields.MACAddressField.get_db_prep_value",
    "نيتفيلدس_فيلدس_MAC_ادريس_فيلد_دب_نوع": "netfields.fields.MACAddressField.db_type",
    "نيتفيلدس_فيلدس_MAC_ادريس_فيلد_فروم_دب_قيمة": "netfields.fields.MACAddressField.from_db_value",
    "نيتفيلدس_فيلدس_MAC_ادريس_فيلد_فورمفيلد": "netfields.fields.MACAddressField.formfield",
    "نيتفيلدس_فيلدس_سيدر_ادريس_فيلد": "netfields.fields.CidrAddressField",
    "نيتفيلدس_فيلدس_سيدر_ادريس_فيلد_بيثون_نوع": "netfields.fields.CidrAddressField.python_type",
    "نيتفيلدس_فيلدس_سيدر_ادريس_فيلد_دب_نوع": "netfields.fields.CidrAddressField.db_type",
    "نيتفيلدس_فيلدس_سيدر_ادريس_فيلد_فورم_كلاس": "netfields.fields.CidrAddressField.form_class",
    "نيتفيلدس_فيلدس_ينيت_ادريس_فيلد": "netfields.fields.InetAddressField",
    "نيتفيلدس_فيلدس_ينيت_ادريس_فيلد_إلى_بيثون": "netfields.fields.InetAddressField.to_python",
    "نيتفيلدس_فيلدس_ينيت_ادريس_فيلد_بيثون_نوع": "netfields.fields.InetAddressField.python_type",
    "نيتفيلدس_فيلدس_ينيت_ادريس_فيلد_جلب_بريب_قيمة": "netfields.fields.InetAddressField.get_prep_value",
    "نيتفيلدس_فيلدس_ينيت_ادريس_فيلد_دب_نوع": "netfields.fields.InetAddressField.db_type",
    "نيتفيلدس_فيلدس_ينيت_ادريس_فيلد_فورم_كلاس": "netfields.fields.InetAddressField.form_class",
    "نيتفيلدس_لوكوبس_I_ريجيكس": "netfields.lookups.IRegex",
    "نيتفيلدس_لوكوبس_I_ستارتس_ويث": "netfields.lookups.IStartsWith",
    "نيتفيلدس_لوكوبس_I_نهاية_ويث": "netfields.lookups.IEndsWith",
    "نيتفيلدس_لوكوبس_أدنى_بريفيكسلين": "netfields.lookups.MinPrefixlen",
    "نيتفيلدس_لوكوبس_أقصى_بريفيكسلين": "netfields.lookups.MaxPrefixlen",
    "نيتفيلدس_لوكوبس_ادريس_لوكوب": "netfields.lookups.AddressLookup",
    "نيتفيلدس_لوكوبس_ادريس_لوكوب_جلب_بريب_لوكوب": "netfields.lookups.AddressLookup.get_prep_lookup",
    "نيتفيلدس_لوكوبس_بريفيكسلين": "netfields.lookups.Prefixlen",
    "نيتفيلدس_لوكوبس_بريفيكسلين_اس_سقل": "netfields.lookups.Prefixlen.as_sql",
    "نيتفيلدس_لوكوبس_ريجيكس": "netfields.lookups.Regex",
    "نيتفيلدس_لوكوبس_ستارتس_ويث": "netfields.lookups.StartsWith",
    "نيتفيلدس_لوكوبس_فاميلي": "netfields.lookups.Family",
    "نيتفيلدس_لوكوبس_فاميلي_اس_سقل": "netfields.lookups.Family.as_sql",
    "نيتفيلدس_لوكوبس_نهاية_ويث": "netfields.lookups.EndsWith",
    "نيتفيلدس_لوكوبس_نيت_فيلد_مزخرف_ميكسين": "netfields.lookups.NetFieldDecoratorMixin",
    "نيتفيلدس_لوكوبس_نيت_فيلد_مزخرف_ميكسين_بروسيس_لهس": "netfields.lookups.NetFieldDecoratorMixin.process_lhs",
    "نيتفيلدس_لوكوبس_نيت_كونتينيد": "netfields.lookups.NetContained",
    "نيتفيلدس_لوكوبس_نيت_كونتينيد_اس_سقل": "netfields.lookups.NetContained.as_sql",
    "نيتفيلدس_لوكوبس_نيت_كونتينيد_ور_يكوال": "netfields.lookups.NetContainedOrEqual",
    "نيتفيلدس_لوكوبس_نيت_كونتينيد_ور_يكوال_اس_سقل": "netfields.lookups.NetContainedOrEqual.as_sql",
    "نيتفيلدس_لوكوبس_نيت_وفيرلابس": "netfields.lookups.NetOverlaps",
    "نيتفيلدس_لوكوبس_نيت_وفيرلابس_اس_سقل": "netfields.lookups.NetOverlaps.as_sql",
    "نيتفيلدس_لوكوبس_نيت_يحتوي": "netfields.lookups.NetContains",
    "نيتفيلدس_لوكوبس_نيت_يحتوي_اس_سقل": "netfields.lookups.NetContains.as_sql",
    "نيتفيلدس_لوكوبس_نيت_يحتوي_ور_يكوالس": "netfields.lookups.NetContainsOrEquals",
    "نيتفيلدس_لوكوبس_نيت_يحتوي_ور_يكوالس_اس_سقل": "netfields.lookups.NetContainsOrEquals.as_sql",
    "نيتفيلدس_لوكوبس_نيتورك_لوكوب": "netfields.lookups.NetworkLookup",
    "نيتفيلدس_لوكوبس_نيتورك_لوكوب_جلب_بريب_لوكوب": "netfields.lookups.NetworkLookup.get_prep_lookup",
    "نيتفيلدس_لوكوبس_هوست_مطابقات": "netfields.lookups.HostMatches",
    "نيتفيلدس_لوكوبس_هوست_مطابقات_اس_سقل": "netfields.lookups.HostMatches.as_sql",
    "نيتفيلدس_لوكوبس_ينفاليد_سيرتش_لوكوب": "netfields.lookups.InvalidSearchLookup",
    "نيتفيلدس_لوكوبس_ينفاليد_سيرتش_لوكوب_اس_سقل": "netfields.lookups.InvalidSearchLookup.as_sql",
    "نيتفيلدس_لوكوبس_ينفاليد_لوكوب": "netfields.lookups.InvalidLookup",
    "نيتفيلدس_لوكوبس_ينفاليد_لوكوب_اس_سقل": "netfields.lookups.InvalidLookup.as_sql",
    "نيتفيلدس_ماك_ماك_ونيكس_كومون": "netfields.mac.mac_unix_common",
    "نيتفيلدس_ماك_ماك_يوي_64": "netfields.mac.mac_eui64",
    "نيتفيلدس_ماناجيرس_نيت_ماناجير": "netfields.managers.NetManager",
    "نيتفيلدس_ماناجيرس_نيت_ماناجير_صفّي": "netfields.managers.NetManager.filter",
}

DJANGO_NETFIELDS_CONSTS = {
    "نيتفيلدس_بسيكوبج_2_أنواع_سيدراري_OID": "netfields.psycopg2_types.CIDRARRAY_OID",
    "نيتفيلدس_بسيكوبج_2_أنواع_ماكادراري8_OID": "netfields.psycopg2_types.MACADDRARRAY8_OID",
    "نيتفيلدس_بسيكوبج_2_أنواع_ماكادراري_OID": "netfields.psycopg2_types.MACADDRARRAY_OID",
}

IMPORT_MODULES = ['netfields', 'netfields.apps', 'netfields.fields', 'netfields.forms', 'netfields.functions', 'netfields.lookups', 'netfields.mac', 'netfields.managers', 'netfields.psycopg2_types', 'netfields.psycopg3_types', 'netfields.rest_framework']
IMPORT_CHECK = r"(?<![\w.])(?:netfields)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_NETFIELDS_HELP = [
    "# django_netfields - مكتبة netfields للغة APL",
]

_DJANGO_NETFIELDS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_netfields_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_NETFIELDS_CONSTS:
        return DJANGO_NETFIELDS_CONSTS[word]
    if word in DJANGO_NETFIELDS_FUNCS:
        return DJANGO_NETFIELDS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_NETFIELDS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_NETFIELDS_TOKEN.sub(_django_netfields_replace, text)
