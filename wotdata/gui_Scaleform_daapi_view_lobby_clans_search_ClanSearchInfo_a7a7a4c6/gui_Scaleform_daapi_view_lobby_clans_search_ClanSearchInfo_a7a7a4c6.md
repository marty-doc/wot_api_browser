# gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo runtime API

- Module: gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:30:26Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "CLANS", 
    "CLIENT_CLAN_RESTRICTIONS", 
    "ClanEmblemsHelper", 
    "ClanListener", 
    "ClanSearchInfo", 
    "ClanSearchInfoMeta", 
    "CreateApplicationCtx", 
    "HeaderItemsTypes", 
    "MAX_CLAN_MEMBERS_COUNT", 
    "ProfileUtils", 
    "SystemMessages", 
    "_ClanAdapter", 
    "_ms", 
    "_packItemData", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "clans_fmts", 
    "formatField", 
    "makeTooltip", 
    "shared_events", 
    "text_styles", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 510, 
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

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.clanprofile_summaryview_blocklbl

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/CLANS.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.clanprofile_summaryview_statusmsg

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/CLANS.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.globalmapview_statistics10

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/CLANS.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.globalmapview_statistics6

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/CLANS.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.globalmapview_statistics8

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/CLANS.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLIENT_CLAN_RESTRICTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ALREADY_IN_CLAN", 
    "CANT_HANDLE_INVITES", 
    "CANT_SEE_TREASURY", 
    "CANT_SEND_INVITES", 
    "CLAN_APPLICATION_ALREADY_SENT", 
    "CLAN_CONSCRIPTION_CLOSED", 
    "CLAN_ENTER_COOLDOWN", 
    "CLAN_INVITE_ALREADY_RECEIVED", 
    "CLAN_IS_FULL", 
    "CLAN_SEND_INVITES_LIMIT_REACHED", 
    "DEFAULT", 
    "FORBIDDEN_ACCOUNT_TYPE", 
    "NO_RESTRICTIONS", 
    "OWN_CLAN", 
    "RESYNCHRONIZE", 
    "SEARCH_PATTERN_INVALID", 
    "SENT_INVITES_LIMIT_REACHED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper._ClanEmblemsHelper__makeRequest

- Kind: method
- Signature: (self, clanDbID, size, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "size", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.getDefaultClanEmblem

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem128x128Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "emblem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem16x16Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "emblem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem256x256Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "emblem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem32x32Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "emblem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem64x64Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "emblem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem128x128

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem16x16

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem256x256

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem32x32

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem64x64

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener.startClanListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener.stopClanListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ClanSearchInfo__initControls", 
    "_populate", 
    "_updateClanEmblem", 
    "_updateDetailedInfo", 
    "_updateSetaledState", 
    "bindDataProvider", 
    "onAccountClanProfileChanged", 
    "onClanEmblem128x128Received", 
    "openClanProfile", 
    "requestData", 
    "sendRequest"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ClanSearchInfoMeta.ClanSearchInfoMeta", 
    "gui.clans.clan_helpers.ClanListener", 
    "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._ClanSearchInfo__initControls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/search/ClanSearchInfo.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/search/ClanSearchInfo.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._updateClanEmblem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/search/ClanSearchInfo.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._updateDetailedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/search/ClanSearchInfo.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._updateSetaledState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/search/ClanSearchInfo.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.bindDataProvider

- Kind: method
- Signature: (self, dataProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataProvider"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/search/ClanSearchInfo.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.onAccountClanProfileChanged

- Kind: method
- Signature: (self, profile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "profile"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/search/ClanSearchInfo.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.onClanEmblem128x128Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "emblem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/search/ClanSearchInfo.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.openClanProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/search/ClanSearchInfo.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.requestData

- Kind: method
- Signature: (self, clanId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/search/ClanSearchInfo.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.sendRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "as_setDataS", 
    "as_setDummyS", 
    "as_setDummyVisibleS", 
    "as_setEmblemS", 
    "as_setInitDataS", 
    "as_setStateDataS", 
    "as_setWaitingVisibleS", 
    "openClanProfile", 
    "requestData", 
    "sendRequest"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanSearchInfoMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setDummyS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanSearchInfoMeta.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setDummyVisibleS

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanSearchInfoMeta.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setEmblemS

- Kind: method
- Signature: (self, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "emblem"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanSearchInfoMeta.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanSearchInfoMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setStateDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanSearchInfoMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setWaitingVisibleS

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanSearchInfoMeta.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.openClanProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanSearchInfoMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.requestData

- Kind: method
- Signature: (self, clanId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanSearchInfoMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.sendRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanSearchInfoMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getClanDbIDs", 
    "getComment", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getClanDbIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.HeaderItemsTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMMON", 
    "RATIO", 
    "VALUES", 
    "VALUE_PREFIX"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.MAX_CLAN_MEMBERS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "PERCENT_SYMBOL", 
    "UNAVAILABLE_SYMBOL", 
    "UNAVAILABLE_VALUE", 
    "VIEW_TYPE_CHARTS", 
    "VIEW_TYPE_TABLE", 
    "VIEW_TYPE_TABLES", 
    "createToolTipData", 
    "formatEfficiency", 
    "formatFloatPercent", 
    "getAvailableValueStr", 
    "getAvgDamageBlockedValue", 
    "getEfficiencyPercent", 
    "getFormattedWinsEfficiency", 
    "getIconPath", 
    "getLabelDataObject", 
    "getLabelViewTypeDataObject", 
    "getRecordTooltipDataByVehicle", 
    "getTotalBattlesHeaderParam", 
    "getValueOrUnavailable", 
    "getVehicleRecordTooltipData", 
    "itemsCache", 
    "packLditItemData", 
    "packProfileCommonInfo", 
    "packProfileDossierInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.createToolTipData

- Kind: method
- Signature: (bodyParamsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bodyParamsList"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1064, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.formatEfficiency

- Kind: method
- Signature: (coeff2, valueReceiveFunction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "coeff2", 
      "valueReceiveFunction"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.formatFloatPercent

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getAvailableValueStr

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getAvgDamageBlockedValue

- Kind: method
- Signature: (targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getEfficiencyPercent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "dividend", 
      "delimiter", 
      "unavailableValue"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getFormattedWinsEfficiency

- Kind: method
- Signature: (targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 995, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getIconPath

- Kind: method
- Signature: (icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "icon"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getLabelDataObject

- Kind: method
- Signature: (label, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "label", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getLabelViewTypeDataObject

- Kind: method
- Signature: (label, data, viewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "label", 
      "data", 
      "viewType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getRecordTooltipDataByVehicle

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getTotalBattlesHeaderParam

- Kind: method
- Signature: (targetData, description, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "targetData", 
      "description", 
      "tooltip"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getValueOrUnavailable

- Kind: method
- Signature: (targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getVehicleRecordTooltipData

- Kind: method
- Signature: (cls, getValueMethod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "getValueMethod"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.packLditItemData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "text", 
      "description", 
      "tooltip", 
      "icon", 
      "tooltipData"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.packProfileCommonInfo

- Kind: method
- Signature: (targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.packProfileDossierInfo

- Kind: method
- Signature: (cls, targetData, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "targetData", 
      "accountDossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "canAcceptsJoinRequests", 
    "getDbID", 
    "hasFreePlaces"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter.canAcceptsJoinRequests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/search/ClanSearchInfo.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter.getDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/search/ClanSearchInfo.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter.hasFreePlaces

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/search/ClanSearchInfo.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/i18n.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._packItemData

- Kind: function
- Signature: (text, description, tooltip, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "text", 
      "description", 
      "tooltip", 
      "icon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/search/ClanSearchInfo.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.formatField

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "getter", 
      "dummy", 
      "formatter"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "header", 
      "body", 
      "note", 
      "attention"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.clanprofile_summaryview_blocklbl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.clanprofile_summaryview_statusmsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.globalmapview_statistics10 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.globalmapview_statistics6 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.globalmapview_statistics8 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLIENT_CLAN_RESTRICTIONS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper._ClanEmblemsHelper__makeRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.getDefaultClanEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem128x128Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem16x16Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem256x256Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem32x32Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem64x64Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem128x128 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem256x256 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem32x32 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem64x64 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper — INHERITS → gui.shared.image_helper.ImageHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener.startClanListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener.stopClanListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener — INHERITS → gui.clans.interfaces.IClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setDummyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setDummyVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setEmblemS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setStateDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setWaitingVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.openClanProfile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.requestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._ClanSearchInfo__initControls (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._updateClanEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._updateDetailedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._updateSetaledState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.bindDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.onAccountClanProfileChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.onClanEmblem128x128Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.openClanProfile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.requestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo — INHERITS → gui.Scaleform.daapi.view.meta.ClanSearchInfoMeta.ClanSearchInfoMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo — INHERITS → gui.clans.clan_helpers.ClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo — INHERITS → gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getClanDbIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getComment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getDataObj (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getDefDataObj (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.HeaderItemsTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.createToolTipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.formatEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.formatFloatPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getAvailableValueStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getAvgDamageBlockedValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getEfficiencyPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getFormattedWinsEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getLabelDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getLabelViewTypeDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getRecordTooltipDataByVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getTotalBattlesHeaderParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getValueOrUnavailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getVehicleRecordTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.packLditItemData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.packProfileCommonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.packProfileDossierInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter.canAcceptsJoinRequests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter.getDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter.hasFreePlaces (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo — IMPORTS → gui.clans.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:30:26Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 84 relationships.
