# gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView runtime API

- Module: gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:47Z
- Symbols: 87
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "CLANS", 
    "CLANS_ALIASES", 
    "ClanProfileTableStatisticsView", 
    "ClanProfileTableStatisticsViewMeta", 
    "IWebController", 
    "LOG_ERROR", 
    "SortableDAAPIDataProvider", 
    "_ClanProfileProvinceDataProvider", 
    "_SORT_IDS", 
    "_ms", 
    "_packColumn", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "formatField", 
    "formatters", 
    "getI18ArenaById", 
    "icons", 
    "int2roman", 
    "isValueAvailable", 
    "makeTooltip", 
    "sortByFields", 
    "text_styles", 
    "time_utils"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 514, 
  "attribute_names": [
    "CLANINVITESWINDOW_DATAUPDATED", 
    "CLANINVITESWINDOW_DUMMY_NOACTUALREQUESTS_LINK", 
    "CLANINVITESWINDOW_DUMMY_NOACTUALREQUESTS_TEXT", 
    "CLANINVITESWINDOW_DUMMY_NOACTUALREQUESTS_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOEXPIREDREQUESTS_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITESACTUAL_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITESEXPIRED_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITESPROCESSED_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITES_INVITE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITES_TEXT", 
    "CLANINVITESWINDOW_DUMMY_NOINVITES_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOPROCESSEDREQUESTS_TITLE", 
    "CLANINVITESWINDOW_DUMMY_SERVERERROR_TEXT", 
    "CLANINVITESWINDOW_DUMMY_SERVERERROR_TITLE", 
    "CLANINVITESWINDOW_FILTERS_ACTUAL", 
    "CLANINVITESWINDOW_FILTERS_ALL", 
    "CLANINVITESWINDOW_FILTERS_EXPIRED", 
    "CLANINVITESWINDOW_FILTERS_HASANSWER", 
    "CLANINVITESWINDOW_FILTERS_PROCESSED", 
    "CLANINVITESWINDOW_HEADER_FREEPLACESINCLAN", 
    "CLANINVITESWINDOW_HEADER_INVITEINCLAN", 
    "CLANINVITESWINDOW_HEADER_TOOLTIPS_INFO", 
    "CLANINVITESWINDOW_HEADER_TOOLTIPS_NOPLACES", 
    "CLANINVITESWINDOW_HEADER_TOOLTIPS_RECRUITEMENTSTOPPED", 
    "CLANINVITESWINDOW_STATUS_ACCEPTED", 
    "CLANINVITESWINDOW_STATUS_DAYSLEFT", 
    "CLANINVITESWINDOW_STATUS_DECLINED", 
    "CLANINVITESWINDOW_STATUS_ERROR", 
    "CLANINVITESWINDOW_STATUS_EXPIRED", 
    "CLANINVITESWINDOW_STATUS_HOURSLEFT", 
    "CLANINVITESWINDOW_STATUS_MINUTESLEFT", 
    "CLANINVITESWINDOW_STATUS_SENT", 
    "CLANINVITESWINDOW_TABINVITES", 
    "CLANINVITESWINDOW_TABLE_ACTIONS", 
    "CLANINVITESWINDOW_TABLE_INVITEBUTTON", 
    "CLANINVITESWINDOW_TABLE_SENT", 
    "CLANINVITESWINDOW_TABLE_SHOWMORE", 
    "CLANINVITESWINDOW_TABLE_STATUS", 
    "CLANINVITESWINDOW_TABLE_USERNAME", 
    "CLANINVITESWINDOW_TABREQUESTS", 
    "CLANINVITESWINDOW_TITLE", 
    "CLANINVITESWINDOW_TOOLTIPS_HEADER_INVITEBUTTON", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_BYUSER", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_INVITEACCEPTED", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_INVITEDECLINED", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_INVITESENT", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_SENDER", 
    "CLANINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_DISABLED", 
    "CLANINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_ENABLED", 
    "CLANINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_ENABLEDTRYTOREFRESH", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_BYUSER", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_REQUESTACCEPTED", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_REQUESTDECLINED", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_REQUESTEXPIRED", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_REQUESTSENT", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_CANTACCEPTREQUESTDUETOCD_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_CANTACCEPTREQUEST_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_CANTSENDINVITE_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_INVITEBUTTON", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_PERSONALRATING", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_PERSONALRATING_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_PERSONALRATING_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_SENT", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_SENT_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_SENT_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_STATUS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_STATUS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_STATUS_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_USERNAME", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_USERNAME_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_USERNAME_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_WINS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_WINS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_WINS_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_ACTIONS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_ACTIONS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_ACTIONS_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_AWGEXP", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_AWGEXP_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_AWGEXP_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_BATTLESCOUNT", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_BATTLESCOUNT_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_BATTLESCOUNT_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_MESSAGE", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_MESSAGE_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_MESSAGE_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_PERSONALRATING", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_PERSONALRATING_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_PERSONALRATING_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_STATUS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_STATUS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_STATUS_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_USERNAME", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_USERNAME_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_USERNAME_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_WINS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_WINS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_WINS_HEADER", 
    "CLANINVITE_NOTIFICATION_USERNAMEERROR", 
    "CLANLANDING_NOTIFICATION_ARCHIVED", 
    "CLANLANDING_NOTIFICATION_COMMONERROR", 
    "CLANLANDING_NOTIFICATION_DELETED", 
    "CLANLANDING_NOTIFICATION_EDITED", 
    "CLANLANDING_NOTIFICATION_LENGTHEXCEEDED", 
    "CLANLANDING_NOTIFICATION_LIMITREACHED", 
    "CLANLANDING_NOTIFICATION_NOPERMISSION", 
    "CLANLANDING_NOTIFICATION_NOTEXIST", 
    "CLANLANDING_NOTIFICATION_RULESVIOLATED", 
    "CLANPERSONALINVITESWINDOW_ACTUALINVITES", 
    "CLANPERSONALINVITESWINDOW_DECLINESELECTED", 
    "CLANPERSONALINVITESWINDOW_HEADERTEXT", 
    "CLANPERSONALINVITESWINDOW_LOADING", 
    "CLANPERSONALINVITESWINDOW_NOINVITES", 
    "CLANPERSONALINVITESWINDOW_SELECTALL", 
    "CLANPERSONALINVITESWINDOW_TABLE_ACTIONS", 
    "CLANPERSONALINVITESWINDOW_TABLE_CLANNAME", 
    "CLANPERSONALINVITESWINDOW_TABLE_STATUS", 
    "CLANPERSONALINVITESWINDOW_TITLE", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_DISABLED", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_ENABLED", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_CANTACCEPTREQUESTDUETOCD_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_CLANNAME", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_CLANNAME_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_CLANNAME_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_RATING", 
    "CLANPERSONALINVITESWI

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.clanprofile_summaryview_blocklbl

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.clanprofile_summaryview_statusmsg

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.globalmapview_statistics10

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.globalmapview_statistics6

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.globalmapview_statistics8

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "CLAN_PERSONAL_INVITES_VIEW_ALIAS", 
    "CLAN_PERSONAL_INVITES_WINDOW_PY", 
    "CLAN_PERSONAL_INVITES_WINDOW_UI", 
    "CLAN_PROFILE_GLOBALMAP_INFO_VIEW_ALIAS", 
    "CLAN_PROFILE_GLOBALMAP_INFO_VIEW_LINKAGE", 
    "CLAN_PROFILE_GLOBALMAP_PROMO_VIEW_ALIAS", 
    "CLAN_PROFILE_GLOBALMAP_PROMO_VIEW_LINKAGE", 
    "CLAN_PROFILE_GLOBALMAP_VIEW_ALIAS", 
    "CLAN_PROFILE_GLOBALMAP_VIEW_LINKAGE", 
    "CLAN_PROFILE_INVITES_VIEW_ALIAS", 
    "CLAN_PROFILE_INVITES_VIEW_LINKAGE", 
    "CLAN_PROFILE_INVITES_WINDOW_PY", 
    "CLAN_PROFILE_MAIN_WINDOW_PY", 
    "CLAN_PROFILE_MAIN_WINDOW_UI", 
    "CLAN_PROFILE_PERSONNEL_VIEW_ALIAS", 
    "CLAN_PROFILE_PERSONNEL_VIEW_LINKAGE", 
    "CLAN_PROFILE_PROVINCE_RENDERER", 
    "CLAN_PROFILE_REQUESTS_VIEW_ALIAS", 
    "CLAN_PROFILE_REQUESTS_VIEW_LINKAGE", 
    "CLAN_PROFILE_SELF_PROVINCE_RENDERER", 
    "CLAN_PROFILE_SEND_INVITES_WINDOW_PY", 
    "CLAN_PROFILE_STRONGHOLDS_VIEW_ALIAS", 
    "CLAN_PROFILE_STRONGHOLDS_VIEW_LINKAGE", 
    "CLAN_PROFILE_SUMMARY_VIEW_ALIAS", 
    "CLAN_PROFILE_SUMMARY_VIEW_LINKAGE", 
    "CLAN_PROFILE_TABLE_STATISTICS_VIEW_ALIAS", 
    "CLAN_PROFILE_TABLE_STATISTICS_VIEW_LINKAGE", 
    "CLAN_SEARCH_INFO_PY", 
    "CLAN_SEARCH_WINDOW_PY", 
    "INVITE_WINDOW_DUMMY_NO_ACTUAL", 
    "INVITE_WINDOW_DUMMY_NO_EXPIRED", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_ACTUAL", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_ALL", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_EXPIRED", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_PROCESSED", 
    "INVITE_WINDOW_DUMMY_NO_PERSONAL_INVITES", 
    "INVITE_WINDOW_DUMMY_NO_PROCESSED", 
    "INVITE_WINDOW_DUMMY_SERVER_ERROR", 
    "INVITE_WINDOW_FILTER_ACTUAL", 
    "INVITE_WINDOW_FILTER_ALL", 
    "INVITE_WINDOW_FILTER_EXPIRED", 
    "INVITE_WINDOW_FILTER_PROCESSED", 
    "INVITE_WINDOW_INVITES_FILTERS", 
    "INVITE_WINDOW_REQUESTS_FILTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_dispose", 
    "_prepareHeaders", 
    "clanCtrl", 
    "setProxy"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ClanProfileTableStatisticsViewMeta.ClanProfileTableStatisticsViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView._prepareHeaders

- Kind: method
- Signature: (self, showTreasury, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView.setProxy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_getDPS", 
    "as_setAdditionalTextS", 
    "as_setDataS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta.as_getDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta.as_setAdditionalTextS

- Kind: method
- Signature: (self, visible, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getSelectedIdxHandler", 
    "pyGetSelectedIdx", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "pySortOn", 
    "sortOnHandler", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.getSelectedIdxHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.pyRequestItemAt

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.pyRequestItemRange

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.pySortOn

- Kind: method
- Signature: (self, fields, order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.sortOnHandler

- Kind: method
- Signature: (self, fieldName, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.sortedCollection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_ClanProfileProvinceDataProvider__getDays", 
    "_ClanProfileProvinceDataProvider__getFront", 
    "_ClanProfileProvinceDataProvider__getIncome", 
    "_ClanProfileProvinceDataProvider__getMap", 
    "_ClanProfileProvinceDataProvider__getPrimeTime", 
    "_ClanProfileProvinceDataProvider__getProvinceName", 
    "_ClanProfileProvinceDataProvider__isRobbed", 
    "_ClanProfileProvinceDataProvider__sortingMethod", 
    "_makeVO", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "getCommonRevenue", 
    "getSelectedIdx", 
    "getVO", 
    "pyGetSelectedIdx", 
    "pySortOn", 
    "rebuildList", 
    "refreshItem", 
    "setSelectedID", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getDays

- Kind: method
- Signature: (self, province)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getFront

- Kind: method
- Signature: (self, province)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getIncome

- Kind: method
- Signature: (self, province)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getMap

- Kind: method
- Signature: (self, province)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getPrimeTime

- Kind: method
- Signature: (self, province)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getProvinceName

- Kind: method
- Signature: (self, province)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__isRobbed

- Kind: method
- Signature: (self, province)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__sortingMethod

- Kind: method
- Signature: (self, item, field)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._makeVO

- Kind: method
- Signature: (self, province)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.buildList

- Kind: method
- Signature: (self, provinces)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.getCommonRevenue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.getSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.getVO

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.pySortOn

- Kind: method
- Signature: (self, fields, order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.rebuildList

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.refreshItem

- Kind: method
- Signature: (self, cache, clanDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.setSelectedID

- Kind: method
- Signature: (self, clanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.sortedCollection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._SORT_IDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DAYS", 
    "FRONT", 
    "INCOME", 
    "MAP", 
    "PRIMETIME", 
    "PROVINCE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._packColumn

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.formatField

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.getI18ArenaById

- Kind: function
- Signature: (arenaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.isValueAvailable

- Kind: function
- Signature: (getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.sortByFields

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.clanprofile_summaryview_blocklbl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.clanprofile_summaryview_statusmsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.globalmapview_statistics10 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.globalmapview_statistics6 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.globalmapview_statistics8 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta.as_getDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta.as_setAdditionalTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView._prepareHeaders (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView.setProxy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView — INHERITS → gui.Scaleform.daapi.view.meta.ClanProfileTableStatisticsViewMeta.ClanProfileTableStatisticsViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.addListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.changeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getAccountProfile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getClanCommonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getClanDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getWebRequester (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.isLoggedOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.login (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.onStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.removeListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.requestUsers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.resyncLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getDays (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getFront (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getIncome (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getPrimeTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getProvinceName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__isRobbed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__sortingMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.getCommonRevenue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.refreshItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._SORT_IDS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView — IMPORTS → gui.clans.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:47Z | runtime_introspection | Read-only REPL inventory: 87 symbols and 82 relationships.
