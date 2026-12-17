# messenger.proto.xmpp.errors runtime API

- Module: messenger.proto.xmpp.errors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:13Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.errors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "CLIENT_ACTION_ID", 
    "CLIENT_ERROR_ID", 
    "ClientActionError", 
    "ClientChannelError", 
    "ClientContactError", 
    "ClientIntLimitError", 
    "DEF_STANZA_ERROR_CONDITION", 
    "I18N_MESSENGER", 
    "IChatError", 
    "IQHandler", 
    "ProxyHandler", 
    "ServerActionError", 
    "ServerUserRoomCreationError", 
    "StanzaConditionError", 
    "StanzaErrorExtension", 
    "WgErrorExtension", 
    "_ChannelErrorID", 
    "_ContactErrorID", 
    "_LimitErrorID", 
    "_UserRoomCreationErrorID", 
    "absolute_import", 
    "createChatBanError", 
    "createServerActionIQError", 
    "createServerActionMessageError", 
    "createServerActionPresenceError", 
    "createServerIQError", 
    "createServerMessageError", 
    "createServerPresenceError", 
    "createServerUserRoomCreationIQError", 
    "i18n", 
    "shared_errors", 
    "time_utils", 
    "xmpp_constants"
  ]
}

### messenger.proto.xmpp.errors.CLIENT_ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ADD_FRIEND", 
    "ADD_GROUP", 
    "ADD_IGNORED", 
    "APPROVE_FRIENDSHIP", 
    "CANCEL_FRIENDSHIP", 
    "CHANGE_GROUP", 
    "CREATE_USER_ROOM", 
    "FIND_USERS_BY_PREFIX", 
    "JOIN_CLAN_ROOM", 
    "JOIN_USER_ROOM", 
    "LEAVE_USER_ROOM", 
    "REMOVE_FRIEND", 
    "REMOVE_IGNORED", 
    "REMOVE_NOTE", 
    "RQ_FRIENDSHIP", 
    "RQ_HISTORY", 
    "SEARCH_USER_ROOM", 
    "SEND_MESSAGE", 
    "SET_MUTE", 
    "SET_NOTE", 
    "UNSET_MUTE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.errors.CLIENT_ERROR_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "COOLDOWN", 
    "DBID_INVALID", 
    "GENERIC", 
    "LOCKED", 
    "NAME_EMPTY", 
    "NAME_INVALID", 
    "NOT_CONNECTED", 
    "NOT_SUPPORTED", 
    "WAITING_BEFORE_START", 
    "WRONG_ARGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.errors.ClientActionError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_action", 
    "createAction", 
    "getActionID", 
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

### messenger.proto.xmpp.errors.ClientActionError.createAction

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.ClientActionError", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.ClientActionError.getActionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.ClientActionError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.ClientActionError.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.ClientActionError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.ClientChannelError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "createError"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

### messenger.proto.xmpp.errors.ClientChannelError.createError

- Kind: method
- Signature: (self, errorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.ClientChannelError", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.ClientContactError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "createError"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

### messenger.proto.xmpp.errors.ClientContactError.createError

- Kind: method
- Signature: (self, errorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.ClientContactError", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.ClientIntLimitError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "createError"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

### messenger.proto.xmpp.errors.ClientIntLimitError.createError

- Kind: method
- Signature: (self, errorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.ClientIntLimitError", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.DEF_STANZA_ERROR_CONDITION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.proto.xmpp.errors.I18N_MESSENGER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1324, 
  "attribute_names": [
    "BATTLE_HISTORY_DOWNMESSAGE", 
    "BATTLE_HISTORY_HEADER", 
    "BATTLE_HISTORY_LATESTMESSAGE", 
    "BATTLE_HISTORY_TITLE", 
    "BATTLE_HISTORY_UPMESSAGE", 
    "BATTLE_RECEIVERS_CHATISLOCKED", 
    "BATTLE_RECEIVERS_CHATISLOCKEDCOUNTRYCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDOTHERCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDPARENTALCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDTOOLTIP", 
    "BATTLE_RECEIVERS_COMMON", 
    "BATTLE_RECEIVERS_SQUAD", 
    "BATTLE_RECEIVERS_TEAM", 
    "BATTLE_TOOLTIPS_CANCEL", 
    "BATTLE_TOOLTIPS_CHANGERECEIVER", 
    "BATTLE_TOOLTIPS_DEFAULT", 
    "BATTLE_TOOLTIPS_DURINGCHAT", 
    "BATTLE_TOOLTIPS_MUTEPLAYER", 
    "BATTLE_TOOLTIPS_SEND", 
    "BATTLE_TOOLTIPS_STARTCHAT", 
    "BATTLE_TOOLTIPS_TOXICMESSAGE", 
    "BATTLE_TOOLTIPS_USINGCHAT", 
    "BATTLE_TOOLTIPS_WITHSQUAD", 
    "BATTLE_UNKNOWN_ALLY", 
    "BATTLE_UNKNOWN_ENEMY", 
    "CHAT_ACTION_BROADCAST_BATTLE_MESSAGE", 
    "CHAT_ACTION_BROADCAST_UNIT_MESSAGE", 
    "CHAT_ACTION_ENUM", 
    "CHAT_ACTION_FIND_USERS_BY_NAME", 
    "CHAT_ACTION_GET_VOIP_CREDENTIALS", 
    "CHAT_ERROR_CANNOT_BAN_ONESELF", 
    "CHAT_ERROR_ENUM", 
    "CHAT_ERROR_GENERIC_ERROR", 
    "CHAT_ERROR_IS_BUSY", 
    "CHAT_ERROR_NOT_ALLOWED", 
    "CHAT_ERROR_NOT_READY", 
    "CHAT_ERROR_USER_NOT_FOUND", 
    "CHAT_ERROR_WRONG_ARGS", 
    "CHAT_KOREAMESSAGE_CURFEW", 
    "CHAT_KOREAMESSAGE_DAILYLIMIT", 
    "CHAT_KOREAMESSAGE_WEEKLYLIMIT", 
    "CHAT_PARENTCONTROLMESSAGE_TIMELIMIT", 
    "CHAT_PERSONALMESSAGE_WARNINGBODY", 
    "CHAT_PERSONALMESSAGE_WARNINGHEAD", 
    "CHAT_POSTBATTLESHARING_LABEL", 
    "CHAT_TOXICMESSAGES_BLOCKEDMESSAGE", 
    "CLIENT_ACTION_ADD_FRIEND", 
    "CLIENT_ACTION_ADD_GROUP", 
    "CLIENT_ACTION_ADD_IGNORED", 
    "CLIENT_ACTION_APPROVE_FRIENDSHIP", 
    "CLIENT_ACTION_CANCEL_FRIENDSHIP", 
    "CLIENT_ACTION_CHANGE_GROUP", 
    "CLIENT_ACTION_CREATE_USER_ROOM", 
    "CLIENT_ACTION_ENUM", 
    "CLIENT_ACTION_FIND_USERS_BY_PREFIX", 
    "CLIENT_ACTION_JOIN_USER_ROOM", 
    "CLIENT_ACTION_LEAVE_USER_ROOM", 
    "CLIENT_ACTION_REMOVE_FRIEND", 
    "CLIENT_ACTION_REMOVE_IGNORED", 
    "CLIENT_ACTION_REMOVE_NOTE", 
    "CLIENT_ACTION_RQ_FRIENDSHIP", 
    "CLIENT_ACTION_RQ_HISTORY", 
    "CLIENT_ACTION_SEARCH_USER_ROOM", 
    "CLIENT_ACTION_SEND_MESSAGE", 
    "CLIENT_ACTION_SET_MUTE", 
    "CLIENT_ACTION_SET_NOTE", 
    "CLIENT_ACTION_UNSET_MUTE", 
    "CLIENT_BATTLE_ROYALE_SQUAD_DISABLEVOIP", 
    "CLIENT_COMMENDATIONS_COMMS_MUTUAL", 
    "CLIENT_COMMENDATIONS_COMMS_RECEIVED", 
    "CLIENT_COMMENDATIONS_COMMS_SENT", 
    "CLIENT_COMP7_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_ALLIES", 
    "CLIENT_DYNSQUAD_CREATED_ENEMIES", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_USER", 
    "CLIENT_DYNSQUAD_INVITERECEIVED", 
    "CLIENT_DYNSQUAD_INVITERECEIVED_ANONYMIZED", 
    "CLIENT_DYNSQUAD_INVITESENT", 
    "CLIENT_ERRORS_COMMANDINCOOLDOWN_SUSPENDEDTEXT", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN_WO_PERIOD", 
    "CLIENT_ERROR_BROADCASTINCOOLDOWN", 
    "CLIENT_ERROR_CHANNEL_ENUM", 
    "CLIENT_ERROR_CHANNEL_LIMIT_REACHED", 
    "CLIENT_ERROR_CHANNEL_NAME_ALREADY_EXISTS", 
    "CLIENT_ERROR_CHANNEL_NAME_EMPTY", 
    "CLIENT_ERROR_CHANNEL_NAME_INVALID", 
    "CLIENT_ERROR_CHANNEL_PASSWORDS_NOT_EQUALS", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_EMPTY", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_INVALID", 
    "CLIENT_ERROR_CHANNEL_RETYPE_EMPTY", 
    "CLIENT_ERROR_CHANNEL_RETYPE_INVALID", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_LIMITED", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_UNLIMITED", 
    "CLIENT_ERROR_COMMAND_GENERIC_ERROR", 
    "CLIENT_ERROR_COMMAND_IN_COOLDOWN_WO_NAME", 
    "CLIENT_ERROR_COMMAND_NOT_SUPPORTED", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_PERIOD", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_TYPE", 
    "CLIENT_ERROR_COMMAND_WRONG_PLAYER_NAME", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_CONTACT_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ENUM", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_APPROVED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_CANCELED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_RQ_PROCESS", 
    "CLIENT_ERROR_CONTACT_GROUP_EMPTY", 
    "CLIENT_ERROR_CONTACT_GROUP_EXISTS", 
    "CLIENT_ERROR_CONTACT_GROUP_INVALID_NAME", 
    "CLIENT_ERROR_CONTACT_GROUP_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_MUTED_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_NOTE_EMPTY", 
    "CLIENT_ERROR_CONTACT_NOTE_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_LIMIT_CHANNEL_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_ENUM", 
    "CLIENT_ERROR_LIMIT_GROUP_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_MAX_BLOCK_ITEMS", 
    "CLIENT_ERROR_LIMIT_MAX_GROUP", 
    "CLIENT_ERROR_LIMIT_MAX_ROSTER_ITEMS", 
    "CLIENT_ERROR_LIMIT_NOTE_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_PWD_INVALID_LENGTH", 
    "CLIENT_ERROR_SHARED_DBID_INVALID", 
    "CLIENT_ERROR_SHARED_ENUM", 
    "CLIENT_ERROR_SHARED_GENERIC", 
    "CLIENT_ERROR_SHARED_LOCKED", 
    "CLIENT_ERROR_SHARED_NAME_EMPTY", 
    "CLIENT_ERROR_SHARED_NAME_INVALID", 
    "CLIENT_ERROR_SHARED_NOT_CONNECTED", 
    "CLIENT_ERROR_SHARED_NOT_SUPPORTED", 
    "CLIENT_ERROR_SHARED_TRY_LATER", 
    "CLIENT_ERROR_SHARED_WAITING_BEFORE_START", 
    "CLIENT_ERROR_SHARED_WRONG_ARGS", 
    "CLIENT_INFORMATION_ADDTOFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_EMPTYSEARCHRESULT_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_SETMUTED_MESSAGE", 
    "CLIENT_INFORMATION_UNSETMUTED_MESSAGE", 
    "CLIENT_WARNING_AFKWARNING_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_TITLE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_TITLE", 
    "COMMAND_ACCEPTINVITE", 
    "COMMAND_ADDFRIEND", 
    "COMMAND_ADDIGNORED", 
    "COMMAND_BROADCAST", 
    "COMMAND_CREATECHATCHANNEL", 
    "COMMAND_CREATEINVITE", 
    "COMMAND_CREATEPRIVATE", 
    "COMMAND_FINDCHATCHANNELS", 
    "COMMAND_FINDUSER", 
    "COMMAND_GETACTIVEINVITES", 
    "COMMAND_GETARCHIVEINVITES", 
    "COMMAND_GETMEMBERSCOUNT", 
    "COMMAND_LEAVECHATCHANNEL", 
    "COMMAND_REJECTINVITE", 
    "COMMAND_REMOVEFRIEND", 
    "COMMAND_REMOVEIGNORED", 
    "COMMAND_REQUESTCHATCHANNELMEMBERS", 
    "COMMAND_REQUESTSYSTEMCHATCHANNELS", 
    "COMMAND_SETMUTED", 
    "COMMAND_SUCCESS_ENUM", 
    "COMMAND_SUCCESS_USERBAN", 
    "COMMAND_SUCCESS_USERUNBAN", 
    "COMMAND_UNSETMUTED", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
  

### messenger.proto.xmpp.errors.I18N_MESSENGER.chat_action

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.I18N_MESSENGER.chat_error

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.I18N_MESSENGER.client_action

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.I18N_MESSENGER.client_error_channel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.I18N_MESSENGER.client_error_contact

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.I18N_MESSENGER.client_error_limit

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.I18N_MESSENGER.client_error_shared

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.I18N_MESSENGER.command_success

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.I18N_MESSENGER.currencyUpdateSelect

- Kind: method
- Signature: (cls, operationName, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "operationName", 
      "currencyName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.I18N_MESSENGER.listview_emptylist

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.I18N_MESSENGER.personalMissionText

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.I18N_MESSENGER.server_error_user_room_creation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.IChatError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTitle", 
    "isModal"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatMessage"
  ]
}

### messenger.proto.xmpp.errors.IChatError.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.IChatError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.IChatError.isModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.IChatError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.IQHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getFilterString"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

### messenger.proto.xmpp.errors.IQHandler.getFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.IQHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/shared_handlers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.ProxyHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getFilterString"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

### messenger.proto.xmpp.errors.ProxyHandler.getFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.ProxyHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/shared_handlers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.ServerActionError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_action", 
    "getActionID", 
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.xmpp.errors.StanzaConditionError"
  ]
}

### messenger.proto.xmpp.errors.ServerActionError.getActionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.ServerActionError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.ServerActionError.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.ServerActionError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.ServerUserRoomCreationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_error", 
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatError"
  ]
}

### messenger.proto.xmpp.errors.ServerUserRoomCreationError.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.ServerUserRoomCreationError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.StanzaConditionError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_condition", 
    "getCondition", 
    "getErrorType", 
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatError"
  ]
}

### messenger.proto.xmpp.errors.StanzaConditionError.getCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.StanzaConditionError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.StanzaConditionError.getErrorType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.StanzaConditionError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.StanzaConditionError.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.StanzaConditionError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.StanzaErrorExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.errors.StanzaErrorExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.StanzaErrorExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/error.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.StanzaErrorExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.StanzaErrorExtension", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/error.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.WgErrorExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.errors.WgErrorExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.WgErrorExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/error.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.WgErrorExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors.WgErrorExtension", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/error.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors._ChannelErrorID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getI18nKey", 
    "getName"
  ], 
  "bases": [
    "messenger.proto.shared_errors.I18nErrorID"
  ]
}

### messenger.proto.xmpp.errors._ChannelErrorID.getI18nKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors._ChannelErrorID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors._ChannelErrorID.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors._ChannelErrorID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors._ContactErrorID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getI18nKey", 
    "getName"
  ], 
  "bases": [
    "messenger.proto.shared_errors.I18nErrorID"
  ]
}

### messenger.proto.xmpp.errors._ContactErrorID.getI18nKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors._ContactErrorID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors._ContactErrorID.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors._ContactErrorID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors._LimitErrorID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getI18nKey", 
    "getName"
  ], 
  "bases": [
    "messenger.proto.shared_errors.I18nErrorID"
  ]
}

### messenger.proto.xmpp.errors._LimitErrorID.getI18nKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors._LimitErrorID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors._LimitErrorID.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors._LimitErrorID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors._UserRoomCreationErrorID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getI18nKey", 
    "getName"
  ], 
  "bases": [
    "messenger.proto.shared_errors.I18nErrorID"
  ]
}

### messenger.proto.xmpp.errors._UserRoomCreationErrorID.getI18nKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors._UserRoomCreationErrorID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors._UserRoomCreationErrorID.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.errors._UserRoomCreationErrorID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.createChatBanError

- Kind: function
- Signature: (banInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "banInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.createServerActionIQError

- Kind: function
- Signature: (actionID, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "actionID", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.createServerActionMessageError

- Kind: function
- Signature: (actionID, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "actionID", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.createServerActionPresenceError

- Kind: function
- Signature: (actionID, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "actionID", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.createServerIQError

- Kind: function
- Signature: (pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.createServerMessageError

- Kind: function
- Signature: (pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.createServerPresenceError

- Kind: function
- Signature: (pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.errors.createServerUserRoomCreationIQError

- Kind: function
- Signature: (pyGlooxTag, roomName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "pyGlooxTag", 
      "roomName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 171, 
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

- messenger.proto.xmpp.errors.CLIENT_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.errors.CLIENT_ERROR_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.errors.ClientActionError — DECLARES_METHOD → messenger.proto.xmpp.errors.ClientActionError.createAction (Runtime class dictionary)
- messenger.proto.xmpp.errors.ClientActionError — DECLARES_METHOD → messenger.proto.xmpp.errors.ClientActionError.getActionID (Runtime class dictionary)
- messenger.proto.xmpp.errors.ClientActionError — DECLARES_METHOD → messenger.proto.xmpp.errors.ClientActionError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.errors.ClientActionError — INHERITS → messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.errors.ClientChannelError — DECLARES_METHOD → messenger.proto.xmpp.errors.ClientChannelError.createError (Runtime class dictionary)
- messenger.proto.xmpp.errors.ClientChannelError — INHERITS → messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.errors.ClientContactError — DECLARES_METHOD → messenger.proto.xmpp.errors.ClientContactError.createError (Runtime class dictionary)
- messenger.proto.xmpp.errors.ClientContactError — INHERITS → messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.errors.ClientIntLimitError — DECLARES_METHOD → messenger.proto.xmpp.errors.ClientIntLimitError.createError (Runtime class dictionary)
- messenger.proto.xmpp.errors.ClientIntLimitError — INHERITS → messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.errors.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.xmpp.errors.I18N_MESSENGER.chat_action (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.xmpp.errors.I18N_MESSENGER.chat_error (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.xmpp.errors.I18N_MESSENGER.client_action (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.xmpp.errors.I18N_MESSENGER.client_error_channel (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.xmpp.errors.I18N_MESSENGER.client_error_contact (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.xmpp.errors.I18N_MESSENGER.client_error_limit (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.xmpp.errors.I18N_MESSENGER.client_error_shared (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.xmpp.errors.I18N_MESSENGER.command_success (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.xmpp.errors.I18N_MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.xmpp.errors.I18N_MESSENGER.listview_emptylist (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.xmpp.errors.I18N_MESSENGER.personalMissionText (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.xmpp.errors.I18N_MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.errors.IChatError — DECLARES_METHOD → messenger.proto.xmpp.errors.IChatError.getTitle (Runtime class dictionary)
- messenger.proto.xmpp.errors.IChatError — DECLARES_METHOD → messenger.proto.xmpp.errors.IChatError.isModal (Runtime class dictionary)
- messenger.proto.xmpp.errors.IChatError — INHERITS → messenger.proto.interfaces.IChatMessage (Runtime class __bases__)
- messenger.proto.xmpp.errors.IQHandler — DECLARES_METHOD → messenger.proto.xmpp.errors.IQHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.errors.IQHandler — INHERITS → messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.errors.ProxyHandler — DECLARES_METHOD → messenger.proto.xmpp.errors.ProxyHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.errors.ProxyHandler — INHERITS → messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.errors.ServerActionError — DECLARES_METHOD → messenger.proto.xmpp.errors.ServerActionError.getActionID (Runtime class dictionary)
- messenger.proto.xmpp.errors.ServerActionError — DECLARES_METHOD → messenger.proto.xmpp.errors.ServerActionError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.errors.ServerActionError — INHERITS → messenger.proto.xmpp.errors.StanzaConditionError (Runtime class __bases__)
- messenger.proto.xmpp.errors.ServerUserRoomCreationError — DECLARES_METHOD → messenger.proto.xmpp.errors.ServerUserRoomCreationError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.errors.ServerUserRoomCreationError — INHERITS → messenger.proto.interfaces.IChatError (Runtime class __bases__)
- messenger.proto.xmpp.errors.StanzaConditionError — DECLARES_METHOD → messenger.proto.xmpp.errors.StanzaConditionError.getCondition (Runtime class dictionary)
- messenger.proto.xmpp.errors.StanzaConditionError — DECLARES_METHOD → messenger.proto.xmpp.errors.StanzaConditionError.getErrorType (Runtime class dictionary)
- messenger.proto.xmpp.errors.StanzaConditionError — DECLARES_METHOD → messenger.proto.xmpp.errors.StanzaConditionError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.errors.StanzaConditionError — INHERITS → messenger.proto.interfaces.IChatError (Runtime class __bases__)
- messenger.proto.xmpp.errors.StanzaErrorExtension — DECLARES_METHOD → messenger.proto.xmpp.errors.StanzaErrorExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.errors.StanzaErrorExtension — DECLARES_METHOD → messenger.proto.xmpp.errors.StanzaErrorExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.errors.StanzaErrorExtension — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.errors.WgErrorExtension — DECLARES_METHOD → messenger.proto.xmpp.errors.WgErrorExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.errors.WgErrorExtension — DECLARES_METHOD → messenger.proto.xmpp.errors.WgErrorExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.errors.WgErrorExtension — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.errors._ChannelErrorID — DECLARES_METHOD → messenger.proto.xmpp.errors._ChannelErrorID.getI18nKey (Runtime class dictionary)
- messenger.proto.xmpp.errors._ChannelErrorID — DECLARES_METHOD → messenger.proto.xmpp.errors._ChannelErrorID.getName (Runtime class dictionary)
- messenger.proto.xmpp.errors._ChannelErrorID — INHERITS → messenger.proto.shared_errors.I18nErrorID (Runtime class __bases__)
- messenger.proto.xmpp.errors._ContactErrorID — DECLARES_METHOD → messenger.proto.xmpp.errors._ContactErrorID.getI18nKey (Runtime class dictionary)
- messenger.proto.xmpp.errors._ContactErrorID — DECLARES_METHOD → messenger.proto.xmpp.errors._ContactErrorID.getName (Runtime class dictionary)
- messenger.proto.xmpp.errors._ContactErrorID — INHERITS → messenger.proto.shared_errors.I18nErrorID (Runtime class __bases__)
- messenger.proto.xmpp.errors._LimitErrorID — DECLARES_METHOD → messenger.proto.xmpp.errors._LimitErrorID.getI18nKey (Runtime class dictionary)
- messenger.proto.xmpp.errors._LimitErrorID — DECLARES_METHOD → messenger.proto.xmpp.errors._LimitErrorID.getName (Runtime class dictionary)
- messenger.proto.xmpp.errors._LimitErrorID — INHERITS → messenger.proto.shared_errors.I18nErrorID (Runtime class __bases__)
- messenger.proto.xmpp.errors._UserRoomCreationErrorID — DECLARES_METHOD → messenger.proto.xmpp.errors._UserRoomCreationErrorID.getI18nKey (Runtime class dictionary)
- messenger.proto.xmpp.errors._UserRoomCreationErrorID — DECLARES_METHOD → messenger.proto.xmpp.errors._UserRoomCreationErrorID.getName (Runtime class dictionary)
- messenger.proto.xmpp.errors._UserRoomCreationErrorID — INHERITS → messenger.proto.shared_errors.I18nErrorID (Runtime class __bases__)
- messenger.proto.xmpp.errors — IMPORTS → helpers.i18n (Runtime module namespace reference)
- messenger.proto.xmpp.errors — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- messenger.proto.xmpp.errors — IMPORTS → messenger.proto.shared_errors (Runtime module namespace reference)
- messenger.proto.xmpp.errors — IMPORTS → messenger.proto.xmpp.xmpp_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:13Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 63 relationships.
