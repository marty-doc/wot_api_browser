# gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow runtime API

- Module: gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:44Z
- Symbols: 249
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "CLANS", 
    "CLANS_ALIASES", 
    "CLAN_INVITE_STATES", 
    "ClanApplicationsCtx", 
    "ClanEmblemsHelper", 
    "ClanInvitesCtx", 
    "ClanInvitesPaginator", 
    "ClanInvitesWindow", 
    "ClanInvitesWindowMeta", 
    "ClanListener", 
    "CoolDownEvent", 
    "CooldownHelper", 
    "IWebController", 
    "LOG_DEBUG", 
    "R", 
    "RES_ICONS", 
    "WebRequestDataType", 
    "_PaginatorsController", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "formatField", 
    "formatters", 
    "gui", 
    "i18n", 
    "makeTooltip", 
    "partial", 
    "showClanSendInviteWindow", 
    "text_styles", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.clanprofile_summaryview_blocklbl

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.clanprofile_summaryview_statusmsg

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.globalmapview_statistics10

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.globalmapview_statistics6

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.globalmapview_statistics8

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS_ALIASES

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLAN_INVITE_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ACCEPTED", 
    "ACTIVE", 
    "ALL", 
    "DECLINED", 
    "DECLINED_RESENT", 
    "DELETED", 
    "ERROR", 
    "EXPIRED", 
    "EXPIRED_RESENT", 
    "PROCESSED", 
    "isActive"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLAN_INVITE_STATES.isActive

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLAN_INVITE_STATES"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getClanDbID", 
    "getDataObj", 
    "getRequestType", 
    "getStatuses", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.PaginatorCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.getStatuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_ClanEmblemsHelper__default", 
    "_ClanEmblemsHelper__makeRequest", 
    "getDefaultClanEmblem", 
    "onClanEmblem128x128Received", 
    "onClanEmblem16x16Received", 
    "onClanEmblem256x256Received", 
    "onClanEmblem32x32Received", 
    "onClanEmblem64x64Received", 
    "requestClanEmblem128x128", 
    "requestClanEmblem16x16", 
    "requestClanEmblem256x256", 
    "requestClanEmblem32x32", 
    "requestClanEmblem64x64"
  ], 
  "bases": [
    "gui.shared.image_helper.ImageHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper._ClanEmblemsHelper__makeRequest

- Kind: method
- Signature: (self, clanDbID, size, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.getDefaultClanEmblem

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem128x128Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem16x16Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem256x256Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem32x32Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem64x64Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem128x128

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem16x16

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem256x256

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem32x32

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem64x64

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getClanDbID", 
    "getDataObj", 
    "getRequestType", 
    "getStatuses", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.PaginatorCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.getStatuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_ClanInvitesPaginator__checkUserName", 
    "_ClanInvitesPaginator__getSlice", 
    "_ClanInvitesPaginator__rebuildMapping", 
    "_ClanInvitesPaginator__requestInvites", 
    "_ClanInvitesPaginator__sendRequest", 
    "_ClanInvitesPaginator__updateInvite", 
    "_request", 
    "accept", 
    "canMoveLeft", 
    "canMoveRight", 
    "decline", 
    "getInviteByDbID", 
    "getLastResult", 
    "getLastSort", 
    "getLastStatus", 
    "getStatuses", 
    "getTotalCount", 
    "getUserName", 
    "isInProgress", 
    "isSynced", 
    "markAsUnSynced", 
    "onUserNamesReceived", 
    "refresh", 
    "resend", 
    "setStatuses", 
    "sort"
  ], 
  "bases": [
    "gui.shared.utils.ListPaginator.ListPaginator", 
    "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__checkUserName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__getSlice

- Kind: method
- Signature: (self, offset, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__rebuildMapping

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__requestInvites

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__sendRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__updateInvite

- Kind: method
- Signature: (self, inviteWrapper, statusData, sender, senderName, changerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.accept

- Kind: method
- Signature: (self, inviteDbId, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.canMoveLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.canMoveRight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.decline

- Kind: method
- Signature: (self, inviteDbId, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getInviteByDbID

- Kind: method
- Signature: (self, inviteDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getLastResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getLastSort

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getLastStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getStatuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getUserName

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.isInProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.markAsUnSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.onUserNamesReceived

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.refresh

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.resend

- Kind: method
- Signature: (self, inviteDbId, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.setStatuses

- Kind: method
- Signature: (self, statuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.sort

- Kind: method
- Signature: (self, sort)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ClanInvitesWindow__coolDownRequests", 
    "_ClanInvitesWindow__updateTabsState", 
    "_dispose", 
    "_onCooldownHandle", 
    "_onPaginatorListChanged", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_updateClanEmblem", 
    "_updateClanInfo", 
    "_updateHeaderState", 
    "clanInfo", 
    "clanProfile", 
    "formatInvitesCount", 
    "onAccountClanProfileChanged", 
    "onClanEmblem128x128Received", 
    "onClanEnableChanged", 
    "onClanInfoReceived", 
    "onInvitesButtonClick", 
    "onWindowClose", 
    "paginatorsController", 
    "resyncClanInfo", 
    "showWaiting"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ClanInvitesWindowMeta.ClanInvitesWindowMeta", 
    "gui.clans.clan_helpers.ClanListener", 
    "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._ClanInvitesWindow__updateTabsState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._onCooldownHandle

- Kind: method
- Signature: (self, isInCooldown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._onPaginatorListChanged

- Kind: method
- Signature: (self, alias, f, selectedID, isFullUpdate, isReqInCoolDown, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._updateClanEmblem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._updateClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._updateHeaderState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.clanInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.clanProfile

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.formatInvitesCount

- Kind: method
- Signature: (self, paginator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onAccountClanProfileChanged

- Kind: method
- Signature: (self, profile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onClanEmblem128x128Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onClanEnableChanged

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onClanInfoReceived

- Kind: method
- Signature: (self, clanDbID, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onInvitesButtonClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.paginatorsController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.resyncClanInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.showWaiting

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_setClanEmblemS", 
    "as_setClanInfoS", 
    "as_setControlsEnabledS", 
    "as_setDataS", 
    "as_setHeaderStateS", 
    "onInvitesButtonClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setClanEmblemS

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setClanInfoS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setControlsEnabledS

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setHeaderStateS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.onInvitesButtonClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "settingsCore", 
    "startClanListening", 
    "stopClanListening", 
    "webCtrl"
  ], 
  "bases": [
    "gui.clans.interfaces.IClanListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener.startClanListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener.stopClanListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CoolDownEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_ACTION", 
    "BW_CHAT2", 
    "FORTIFICATION", 
    "GLOBAL", 
    "PREBATTLE", 
    "STRONGHOLD", 
    "WGCG", 
    "WGNP", 
    "XMPP"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_cancelCallback", 
    "_checkCooldowns", 
    "_handleSetCoolDown", 
    "_loadCallback", 
    "_onCooldownTimeLeft", 
    "isInCooldown", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._cancelCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._checkCooldowns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._handleSetCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._loadCallback

- Kind: method
- Signature: (self, cooldown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._onCooldownTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper.isInCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.WebRequestDataType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 123, 
  "attribute_names": [
    "ACCEPT_APPLICATION", 
    "ACCEPT_INVITE", 
    "ACCOUNT_APPLICATIONS_COUNT", 
    "ACCOUNT_INVITES", 
    "AGATE_GET_INVENTORY_ENTITLEMENTS_V5", 
    "AGATE_INVENTORY_ENTITLEMENTS", 
    "CLANS_INFO", 
    "CLAN_ACCOUNTS", 
    "CLAN_APPLICATIONS", 
    "CLAN_FAVOURITE_ATTRS", 
    "CLAN_GLOBAL_MAP_STATS", 
    "CLAN_GM_FRONTS", 
    "CLAN_INFO", 
    "CLAN_INVITATIONS_COUNT", 
    "CLAN_INVITES", 
    "CLAN_MEMBERS", 
    "CLAN_MEMBERS_RATING", 
    "CLAN_PROVINCES", 
    "CLAN_RATINGS", 
    "CLAN_SUPPLY_CLAIM_QUESTS_REWARDS", 
    "CLAN_SUPPLY_GET_PROGRESSION_PROGRESS", 
    "CLAN_SUPPLY_GET_PROGRESSION_SETTINGS", 
    "CLAN_SUPPLY_GET_QUESTS", 
    "CLAN_SUPPLY_GET_SETTINGS", 
    "CLAN_SUPPLY_POST_QUESTS", 
    "CLAN_SUPPLY_PURCHASE_PROGRESSION_STAGE", 
    "CRAFTMACHINE_MODULES_INFO", 
    "CREATE_APPLICATIONS", 
    "CREATE_INVITES", 
    "DECLINE_APPLICATION", 
    "DECLINE_INVITE", 
    "DECLINE_INVITES", 
    "DELETE_BEST_FRIEND", 
    "EVENT_BOARDS_GET_EVENTS_DATA", 
    "EVENT_BOARDS_GET_HANGAR_FLAG", 
    "EVENT_BOARDS_GET_LEADERBOARD", 
    "EVENT_BOARDS_GET_MY_EVENT_TOP", 
    "EVENT_BOARDS_GET_MY_LEADERBOARD_POSITION", 
    "EVENT_BOARDS_GET_PLAYER_DATA", 
    "EVENT_BOARDS_GET_PLAYER_PROGRESSION", 
    "EVENT_BOARDS_JOIN_EVENT", 
    "EVENT_BOARDS_LEAVE_EVENT", 
    "FRIEND_LIST", 
    "FRIEND_STATE", 
    "GET_ACCOUNT_APPLICATIONS", 
    "GET_RECOMMENDED_CLANS", 
    "GIFT_SYSTEM_POST_GIFT", 
    "GIFT_SYSTEM_STATE", 
    "HOF_USER_EXCLUDE", 
    "HOF_USER_INFO", 
    "HOF_USER_RESTORE", 
    "INGAME_TOURNAMENT_GET_DATA", 
    "LOGIN", 
    "LOGOUT", 
    "MAPBOX_PROGRESSION", 
    "MAPBOX_SURVEY_COMPLETE", 
    "MAPBOX_SURVEY_URL", 
    "PING", 
    "PLATFORM_FETCH_PRODUCT_LIST", 
    "PLATFORM_GET_USER_SUBSCRIPTIONS", 
    "POST_GATHER_FRIEND_NY_RESOURCES", 
    "PROMO_GET_TEASER", 
    "PROMO_GET_UNREAD", 
    "PROMO_SEND_LOG", 
    "PROMO_TEASER_SHOWN", 
    "PUT_BEST_FRIEND", 
    "RANKED_LEAGUE_POSITION", 
    "RANKED_YEAR_POSITION", 
    "SEARCH_CLANS", 
    "SPA_GET_ACCOUNT_ATTRIBUTE", 
    "STRONGHOLD_ASSIGN", 
    "STRONGHOLD_BATTLE_QUEUE", 
    "STRONGHOLD_CHANGE_OPENED", 
    "STRONGHOLD_EVENT_CLAN_INFO", 
    "STRONGHOLD_EVENT_GET_FROZEN_VEHICLES", 
    "STRONGHOLD_EVENT_SETTINGS", 
    "STRONGHOLD_EVENT_UNFREEZE_VEHICLE", 
    "STRONGHOLD_GIVE_LEADERSHIP", 
    "STRONGHOLD_INFO", 
    "STRONGHOLD_JOIN_BATTLE", 
    "STRONGHOLD_KICK", 
    "STRONGHOLD_LEAVE", 
    "STRONGHOLD_LEAVE_MODE", 
    "STRONGHOLD_MATCHMAKING_INFO", 
    "STRONGHOLD_SEND_INVITE", 
    "STRONGHOLD_SET_EQUIPMENT_COMMANDER", 
    "STRONGHOLD_SET_PLAYER_STATE", 
    "STRONGHOLD_SET_RESERVE", 
    "STRONGHOLD_SET_SLOT_VEHICLES_FILTER", 
    "STRONGHOLD_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "STRONGHOLD_SET_VEHICLE", 
    "STRONGHOLD_SLOT_VEHICLE_FILTERS_UPDATE", 
    "STRONGHOLD_STATISTICS", 
    "STRONGHOLD_STOP_PLAYERS_MATCHING", 
    "STRONGHOLD_TAKE_LEADERSHIP", 
    "STRONGHOLD_UNASSIGN", 
    "STRONGHOLD_UNSET_RESERVE", 
    "STRONGHOLD_UPDATE", 
    "TOURNAMENT_ASSIGN", 
    "TOURNAMENT_BATTLE_QUEUE", 
    "TOURNAMENT_CHANGE_OPENED", 
    "TOURNAMENT_GIVE_LEADERSHIP", 
    "TOURNAMENT_JOIN_BATTLE", 
    "TOURNAMENT_KICK", 
    "TOURNAMENT_LEAVE", 
    "TOURNAMENT_LEAVE_MODE", 
    "TOURNAMENT_MATCHMAKING_INFO", 
    "TOURNAMENT_SEND_INVITE", 
    "TOURNAMENT_SET_PLAYER_STATE", 
    "TOURNAMENT_SET_SLOT_VEHICLES_FILTER", 
    "TOURNAMENT_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "TOURNAMENT_SET_VEHICLE", 
    "TOURNAMENT_SLOT_VEHICLE_FILTERS_UPDATE", 
    "TOURNAMENT_STOP_PLAYERS_MATCHING", 
    "TOURNAMENT_TAKE_LEADERSHIP", 
    "TOURNAMENT_UPDATE", 
    "UI_LOGGING_SESSION", 
    "W2GT_DATA", 
    "WOTLDA_GET_LOADOUTS", 
    "WOT_SHOP_BUY_STOREFRONT_PRODUCT", 
    "WOT_SHOP_GET_STOREFRONT_PRODUCTS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PaginatorsController__addPaginator", 
    "_PaginatorsController__setUpPaginators", 
    "clanCtrl", 
    "getPanginator", 
    "isInProgress", 
    "markPanginatorsAsUnSynced", 
    "removeCallbacks", 
    "resetAllPanginators", 
    "setCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController._PaginatorsController__addPaginator

- Kind: method
- Signature: (self, viewAlias, f, panginator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController._PaginatorsController__setUpPaginators

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.getPanginator

- Kind: method
- Signature: (self, viewAlias, f)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.isInProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.markPanginatorsAsUnSynced

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.removeCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.resetAllPanginators

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.setCallback

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.formatField

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.showClanSendInviteWindow

- Kind: function
- Signature: (clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.clanprofile_summaryview_blocklbl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.clanprofile_summaryview_statusmsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.globalmapview_statistics10 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.globalmapview_statistics6 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.globalmapview_statistics8 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLAN_INVITE_STATES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLAN_INVITE_STATES.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLAN_INVITE_STATES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.getClanDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.getDataObj (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.getStatuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx — INHERITS → gui.wgcg.base.contexts.PaginatorCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper._ClanEmblemsHelper__makeRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.getDefaultClanEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem128x128Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem16x16Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem256x256Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem32x32Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem64x64Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem128x128 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem256x256 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem32x32 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem64x64 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper — INHERITS → gui.shared.image_helper.ImageHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.getClanDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.getDataObj (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.getStatuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx — INHERITS → gui.wgcg.base.contexts.PaginatorCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__checkUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__getSlice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__rebuildMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__requestInvites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__updateInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.accept (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.canMoveLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.canMoveRight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.decline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getInviteByDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getLastResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getLastSort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getLastStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getStatuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getTotalCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.isInProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.isSynced (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.markAsUnSynced (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.onUserNamesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.resend (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.setStatuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.sort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — INHERITS → gui.shared.utils.ListPaginator.ListPaginator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator — INHERITS → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setClanEmblemS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setClanInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setControlsEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setHeaderStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.onInvitesButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._ClanInvitesWindow__updateTabsState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._onCooldownHandle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._onPaginatorListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._updateClanEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._updateClanInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._updateHeaderState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.formatInvitesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onAccountClanProfileChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onClanEmblem128x128Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onClanEnableChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onClanInfoReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onInvitesButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.resyncClanInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.showWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.clanInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.clanProfile (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.paginatorsController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — INHERITS → gui.Scaleform.daapi.view.meta.ClanInvitesWindowMeta.ClanInvitesWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — INHERITS → gui.clans.clan_helpers.ClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow — INHERITS → gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener.startClanListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener.stopClanListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener — INHERITS → gui.clans.interfaces.IClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CoolDownEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._checkCooldowns (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._handleSetCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._loadCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._onCooldownTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper.isInCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.addListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.changeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getAccountProfile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getClanCommonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getClanDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getWebRequester (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.isLoggedOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.login (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.onStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.removeListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.requestUsers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.resyncLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.WebRequestDataType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController._PaginatorsController__addPaginator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController._PaginatorsController__setUpPaginators (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.getPanginator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.isInProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.markPanginatorsAsUnSynced (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.removeCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.resetAllPanginators (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.setCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow — IMPORTS → gui (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow — IMPORTS → gui.clans.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:44Z | runtime_introspection | Read-only REPL inventory: 249 symbols and 251 relationships.
