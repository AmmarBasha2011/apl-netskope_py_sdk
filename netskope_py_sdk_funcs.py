"""مولّد تلقائياً — مكتبة netskope_py_sdk لـ APL.

مكتبة netskope للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية netskope، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NETSKOPE_PY_SDK_FUNCS = {
    "نيتسكوب_ريساورسيس_اليرتس_اسينك_اليرتس_ريساورك": "netskope.resources.alerts.AsyncAlertsResource",
    "نيتسكوب_ريساورسيس_اليرتس_اسينك_اليرتس_ريساورك_جلب": "netskope.resources.alerts.AsyncAlertsResource.get",
    "نيتسكوب_ريساورسيس_اليرتس_اسينك_اليرتس_ريساورك_قائمة": "netskope.resources.alerts.AsyncAlertsResource.list",
    "نيتسكوب_ريساورسيس_اليرتس_اليرتس_ريساورك": "netskope.resources.alerts.AlertsResource",
    "نيتسكوب_ريساورسيس_اليرتس_اليرتس_ريساورك_جلب": "netskope.resources.alerts.AlertsResource.get",
    "نيتسكوب_ريساورسيس_اليرتس_اليرتس_ريساورك_قائمة": "netskope.resources.alerts.AlertsResource.list",
    "نيتسكوب_ريساورسيس_بريفات_ابس_اسينك_بريفات_ابس_ريساورك": "netskope.resources.private_apps.AsyncPrivateAppsResource",
    "نيتسكوب_ريساورسيس_بريفات_ابس_اسينك_بريفات_ابس_ريساورك_إنشاء": "netskope.resources.private_apps.AsyncPrivateAppsResource.create",
    "نيتسكوب_ريساورسيس_بريفات_ابس_اسينك_بريفات_ابس_ريساورك_احذف": "netskope.resources.private_apps.AsyncPrivateAppsResource.delete",
    "نيتسكوب_ريساورسيس_بريفات_ابس_اسينك_بريفات_ابس_ريساورك_جلب": "netskope.resources.private_apps.AsyncPrivateAppsResource.get",
    "نيتسكوب_ريساورسيس_بريفات_ابس_اسينك_بريفات_ابس_ريساورك_حدّث": "netskope.resources.private_apps.AsyncPrivateAppsResource.update",
    "نيتسكوب_ريساورسيس_بريفات_ابس_اسينك_بريفات_ابس_ريساورك_قائمة": "netskope.resources.private_apps.AsyncPrivateAppsResource.list",
    "نيتسكوب_ريساورسيس_بريفات_ابس_بريفات_ابس_ريساورك": "netskope.resources.private_apps.PrivateAppsResource",
    "نيتسكوب_ريساورسيس_بريفات_ابس_بريفات_ابس_ريساورك_إنشاء": "netskope.resources.private_apps.PrivateAppsResource.create",
    "نيتسكوب_ريساورسيس_بريفات_ابس_بريفات_ابس_ريساورك_احذف": "netskope.resources.private_apps.PrivateAppsResource.delete",
    "نيتسكوب_ريساورسيس_بريفات_ابس_بريفات_ابس_ريساورك_جلب": "netskope.resources.private_apps.PrivateAppsResource.get",
    "نيتسكوب_ريساورسيس_بريفات_ابس_بريفات_ابس_ريساورك_حدّث": "netskope.resources.private_apps.PrivateAppsResource.update",
    "نيتسكوب_ريساورسيس_بريفات_ابس_بريفات_ابس_ريساورك_قائمة": "netskope.resources.private_apps.PrivateAppsResource.list",
    "نيتسكوب_ريساورسيس_بوبليشيرس_اسينك_بوبليشيرس_ريساورك": "netskope.resources.publishers.AsyncPublishersResource",
    "نيتسكوب_ريساورسيس_بوبليشيرس_اسينك_بوبليشيرس_ريساورك_إنشاء": "netskope.resources.publishers.AsyncPublishersResource.create",
    "نيتسكوب_ريساورسيس_بوبليشيرس_اسينك_بوبليشيرس_ريساورك_احذف": "netskope.resources.publishers.AsyncPublishersResource.delete",
    "نيتسكوب_ريساورسيس_بوبليشيرس_اسينك_بوبليشيرس_ريساورك_جلب": "netskope.resources.publishers.AsyncPublishersResource.get",
    "نيتسكوب_ريساورسيس_بوبليشيرس_اسينك_بوبليشيرس_ريساورك_حدّث": "netskope.resources.publishers.AsyncPublishersResource.update",
    "نيتسكوب_ريساورسيس_بوبليشيرس_اسينك_بوبليشيرس_ريساورك_قائمة": "netskope.resources.publishers.AsyncPublishersResource.list",
    "نيتسكوب_ريساورسيس_بوبليشيرس_بوبليشيرس_ريساورك": "netskope.resources.publishers.PublishersResource",
    "نيتسكوب_ريساورسيس_بوبليشيرس_بوبليشيرس_ريساورك_إنشاء": "netskope.resources.publishers.PublishersResource.create",
    "نيتسكوب_ريساورسيس_بوبليشيرس_بوبليشيرس_ريساورك_احذف": "netskope.resources.publishers.PublishersResource.delete",
    "نيتسكوب_ريساورسيس_بوبليشيرس_بوبليشيرس_ريساورك_جلب": "netskope.resources.publishers.PublishersResource.get",
    "نيتسكوب_ريساورسيس_بوبليشيرس_بوبليشيرس_ريساورك_حدّث": "netskope.resources.publishers.PublishersResource.update",
    "نيتسكوب_ريساورسيس_بوبليشيرس_بوبليشيرس_ريساورك_قائمة": "netskope.resources.publishers.PublishersResource.list",
    "نيتسكوب_ريساورسيس_ستيرينج_اسينك_ستيرينج_ريساورك": "netskope.resources.steering.AsyncSteeringResource",
    "نيتسكوب_ريساورسيس_ستيرينج_اسينك_ستيرينج_ريساورك_جلب_إعداد": "netskope.resources.steering.AsyncSteeringResource.get_config",
    "نيتسكوب_ريساورسيس_ستيرينج_اسينك_ستيرينج_ريساورك_جلب_تونيل": "netskope.resources.steering.AsyncSteeringResource.get_tunnel",
    "نيتسكوب_ريساورسيس_ستيرينج_اسينك_ستيرينج_ريساورك_حدّث_إعداد": "netskope.resources.steering.AsyncSteeringResource.update_config",
    "نيتسكوب_ريساورسيس_ستيرينج_اسينك_ستيرينج_ريساورك_قائمة_بوبس": "netskope.resources.steering.AsyncSteeringResource.list_pops",
    "نيتسكوب_ريساورسيس_ستيرينج_اسينك_ستيرينج_ريساورك_قائمة_تونيلس": "netskope.resources.steering.AsyncSteeringResource.list_tunnels",
    "نيتسكوب_ريساورسيس_ستيرينج_ستيرينج_ريساورك": "netskope.resources.steering.SteeringResource",
    "نيتسكوب_ريساورسيس_ستيرينج_ستيرينج_ريساورك_جلب_إعداد": "netskope.resources.steering.SteeringResource.get_config",
    "نيتسكوب_ريساورسيس_ستيرينج_ستيرينج_ريساورك_جلب_تونيل": "netskope.resources.steering.SteeringResource.get_tunnel",
    "نيتسكوب_ريساورسيس_ستيرينج_ستيرينج_ريساورك_حدّث_إعداد": "netskope.resources.steering.SteeringResource.update_config",
    "نيتسكوب_ريساورسيس_ستيرينج_ستيرينج_ريساورك_قائمة_بوبس": "netskope.resources.steering.SteeringResource.list_pops",
    "نيتسكوب_ريساورسيس_ستيرينج_ستيرينج_ريساورك_قائمة_تونيلس": "netskope.resources.steering.SteeringResource.list_tunnels",
    "نيتسكوب_ريساورسيس_سيم_اسينك_سيم_جراوبس_ريساورك": "netskope.resources.scim.AsyncScimGroupsResource",
    "نيتسكوب_ريساورسيس_سيم_اسينك_سيم_جراوبس_ريساورك_إنشاء": "netskope.resources.scim.AsyncScimGroupsResource.create",
    "نيتسكوب_ريساورسيس_سيم_اسينك_سيم_جراوبس_ريساورك_احذف": "netskope.resources.scim.AsyncScimGroupsResource.delete",
    "نيتسكوب_ريساورسيس_سيم_اسينك_سيم_جراوبس_ريساورك_جلب": "netskope.resources.scim.AsyncScimGroupsResource.get",
    "نيتسكوب_ريساورسيس_سيم_اسينك_سيم_جراوبس_ريساورك_حدّث": "netskope.resources.scim.AsyncScimGroupsResource.update",
    "نيتسكوب_ريساورسيس_سيم_اسينك_سيم_جراوبس_ريساورك_قائمة": "netskope.resources.scim.AsyncScimGroupsResource.list",
    "نيتسكوب_ريساورسيس_سيم_اسينك_سيم_ريساورك": "netskope.resources.scim.AsyncScimResource",
    "نيتسكوب_ريساورسيس_سيم_اسينك_سيم_ريساورك_جراوبس": "netskope.resources.scim.AsyncScimResource.groups",
    "نيتسكوب_ريساورسيس_سيم_اسينك_سيم_ريساورك_وسيرس": "netskope.resources.scim.AsyncScimResource.users",
    "نيتسكوب_ريساورسيس_سيم_اسينك_سيم_وسيرس_ريساورك": "netskope.resources.scim.AsyncScimUsersResource",
    "نيتسكوب_ريساورسيس_سيم_اسينك_سيم_وسيرس_ريساورك_إنشاء": "netskope.resources.scim.AsyncScimUsersResource.create",
    "نيتسكوب_ريساورسيس_سيم_اسينك_سيم_وسيرس_ريساورك_احذف": "netskope.resources.scim.AsyncScimUsersResource.delete",
    "نيتسكوب_ريساورسيس_سيم_اسينك_سيم_وسيرس_ريساورك_جلب": "netskope.resources.scim.AsyncScimUsersResource.get",
    "نيتسكوب_ريساورسيس_سيم_اسينك_سيم_وسيرس_ريساورك_حدّث": "netskope.resources.scim.AsyncScimUsersResource.update",
    "نيتسكوب_ريساورسيس_سيم_اسينك_سيم_وسيرس_ريساورك_قائمة": "netskope.resources.scim.AsyncScimUsersResource.list",
    "نيتسكوب_ريساورسيس_سيم_سيم_جراوبس_ريساورك": "netskope.resources.scim.ScimGroupsResource",
    "نيتسكوب_ريساورسيس_سيم_سيم_جراوبس_ريساورك_إنشاء": "netskope.resources.scim.ScimGroupsResource.create",
    "نيتسكوب_ريساورسيس_سيم_سيم_جراوبس_ريساورك_احذف": "netskope.resources.scim.ScimGroupsResource.delete",
    "نيتسكوب_ريساورسيس_سيم_سيم_جراوبس_ريساورك_جلب": "netskope.resources.scim.ScimGroupsResource.get",
    "نيتسكوب_ريساورسيس_سيم_سيم_جراوبس_ريساورك_حدّث": "netskope.resources.scim.ScimGroupsResource.update",
    "نيتسكوب_ريساورسيس_سيم_سيم_جراوبس_ريساورك_قائمة": "netskope.resources.scim.ScimGroupsResource.list",
    "نيتسكوب_ريساورسيس_سيم_سيم_ريساورك": "netskope.resources.scim.ScimResource",
    "نيتسكوب_ريساورسيس_سيم_سيم_ريساورك_جراوبس": "netskope.resources.scim.ScimResource.groups",
    "نيتسكوب_ريساورسيس_سيم_سيم_ريساورك_وسيرس": "netskope.resources.scim.ScimResource.users",
    "نيتسكوب_ريساورسيس_سيم_سيم_وسيرس_ريساورك": "netskope.resources.scim.ScimUsersResource",
    "نيتسكوب_ريساورسيس_سيم_سيم_وسيرس_ريساورك_إنشاء": "netskope.resources.scim.ScimUsersResource.create",
    "نيتسكوب_ريساورسيس_سيم_سيم_وسيرس_ريساورك_احذف": "netskope.resources.scim.ScimUsersResource.delete",
    "نيتسكوب_ريساورسيس_سيم_سيم_وسيرس_ريساورك_جلب": "netskope.resources.scim.ScimUsersResource.get",
    "نيتسكوب_ريساورسيس_سيم_سيم_وسيرس_ريساورك_حدّث": "netskope.resources.scim.ScimUsersResource.update",
    "نيتسكوب_ريساورسيس_سيم_سيم_وسيرس_ريساورك_قائمة": "netskope.resources.scim.ScimUsersResource.list",
    "نيتسكوب_ريساورسيس_ورل_ليستس_اسينك_ورل_ليستس_ريساورك": "netskope.resources.url_lists.AsyncUrlListsResource",
    "نيتسكوب_ريساورسيس_ورل_ليستس_اسينك_ورل_ليستس_ريساورك_إنشاء": "netskope.resources.url_lists.AsyncUrlListsResource.create",
    "نيتسكوب_ريساورسيس_ورل_ليستس_اسينك_ورل_ليستس_ريساورك_احذف": "netskope.resources.url_lists.AsyncUrlListsResource.delete",
    "نيتسكوب_ريساورسيس_ورل_ليستس_اسينك_ورل_ليستس_ريساورك_جلب": "netskope.resources.url_lists.AsyncUrlListsResource.get",
    "نيتسكوب_ريساورسيس_ورل_ليستس_اسينك_ورل_ليستس_ريساورك_حدّث": "netskope.resources.url_lists.AsyncUrlListsResource.update",
    "نيتسكوب_ريساورسيس_ورل_ليستس_اسينك_ورل_ليستس_ريساورك_ديبلوي": "netskope.resources.url_lists.AsyncUrlListsResource.deploy",
    "نيتسكوب_ريساورسيس_ورل_ليستس_اسينك_ورل_ليستس_ريساورك_قائمة": "netskope.resources.url_lists.AsyncUrlListsResource.list",
    "نيتسكوب_ريساورسيس_ورل_ليستس_ورل_ليستس_ريساورك": "netskope.resources.url_lists.UrlListsResource",
    "نيتسكوب_ريساورسيس_ورل_ليستس_ورل_ليستس_ريساورك_إنشاء": "netskope.resources.url_lists.UrlListsResource.create",
    "نيتسكوب_ريساورسيس_ورل_ليستس_ورل_ليستس_ريساورك_احذف": "netskope.resources.url_lists.UrlListsResource.delete",
    "نيتسكوب_ريساورسيس_ورل_ليستس_ورل_ليستس_ريساورك_جلب": "netskope.resources.url_lists.UrlListsResource.get",
    "نيتسكوب_ريساورسيس_ورل_ليستس_ورل_ليستس_ريساورك_حدّث": "netskope.resources.url_lists.UrlListsResource.update",
    "نيتسكوب_ريساورسيس_ورل_ليستس_ورل_ليستس_ريساورك_ديبلوي": "netskope.resources.url_lists.UrlListsResource.deploy",
    "نيتسكوب_ريساورسيس_ورل_ليستس_ورل_ليستس_ريساورك_قائمة": "netskope.resources.url_lists.UrlListsResource.list",
    "نيتسكوب_ريساورسيس_يفينتس_اسينك_يفينتس_ريساورك": "netskope.resources.events.AsyncEventsResource",
    "نيتسكوب_ريساورسيس_يفينتس_اسينك_يفينتس_ريساورك_قائمة": "netskope.resources.events.AsyncEventsResource.list",
    "نيتسكوب_ريساورسيس_يفينتس_يفينتس_ريساورك": "netskope.resources.events.EventsResource",
    "نيتسكوب_ريساورسيس_يفينتس_يفينتس_ريساورك_قائمة": "netskope.resources.events.EventsResource.list",
    "نيتسكوب_ريساورسيس_ينسيدينتس_اسينك_ينسيدينتس_ريساورك": "netskope.resources.incidents.AsyncIncidentsResource",
    "نيتسكوب_ريساورسيس_ينسيدينتس_اسينك_ينسيدينتس_ريساورك_جلب_انوماليس": "netskope.resources.incidents.AsyncIncidentsResource.get_anomalies",
    "نيتسكوب_ريساورسيس_ينسيدينتس_اسينك_ينسيدينتس_ريساورك_جلب_فورينسيكس": "netskope.resources.incidents.AsyncIncidentsResource.get_forensics",
    "نيتسكوب_ريساورسيس_ينسيدينتس_اسينك_ينسيدينتس_ريساورك_جلب_وسي": "netskope.resources.incidents.AsyncIncidentsResource.get_uci",
    "نيتسكوب_ريساورسيس_ينسيدينتس_اسينك_ينسيدينتس_ريساورك_حدّث": "netskope.resources.incidents.AsyncIncidentsResource.update",
    "نيتسكوب_ريساورسيس_ينسيدينتس_اسينك_ينسيدينتس_ريساورك_قائمة": "netskope.resources.incidents.AsyncIncidentsResource.list",
    "نيتسكوب_ريساورسيس_ينسيدينتس_ينسيدينتس_ريساورك": "netskope.resources.incidents.IncidentsResource",
    "نيتسكوب_ريساورسيس_ينسيدينتس_ينسيدينتس_ريساورك_جلب_انوماليس": "netskope.resources.incidents.IncidentsResource.get_anomalies",
    "نيتسكوب_ريساورسيس_ينسيدينتس_ينسيدينتس_ريساورك_جلب_فورينسيكس": "netskope.resources.incidents.IncidentsResource.get_forensics",
    "نيتسكوب_ريساورسيس_ينسيدينتس_ينسيدينتس_ريساورك_جلب_وسي": "netskope.resources.incidents.IncidentsResource.get_uci",
    "نيتسكوب_ريساورسيس_ينسيدينتس_ينسيدينتس_ريساورك_حدّث": "netskope.resources.incidents.IncidentsResource.update",
    "نيتسكوب_ريساورسيس_ينسيدينتس_ينسيدينتس_ريساورك_قائمة": "netskope.resources.incidents.IncidentsResource.list",
    "نيتسكوب_موديلس_اليرتس_اليرت": "netskope.models.alerts.Alert",
    "نيتسكوب_موديلس_اليرتس_اليرت_سيفيريتي": "netskope.models.alerts.AlertSeverity",
    "نيتسكوب_موديلس_اليرتس_اليرت_نوع": "netskope.models.alerts.AlertType",
    "نيتسكوب_موديلس_بريفات_ابس_بريفات_اب": "netskope.models.private_apps.PrivateApp",
    "نيتسكوب_موديلس_بريفات_ابس_بريفات_اب_بروتوكول": "netskope.models.private_apps.PrivateAppProtocol",
    "نيتسكوب_موديلس_بوبليشيرس_بوبليشير": "netskope.models.publishers.Publisher",
    "نيتسكوب_موديلس_بوبليشيرس_بوبليشير_ستاتوس": "netskope.models.publishers.PublisherStatus",
    "نيتسكوب_موديلس_ستيرينج_ستيرينج_إعداد": "netskope.models.steering.SteeringConfig",
    "نيتسكوب_موديلس_سيم_سيم_جمّع": "netskope.models.scim.ScimGroup",
    "نيتسكوب_موديلس_سيم_سيم_جمّع_ميمبير": "netskope.models.scim.ScimGroupMember",
    "نيتسكوب_موديلس_سيم_سيم_وسير": "netskope.models.scim.ScimUser",
    "نيتسكوب_موديلس_سيم_سيم_يميل": "netskope.models.scim.ScimEmail",
    "نيتسكوب_موديلس_كومون_باجيناتيد_ريسبونس": "netskope.models.common.PaginatedResponse",
    "نيتسكوب_موديلس_كومون_تيميستامب_ميكسين": "netskope.models.common.TimestampMixin",
    "نيتسكوب_موديلس_كومون_نيتسكوب_موديل": "netskope.models.common.NetskopeModel",
    "نيتسكوب_موديلس_ورل_ليستس_ورل_قائمة": "netskope.models.url_lists.UrlList",
    "نيتسكوب_موديلس_ورل_ليستس_ورل_قائمة_نوع": "netskope.models.url_lists.UrlListType",
    "نيتسكوب_موديلس_يفينتس_اوديت_يفينت": "netskope.models.events.AuditEvent",
    "نيتسكوب_موديلس_يفينتس_باج_يفينت": "netskope.models.events.PageEvent",
    "نيتسكوب_موديلس_يفينتس_نيتورك_يفينت": "netskope.models.events.NetworkEvent",
    "نيتسكوب_موديلس_يفينتس_يفينت": "netskope.models.events.Event",
    "نيتسكوب_موديلس_يفينتس_يفينت_نوع": "netskope.models.events.EventType",
    "نيتسكوب_موديلس_ينسيدينتس_انومالي": "netskope.models.incidents.Anomaly",
    "نيتسكوب_موديلس_ينسيدينتس_وسير_كونفيدينك_فهرس": "netskope.models.incidents.UserConfidenceIndex",
    "نيتسكوب_موديلس_ينسيدينتس_ينسيدينت": "netskope.models.incidents.Incident",
    "نيتسكوب_موديلس_ينسيدينتس_ينسيدينت_ستاتوس": "netskope.models.incidents.IncidentStatus",
    "نيتسكوب_موديلس_ينفراستروكتور_IP_سيك_تونيل": "netskope.models.infrastructure.IPSecTunnel",
    "نيتسكوب_موديلس_ينفراستروكتور_اسحب": "netskope.models.infrastructure.Pop",
    "نيتسكوب_موديلس_ينفراستروكتور_بوبليشير_وبجراد_بروفيل": "netskope.models.infrastructure.PublisherUpgradeProfile",
    "نيتسكوب_موديلس_ينفراستروكتور_لوكال_بروكير": "netskope.models.infrastructure.LocalBroker",
    "نيتسكوب_يكسيبتيونس_API_خطأ": "netskope.exceptions.APIError",
    "نيتسكوب_يكسيبتيونس_اوثينتيكاتيون_خطأ": "netskope.exceptions.AuthenticationError",
    "نيتسكوب_يكسيبتيونس_ريس_فور_ستاتوس": "netskope.exceptions.raise_for_status",
    "نيتسكوب_يكسيبتيونس_سيرفير_خطأ": "netskope.exceptions.ServerError",
    "نيتسكوب_يكسيبتيونس_فاليداتيون_خطأ": "netskope.exceptions.ValidationError",
    "نيتسكوب_يكسيبتيونس_فوربيدين_خطأ": "netskope.exceptions.ForbiddenError",
    "نيتسكوب_يكسيبتيونس_كونفليكت_خطأ": "netskope.exceptions.ConflictError",
    "نيتسكوب_يكسيبتيونس_كونيكتيون_خطأ": "netskope.exceptions.ConnectionError",
    "نيتسكوب_يكسيبتيونس_معدل_حد_خطأ": "netskope.exceptions.RateLimitError",
    "نيتسكوب_يكسيبتيونس_مهلة_خطأ": "netskope.exceptions.TimeoutError",
    "نيتسكوب_يكسيبتيونس_نوت_فاوند_خطأ": "netskope.exceptions.NotFoundError",
    "نيتسكوب_يكسيبتيونس_نيتسكوب_خطأ": "netskope.exceptions.NetskopeError",
}

NETSKOPE_PY_SDK_CONSTS = {
    "نيتسكوب_موديلس_اليرتس_اليرت_سيفيريتي_HIGH": "netskope.models.alerts.AlertSeverity.HIGH",
    "نيتسكوب_موديلس_اليرتس_اليرت_سيفيريتي_LOW": "netskope.models.alerts.AlertSeverity.LOW",
    "نيتسكوب_موديلس_اليرتس_اليرت_سيفيريتي_كريتيكال": "netskope.models.alerts.AlertSeverity.CRITICAL",
    "نيتسكوب_موديلس_اليرتس_اليرت_سيفيريتي_ميديوم": "netskope.models.alerts.AlertSeverity.MEDIUM",
    "نيتسكوب_موديلس_اليرتس_اليرت_سيفيريتي_ونكنون": "netskope.models.alerts.AlertSeverity.UNKNOWN",
    "نيتسكوب_موديلس_اليرتس_اليرت_نوع_CTEP": "netskope.models.alerts.AlertType.CTEP",
    "نيتسكوب_موديلس_اليرتس_اليرت_نوع_DLP": "netskope.models.alerts.AlertType.DLP",
    "نيتسكوب_موديلس_اليرتس_اليرت_نوع_LEGAL_HOLD": "netskope.models.alerts.AlertType.LEGAL_HOLD",
    "نيتسكوب_موديلس_اليرتس_اليرت_نوع_UBA": "netskope.models.alerts.AlertType.UBA",
    "نيتسكوب_موديلس_اليرتس_اليرت_نوع_انومالي": "netskope.models.alerts.AlertType.ANOMALY",
    "نيتسكوب_موديلس_اليرتس_اليرت_نوع_بوليسي": "netskope.models.alerts.AlertType.POLICY",
    "نيتسكوب_موديلس_اليرتس_اليرت_نوع_ريميدياتيون": "netskope.models.alerts.AlertType.REMEDIATION",
    "نيتسكوب_موديلس_اليرتس_اليرت_نوع_سيكوريتي_اسيسمينت": "netskope.models.alerts.AlertType.SECURITY_ASSESSMENT",
    "نيتسكوب_موديلس_اليرتس_اليرت_نوع_كوارانتين": "netskope.models.alerts.AlertType.QUARANTINE",
    "نيتسكوب_موديلس_اليرتس_اليرت_نوع_كومبروميسيد_كريدينتيال": "netskope.models.alerts.AlertType.COMPROMISED_CREDENTIAL",
    "نيتسكوب_موديلس_اليرتس_اليرت_نوع_مالسيت": "netskope.models.alerts.AlertType.MALSITE",
    "نيتسكوب_موديلس_اليرتس_اليرت_نوع_مالوار": "netskope.models.alerts.AlertType.MALWARE",
    "نيتسكوب_موديلس_اليرتس_اليرت_نوع_واتشليست": "netskope.models.alerts.AlertType.WATCHLIST",
    "نيتسكوب_موديلس_بريفات_ابس_بريفات_اب_بروتوكول_TCP": "netskope.models.private_apps.PrivateAppProtocol.TCP",
    "نيتسكوب_موديلس_بريفات_ابس_بريفات_اب_بروتوكول_TCP_UDP": "netskope.models.private_apps.PrivateAppProtocol.TCP_UDP",
    "نيتسكوب_موديلس_بريفات_ابس_بريفات_اب_بروتوكول_UDP": "netskope.models.private_apps.PrivateAppProtocol.UDP",
    "نيتسكوب_موديلس_بوبليشيرس_بوبليشير_ستاتوس_NOT_كونيكتيد": "netskope.models.publishers.PublisherStatus.NOT_CONNECTED",
    "نيتسكوب_موديلس_بوبليشيرس_بوبليشير_ستاتوس_كونيكتيد": "netskope.models.publishers.PublisherStatus.CONNECTED",
    "نيتسكوب_موديلس_ورل_ليستس_ورل_قائمة_نوع_EXACT": "netskope.models.url_lists.UrlListType.EXACT",
    "نيتسكوب_موديلس_ورل_ليستس_ورل_قائمة_نوع_REGEX": "netskope.models.url_lists.UrlListType.REGEX",
    "نيتسكوب_موديلس_يفينتس_يفينت_نوع_ALERT": "netskope.models.events.EventType.ALERT",
    "نيتسكوب_موديلس_يفينتس_يفينت_نوع_AUDIT": "netskope.models.events.EventType.AUDIT",
    "نيتسكوب_موديلس_يفينتس_يفينت_نوع_PAGE": "netskope.models.events.EventType.PAGE",
    "نيتسكوب_موديلس_يفينتس_يفينت_نوع_ابليكاتيون": "netskope.models.events.EventType.APPLICATION",
    "نيتسكوب_موديلس_يفينتس_يفينت_نوع_ترانساكتيون": "netskope.models.events.EventType.TRANSACTION",
    "نيتسكوب_موديلس_يفينتس_يفينت_نوع_كلينت_ستاتوس": "netskope.models.events.EventType.CLIENT_STATUS",
    "نيتسكوب_موديلس_يفينتس_يفينت_نوع_نيتورك": "netskope.models.events.EventType.NETWORK",
    "نيتسكوب_موديلس_يفينتس_يفينت_نوع_يندبوينت_DLP": "netskope.models.events.EventType.ENDPOINT_DLP",
    "نيتسكوب_موديلس_يفينتس_يفينت_نوع_ينسيدينت": "netskope.models.events.EventType.INCIDENT",
    "نيتسكوب_موديلس_يفينتس_يفينت_نوع_ينفراستروكتور": "netskope.models.events.EventType.INFRASTRUCTURE",
    "نيتسكوب_موديلس_ينسيدينتس_ينسيدينت_ستاتوس_IN_بروجريس": "netskope.models.incidents.IncidentStatus.IN_PROGRESS",
    "نيتسكوب_موديلس_ينسيدينتس_ينسيدينت_ستاتوس_OPEN": "netskope.models.incidents.IncidentStatus.OPEN",
    "نيتسكوب_موديلس_ينسيدينتس_ينسيدينت_ستاتوس_كلوسيد": "netskope.models.incidents.IncidentStatus.CLOSED",
}

IMPORT_MODULES = ['netskope', 'netskope.exceptions', 'netskope.models.alerts', 'netskope.models.common', 'netskope.models.events', 'netskope.models.incidents', 'netskope.models.infrastructure', 'netskope.models.private_apps', 'netskope.models.publishers', 'netskope.models.scim', 'netskope.models.steering', 'netskope.models.url_lists', 'netskope.resources.alerts', 'netskope.resources.events', 'netskope.resources.incidents', 'netskope.resources.private_apps', 'netskope.resources.publishers', 'netskope.resources.scim', 'netskope.resources.steering', 'netskope.resources.url_lists']
IMPORT_CHECK = r"(?<![\w.])(?:netskope)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NETSKOPE_PY_SDK_HELP = [
    "# netskope_py_sdk - مكتبة netskope للغة APL",
]

_NETSKOPE_PY_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _netskope_py_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NETSKOPE_PY_SDK_CONSTS:
        return NETSKOPE_PY_SDK_CONSTS[word]
    if word in NETSKOPE_PY_SDK_FUNCS:
        return NETSKOPE_PY_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NETSKOPE_PY_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NETSKOPE_PY_SDK_TOKEN.sub(_netskope_py_sdk_replace, text)
