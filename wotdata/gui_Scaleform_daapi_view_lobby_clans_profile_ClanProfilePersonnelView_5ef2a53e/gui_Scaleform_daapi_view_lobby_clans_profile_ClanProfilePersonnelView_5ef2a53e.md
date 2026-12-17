# gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView runtime API

- Module: gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:30:23Z
- Symbols: 269
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "BWClanChannelFindCriteria", 
    "CLANS", 
    "CLAN_MEMBER_FLAGS", 
    "ChannelsStorage", 
    "ClanProfilePersonnelView", 
    "ClanProfilePersonnelViewMeta", 
    "ContactConverter", 
    "HeaderItemsTypes", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "MAX_MEMBERS_IN_CLAN", 
    "MessengerStorageDescriptor", 
    "OPEN_CLAN_CHANNEL_ACTION_ID", 
    "OPEN_INVITES_ACTION_ID", 
    "ProfileUtils", 
    "RES", 
    "RES_ICONS", 
    "SYNC_KEYS", 
    "SortableDAAPIDataProvider", 
    "USER_ACTION_ID", 
    "UsersInfoHelper", 
    "UsersStorage", 
    "_CLAN_MEMBERS_SORT_INDEXES", 
    "_ClanMembersDataProvider", 
    "_SORT_IDS", 
    "_UNAVAILABLE_EFFICIENCY_VALUE", 
    "_getAvgStringValue", 
    "_getWeighedAvgStringValue", 
    "_ms", 
    "_packColumn", 
    "_packStat", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "clans_fmts", 
    "division", 
    "formatField", 
    "g_messengerEvents", 
    "getAccountDatabaseID", 
    "i18n", 
    "isValueAvailable", 
    "showClanInvitesWindow", 
    "sortByFields", 
    "text_styles", 
    "weightedAvg"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.BWClanChannelFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.BWClanChannelFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.BWClanChannelFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/find_criteria.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.clanprofile_summaryview_blocklbl

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.clanprofile_summaryview_statusmsg

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.globalmapview_statistics10

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.globalmapview_statistics6

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.globalmapview_statistics8

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLAN_MEMBER_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "COMMANDER", 
    "DIPLOMAT", 
    "JUNIOR", 
    "LEADER", 
    "MAY_ACTIVATE_ORDER", 
    "MAY_CHANGE_COMMANDER", 
    "MAY_CHANGE_ROLE", 
    "MAY_CHANGE_SETTINGS", 
    "MAY_EDIT_RECRUIT_PROFILE", 
    "MAY_EXCHANGE_MONEY", 
    "MAY_HANDLE_INVITES", 
    "MAY_INVITE", 
    "MAY_REMOVE_CLAN", 
    "MAY_REMOVE_MEMBERS", 
    "PRIVATE", 
    "RECRUIT", 
    "RECRUITER", 
    "RESERVIST", 
    "STAFF", 
    "TREASURER", 
    "VICE_LEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ChannelsStorage__channels", 
    "_getCachedData", 
    "_setCachedData", 
    "addChannel", 
    "all", 
    "clear", 
    "getChannel", 
    "getChannelByCriteria", 
    "getChannelsByCriteria", 
    "removeChannel"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.getChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.getChannelByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.getChannelsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.removeChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channel", 
      "clear"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_dispose", 
    "_initHeaderBtnStates", 
    "_updateHeaderState", 
    "channelsStorage", 
    "onAccountClanProfileChanged", 
    "onClanAppsCountReceived", 
    "onHeaderButtonClick", 
    "setClanDossier"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfilePersonnelViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView._initHeaderBtnStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView._updateHeaderState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView.onAccountClanProfileChanged

- Kind: method
- Signature: (self, profile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "profile"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView.onClanAppsCountReceived

- Kind: method
- Signature: (self, clanDbID, appsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "appsCount"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView.onHeaderButtonClick

- Kind: method
- Signature: (self, actionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView.setClanDossier

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_getMembersDPS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileBaseView.ClanProfileBaseView"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelViewMeta.as_getMembersDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanProfilePersonnelViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_colors", 
    "_getColors", 
    "getColor", 
    "getGuiResourceID", 
    "getIcons", 
    "lobbyContext", 
    "makeBaseUserProps", 
    "makeIconTag", 
    "makeVO", 
    "settingsCore"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter._getColors

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.getColor

- Kind: method
- Signature: (cls, tags, isOnline)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tags", 
      "isOnline"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.getGuiResourceID

- Kind: method
- Signature: (cls, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.getIcons

- Kind: method
- Signature: (cls, tags, note)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tags", 
      "note"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.makeBaseUserProps

- Kind: method
- Signature: (cls, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.makeIconTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key", 
      "iconPath"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "imgTag", 
      ""
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.makeVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "contact", 
      "useBigIcons"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.HeaderItemsTypes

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.MAX_MEMBERS_IN_CLAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.MessengerStorageDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.OPEN_CLAN_CHANNEL_ACTION_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.OPEN_INVITES_ACTION_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.createToolTipData

- Kind: method
- Signature: (bodyParamsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.formatEfficiency

- Kind: method
- Signature: (coeff2, valueReceiveFunction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.formatFloatPercent

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getAvailableValueStr

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getAvgDamageBlockedValue

- Kind: method
- Signature: (targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getEfficiencyPercent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getFormattedWinsEfficiency

- Kind: method
- Signature: (targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getIconPath

- Kind: method
- Signature: (icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getLabelDataObject

- Kind: method
- Signature: (label, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getLabelViewTypeDataObject

- Kind: method
- Signature: (label, data, viewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getRecordTooltipDataByVehicle

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getTotalBattlesHeaderParam

- Kind: method
- Signature: (targetData, description, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getValueOrUnavailable

- Kind: method
- Signature: (targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getVehicleRecordTooltipData

- Kind: method
- Signature: (cls, getValueMethod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.packLditItemData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.packProfileCommonInfo

- Kind: method
- Signature: (targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.packProfileDossierInfo

- Kind: method
- Signature: (cls, targetData, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29813, 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "totalParts"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "filterName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tipNum"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "cardinality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "icon"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "param", 
      "method"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "branchID", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "lootBoxType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "geometryName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "masteryLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iconType", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "branchID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "id", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "conditionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "decorationId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "vehName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "type", 
      "isElite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "color_blind"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SYNC_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "APPS", 
    "CLAN_INFO", 
    "INVITES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.getSelectedIdxHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.pyRequestItemAt

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.pyRequestItemRange

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startIndex", 
      "endIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.pySortOn

- Kind: method
- Signature: (self, fields, order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fields", 
      "order"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.sortOnHandler

- Kind: method
- Signature: (self, fieldName, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fieldName", 
      "options"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.sortedCollection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.USER_ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FRIEND_ADDED", 
    "FRIEND_REMOVED", 
    "GROUPS_CHANGED", 
    "IGNORED_ADDED", 
    "IGNORED_REMOVED", 
    "MUTE_SET", 
    "MUTE_UNSET", 
    "NOTE_CHANGED", 
    "SUBSCRIPTION_CHANGED", 
    "TMP_IGNORED_ADDED", 
    "TMP_IGNORED_REMOVED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_rqCtrl", 
    "buildGuiUserData", 
    "clear", 
    "fini", 
    "getContact", 
    "getGuiUserData", 
    "getGuiUserDataWithStatus", 
    "getGuiUserName", 
    "getGuiUserRating", 
    "getUserClanAbbrev", 
    "getUserName", 
    "getUserRating", 
    "getUserRegionCode", 
    "getUserTags", 
    "lobbyContext", 
    "onUserClanAbbrevsReceived", 
    "onUserNamesReceived", 
    "onUserRatingsReceived", 
    "proto", 
    "syncUsersInfo", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.buildGuiUserData

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.fini

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getContact

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getGuiUserData

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getGuiUserDataWithStatus

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getGuiUserName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "userID", 
      "formatter", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.function>", 
      "1"
    ], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getGuiUserRating

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userDbID", 
      "formatter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserClanAbbrev

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserRating

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserRegionCode

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserTags

- Kind: method
- Signature: (self, userID, igrType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "igrType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.onUserClanAbbrevsReceived

- Kind: method
- Signature: (self, abbrevs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "abbrevs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.onUserNamesReceived

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.onUserRatingsReceived

- Kind: method
- Signature: (self, ratings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ratings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.syncUsersInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "exclude", 
      "include"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exCurrent"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "includeEmpty"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "userID", 
      "protoType", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tags", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "members"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "category", 
      "name", 
      "isOpened"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_ClanMembersDataProvider__getMemberAwgExp", 
    "_ClanMembersDataProvider__getMemberBattlesCount", 
    "_ClanMembersDataProvider__getMemberBattlesPerformance", 
    "_ClanMembersDataProvider__getMemberDaysInClan", 
    "_ClanMembersDataProvider__getMemberName", 
    "_ClanMembersDataProvider__getMemberRating", 
    "_ClanMembersDataProvider__getMemberRole", 
    "_ClanMembersDataProvider__me_onClanMembersListChanged", 
    "_ClanMembersDataProvider__me_onUserActionReceived", 
    "_ClanMembersDataProvider__me_onUserStatusUpdated", 
    "_ClanMembersDataProvider__sortingMethod", 
    "_dispose", 
    "_makeVO", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "getAvgBattlesCount", 
    "getAvgGlobalRating", 
    "getAvgPerformanceBattles", 
    "getAvgXp", 
    "getSelectedIdx", 
    "getVO", 
    "onUserNamesReceived", 
    "pyGetSelectedIdx", 
    "pySortOn", 
    "refreshItem", 
    "setFlashObject", 
    "setSelectedID", 
    "sortedCollection", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider", 
    "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberAwgExp

- Kind: method
- Signature: (self, memberData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "memberData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberBattlesCount

- Kind: method
- Signature: (self, memberData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "memberData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberBattlesPerformance

- Kind: method
- Signature: (self, memberData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "memberData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberDaysInClan

- Kind: method
- Signature: (self, memberData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "memberData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberName

- Kind: method
- Signature: (self, memberData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "memberData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberRating

- Kind: method
- Signature: (self, memberData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "memberData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberRole

- Kind: method
- Signature: (self, memberData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "memberData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__me_onClanMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__me_onUserActionReceived

- Kind: method
- Signature: (self, actionID, contact, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "actionID", 
      "contact", 
      "shadowMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__me_onUserStatusUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__sortingMethod

- Kind: method
- Signature: (self, item, field)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "field"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._makeVO

- Kind: method
- Signature: (self, memberData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "memberData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.buildList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accounts", 
      "syncUserInfo"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getAvgBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getAvgGlobalRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getAvgPerformanceBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getAvgXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getVO

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.onUserNamesReceived

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.pySortOn

- Kind: method
- Signature: (self, fields, order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fields", 
      "order"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.refreshItem

- Kind: method
- Signature: (self, cache, clanDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cache", 
      "clanDBID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.setFlashObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "movieClip", 
      "autoPopulate", 
      "setScript"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.setSelectedID

- Kind: method
- Signature: (self, clanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.sortedCollection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._SORT_IDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AWG_XP", 
    "BATTLES_COUNT", 
    "BATTLES_PERFORMANCE", 
    "DAYS_IN_CLAN", 
    "POST", 
    "RATING", 
    "USER_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._UNAVAILABLE_EFFICIENCY_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._getAvgStringValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "dataList", 
      "key", 
      "formatter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._getWeighedAvgStringValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "dataList", 
      "key", 
      "weightKey", 
      "formatter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ms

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._packColumn

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "columdID", 
      "label", 
      "buttonWidth", 
      "tooltip", 
      "icon", 
      "sortOrder", 
      "showSeparator", 
      "defaultSortDirection"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "-1", 
      "True", 
      "descending"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._packStat

- Kind: function
- Signature: (description, tooltip, icon, isEnabled, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "description", 
      "tooltip", 
      "icon", 
      "isEnabled", 
      "text"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.adisp_process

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.formatField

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.getAccountDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/__init__.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.isValueAvailable

- Kind: function
- Signature: (getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "getter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.showClanInvitesWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1004, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.sortByFields

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "fields", 
      "sequence", 
      "valueGetter"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "<default:__builtin__.method_descriptor>"
    ], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.weightedAvg

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.BWClanChannelFindCriteria — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.BWClanChannelFindCriteria.filter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.BWClanChannelFindCriteria — INHERITS → messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.clanprofile_summaryview_blocklbl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.clanprofile_summaryview_statusmsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.globalmapview_statistics10 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.globalmapview_statistics6 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.globalmapview_statistics8 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLAN_MEMBER_FLAGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage._getCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage._setCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.addChannel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.getChannel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.removeChannel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelViewMeta.as_getMembersDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileBaseView.ClanProfileBaseView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView._initHeaderBtnStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView._updateHeaderState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView.onAccountClanProfileChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView.onClanAppsCountReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView.onHeaderButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView.setClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView — INHERITS → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfilePersonnelViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter._getColors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.getColor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.getGuiResourceID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.getIcons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.makeBaseUserProps (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.makeIconTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.HeaderItemsTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.MessengerStorageDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.createToolTipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.formatEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.formatFloatPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getAvailableValueStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getAvgDamageBlockedValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getEfficiencyPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getFormattedWinsEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getLabelDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getLabelViewTypeDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getRecordTooltipDataByVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getTotalBattlesHeaderParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getValueOrUnavailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getVehicleRecordTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.packLditItemData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.packProfileCommonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.packProfileDossierInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SYNC_KEYS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.USER_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getContact (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage._getCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage._setCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.addUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.isClanMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.reduce (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.removeTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.removeUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.setUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.switch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberAwgExp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberBattlesPerformance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberDaysInClan (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__me_onClanMembersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__me_onUserActionReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__me_onUserStatusUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__sortingMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getAvgBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getAvgGlobalRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getAvgPerformanceBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getAvgXp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.onUserNamesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.refreshItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.setFlashObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider — INHERITS → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._SORT_IDS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView — IMPORTS → gui.clans.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:30:23Z | runtime_introspection | Read-only REPL inventory: 269 symbols and 255 relationships.
