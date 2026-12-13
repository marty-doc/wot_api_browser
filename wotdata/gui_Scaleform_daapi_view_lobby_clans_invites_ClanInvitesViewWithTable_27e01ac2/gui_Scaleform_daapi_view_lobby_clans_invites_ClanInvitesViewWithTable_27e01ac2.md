# gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable runtime API

- Module: gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:44Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ACTIVE_INVITE_LIFE_TIME", 
    "BUTTON_LINKAGES", 
    "CLANS", 
    "CLAN_INVITE_STATES", 
    "ClanInvitesAbstractDataProvider", 
    "ClanInvitesViewWithTable", 
    "ClanInvitesViewWithTableMeta", 
    "LOG_ERROR", 
    "SortableDAAPIDataProvider", 
    "_ms", 
    "absolute_import", 
    "clans_fmts", 
    "division", 
    "formatField", 
    "isValueAvailable", 
    "makeTooltip", 
    "math", 
    "text_styles", 
    "time_utils", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ACTIVE_INVITE_LIFE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.BUTTON_LINKAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BUTTON_BLACK", 
    "BUTTON_LINK", 
    "BUTTON_NORMAL", 
    "BUTTON_RED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS.clanprofile_summaryview_blocklbl

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS.clanprofile_summaryview_statusmsg

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS.globalmapview_statistics10

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS.globalmapview_statistics6

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS.globalmapview_statistics8

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLAN_INVITE_STATES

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLAN_INVITE_STATES.isActive

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLAN_INVITE_STATES"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_ClanInvitesAbstractDataProvider__formatActiveStateString", 
    "_buildExtraData", 
    "_isDataRow", 
    "_makeInviteStateString", 
    "_makeTooltip", 
    "_makeVO", 
    "allowActions", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "getExtraData", 
    "getSelectedIdx", 
    "getVO", 
    "getVOByDbID", 
    "invalidateItems", 
    "isActionsAllowed", 
    "itemsCount", 
    "proxy", 
    "pyGetSelectedIdx", 
    "pySortOn", 
    "rebuildList", 
    "refreshItems", 
    "setSelectedID", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider._ClanInvitesAbstractDataProvider__formatActiveStateString

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider._buildExtraData

- Kind: method
- Signature: (self, item, prevExtra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider._isDataRow

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider._makeInviteStateString

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider._makeTooltip

- Kind: method
- Signature: (self, body)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider._makeVO

- Kind: method
- Signature: (self, item, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.allowActions

- Kind: method
- Signature: (self, allowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.buildList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.getExtraData

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.getSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.getVO

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.getVOByDbID

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.invalidateItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.isActionsAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.itemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.pySortOn

- Kind: method
- Signature: (self, fields, order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.rebuildList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.refreshItems

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.setSelectedID

- Kind: method
- Signature: (self, clanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.sortedCollection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_createSearchDP", 
    "_dispose", 
    "_getDefaultSortFields", 
    "_makeData", 
    "_makeHeaders", 
    "_onAttachedToWindow", 
    "_packHeaderColumnData", 
    "_populate", 
    "_showDummy", 
    "_updateSortField", 
    "dataProvider", 
    "setParentWindow"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ClanInvitesViewWithTableMeta.ClanInvitesViewWithTableMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._createSearchDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._getDefaultSortFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._makeData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._makeHeaders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._onAttachedToWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._packHeaderColumnData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._showDummy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._updateSortField

- Kind: method
- Signature: (self, sort)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable.dataProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable.setParentWindow

- Kind: method
- Signature: (self, wnd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "as_getTableDPS", 
    "as_hideDummyS", 
    "as_setDataS", 
    "as_showDummyS", 
    "as_updateButtonRefreshStateS", 
    "as_updateDefaultSortFieldS", 
    "refreshTable", 
    "showMore"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta.as_getTableDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta.as_hideDummyS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta.as_showDummyS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta.as_updateButtonRefreshStateS

- Kind: method
- Signature: (self, enabled, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta.as_updateDefaultSortFieldS

- Kind: method
- Signature: (self, defaultSortField, defaultSortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta.refreshTable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta.showMore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider.getSelectedIdxHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider.pyRequestItemAt

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider.pyRequestItemRange

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider.pySortOn

- Kind: method
- Signature: (self, fields, order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider.sortOnHandler

- Kind: method
- Signature: (self, fieldName, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider.sortedCollection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.formatField

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.isValueAvailable

- Kind: function
- Signature: (getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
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

- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.BUTTON_LINKAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS.clanprofile_summaryview_blocklbl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS.clanprofile_summaryview_statusmsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS.globalmapview_statistics10 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS.globalmapview_statistics6 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS.globalmapview_statistics8 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLANS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLAN_INVITE_STATES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLAN_INVITE_STATES.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.CLAN_INVITE_STATES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider._ClanInvitesAbstractDataProvider__formatActiveStateString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider._buildExtraData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider._isDataRow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider._makeInviteStateString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider._makeTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.allowActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.getExtraData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.getVOByDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.invalidateItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.isActionsAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.itemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.refreshItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.proxy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta.as_getTableDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta.as_hideDummyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta.as_showDummyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta.as_updateButtonRefreshStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta.as_updateDefaultSortFieldS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta.refreshTable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta.showMore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTableMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._createSearchDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._getDefaultSortFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._makeData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._makeHeaders (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._onAttachedToWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._packHeaderColumnData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._showDummy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable._updateSortField (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable.setParentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable.dataProvider (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable — INHERITS → gui.Scaleform.daapi.view.meta.ClanInvitesViewWithTableMeta.ClanInvitesViewWithTableMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.SortableDAAPIDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable — IMPORTS → gui.clans.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable — IMPORTS → math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:44Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 71 relationships.
