# gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow runtime API

- Module: gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:46Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CLANS", 
    "CLANS_ALIASES", 
    "ClanListener", 
    "ClanProfileBaseView", 
    "ClanProfileEvent", 
    "ClanProfileMainWindow", 
    "ClanProfileMainWindowMeta", 
    "EVENT_BUS_SCOPE", 
    "ILobbyContext", 
    "R", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "i18n", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS.clanprofile_summaryview_blocklbl

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS.clanprofile_summaryview_statusmsg

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS.globalmapview_statistics10

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS.globalmapview_statistics6

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS.globalmapview_statistics8

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS_ALIASES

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanListener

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanListener.startClanListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanListener"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanListener.stopClanListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanListener"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_dispose", 
    "_getHeaderButtonStateVO", 
    "_hideWaiting", 
    "_initHeaderBtnStates", 
    "_onAppSuccessfullySent", 
    "_populate", 
    "_sendApplication", 
    "_showWaiting", 
    "_updateClanEmblem", 
    "_updateClanInfo", 
    "_updateDummy", 
    "_updateHeaderState", 
    "onAccountWebVitalInfoChanged", 
    "onClanEmblem128x128Received", 
    "onClanEnableChanged", 
    "onClanWebVitalInfoChanged", 
    "onHeaderButtonClick", 
    "setClanDossier"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ClanProfileBaseViewMeta.ClanProfileBaseViewMeta", 
    "gui.shared.view_helpers.emblems.ClanEmblemsHelper", 
    "gui.clans.clan_helpers.ClanListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._getHeaderButtonStateVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._hideWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._initHeaderBtnStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._onAppSuccessfullySent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._sendApplication

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._showWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._updateClanEmblem

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._updateClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._updateDummy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._updateHeaderState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView.onAccountWebVitalInfoChanged

- Kind: method
- Signature: (self, fieldName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView.onClanEmblem128x128Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView.onClanEnableChanged

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView.onClanWebVitalInfoChanged

- Kind: method
- Signature: (self, clanDbID, fieldName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView.onHeaderButtonClick

- Kind: method
- Signature: (self, actionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView.setClanDossier

- Kind: method
- Signature: (self, clanDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CLOSE_CLAN_PROFILE"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ClanProfileMainWindow__closeClanProfileHandler", 
    "_ClanProfileMainWindow__onServerSettingChanged", 
    "_dispose", 
    "_lobbyContext", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_updateData", 
    "getClanDossier", 
    "onClanEnableChanged", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta", 
    "gui.clans.clan_helpers.ClanListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow._ClanProfileMainWindow__closeClanProfileHandler

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow._ClanProfileMainWindow__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow._updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow.getClanDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow.onClanEnableChanged

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setDataS", 
    "as_setWindowTitleS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindowMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindowMeta.as_setWindowTitleS

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS.clanprofile_summaryview_blocklbl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS.clanprofile_summaryview_statusmsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS.globalmapview_statistics10 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS.globalmapview_statistics6 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS.globalmapview_statistics8 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.CLANS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanListener.startClanListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanListener.stopClanListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanListener — INHERITS → gui.clans.interfaces.IClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._getHeaderButtonStateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._initHeaderBtnStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._onAppSuccessfullySent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._sendApplication (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._showWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._updateClanEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._updateClanInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._updateDummy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView._updateHeaderState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView.onAccountWebVitalInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView.onClanEmblem128x128Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView.onClanEnableChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView.onClanWebVitalInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView.onHeaderButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView.setClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — INHERITS → gui.Scaleform.daapi.view.meta.ClanProfileBaseViewMeta.ClanProfileBaseViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — INHERITS → gui.clans.clan_helpers.ClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileBaseView — INHERITS → gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindowMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindowMeta.as_setWindowTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow._ClanProfileMainWindow__closeClanProfileHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow._ClanProfileMainWindow__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow._updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow.getClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow.onClanEnableChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow — INHERITS → gui.Scaleform.daapi.view.meta.ClanProfileMainWindowMeta.ClanProfileMainWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ClanProfileMainWindow — INHERITS → gui.clans.clan_helpers.ClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileMainWindow — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:46Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 85 relationships.
