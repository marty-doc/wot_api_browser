# messenger.proto.bw_chat2.admin_chat_cmd runtime API

- Module: messenger.proto.bw_chat2.admin_chat_cmd
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:32Z
- Symbols: 91
- Resources: 0

## Runtime symbols

### messenger.proto.bw_chat2.admin_chat_cmd

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "I18N_MESSENGER", 
    "LOG_WARNING", 
    "MESSENGER_COMMAND_TYPE", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "PlayerCtxStorage", 
    "ReprInjector", 
    "SoftException", 
    "_ACTIONS", 
    "_AVAILABLE_PARSERS", 
    "_AdminChatCommandDecorator", 
    "_AdminCommandI18nError", 
    "_ArgsParser", 
    "_COMMANDS_BY_NAMES", 
    "_ChatCommand", 
    "_ERRORS", 
    "_MAX_BAN_TIME", 
    "_ParsingError", 
    "_ParsingResult", 
    "_SimpleAdminCommandError", 
    "_TIME_LETTER_TO_MULTIPLIER", 
    "_UserBanArgsParser", 
    "_UserBanUnBanArgsParser", 
    "_UserUnBanArgsParser", 
    "absolute_import", 
    "basestring", 
    "getCommandFromLine", 
    "i18n", 
    "isAccountNameValid", 
    "long", 
    "makeDecorator", 
    "messageArgs", 
    "normalizedAccountName", 
    "parseCommandLine", 
    "unicode"
  ]
}

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER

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
  

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.chat_action

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER", 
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

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.chat_error

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER", 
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

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_action

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER", 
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

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_error_channel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER", 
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

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_error_contact

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER", 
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

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_error_limit

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER", 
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

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_error_shared

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER", 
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

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.command_success

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER", 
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

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.currencyUpdateSelect

- Kind: method
- Signature: (cls, operationName, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER", 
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

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.listview_emptylist

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER", 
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

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.personalMissionText

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER", 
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

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.server_error_user_room_creation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER", 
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

### messenger.proto.bw_chat2.admin_chat_cmd.LOG_WARNING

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

### messenger.proto.bw_chat2.admin_chat_cmd.MESSENGER_COMMAND_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ADMIN", 
    "BATTLE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.admin_chat_cmd.MessengerStorageDescriptor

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

### messenger.proto.bw_chat2.admin_chat_cmd.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.MessengerStorageDescriptor", 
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

### messenger.proto.bw_chat2.admin_chat_cmd.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_PlayerCtxStorage__accAttrs", 
    "_PlayerCtxStorage__banInfo", 
    "_PlayerCtxStorage__cachedItems", 
    "_PlayerCtxStorage__clanInfo", 
    "_PlayerCtxStorage__denunciations", 
    "_PlayerCtxStorage__eManager", 
    "_getCachedData", 
    "_setCachedData", 
    "addDenunciationFor", 
    "clear", 
    "getBanInfo", 
    "getCachedItem", 
    "getClanAbbrev", 
    "getClanDbID", 
    "getClanInfo", 
    "getClanRole", 
    "hasAnyDenunciationSubmitted", 
    "hasDenunciationFor", 
    "isBanned", 
    "isChatAdmin", 
    "isGameAdmin", 
    "onAccountAttrsChanged", 
    "onClanInfoChanged", 
    "onDenunciationsChanged", 
    "setAccountAttrs", 
    "setBanInfo", 
    "setCachedItem", 
    "setClanInfo"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.addDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "violatorID", 
      "topicID", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getBanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getCachedItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getClanRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Kind: method
- Signature: (self, violatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "violatorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.hasDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "violatorID", 
      "topicID", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.isBanned

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.isChatAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.isGameAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.setAccountAttrs

- Kind: method
- Signature: (self, accAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accAttrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.setBanInfo

- Kind: method
- Signature: (self, banInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "banInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.setCachedItem

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.setClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BROADCAST_BATTLE_MESSAGE", 
    "BROADCAST_UNIT_MESSAGE", 
    "CUSTOM_ACTION_ID", 
    "DEINIT_BATTLE_CHAT", 
    "DEINIT_UNIT_CHAT", 
    "ENTER_VOIP_CHANNEL", 
    "FIND_USERS_BY_NAME", 
    "GET_VOIP_CREDENTIALS", 
    "INIT_BATTLE_CHAT", 
    "INIT_UNIT_CHAT", 
    "LEAVE_VOIP_CHANNEL", 
    "LOG_VIVOX_LOGIN", 
    "ON_BATTLE_MESSAGE_BROADCAST", 
    "ON_UNIT_MESSAGE_BROADCAST", 
    "REINIT_BATTLE_CHAT", 
    "RESPONSE_FAILURE", 
    "RESPONSE_SUCCESS", 
    "_ADMIN_COMMAND_START_ID", 
    "_BATTLE_ACTION_END_ID", 
    "_BATTLE_ACTION_START_ID", 
    "_BATTLE_CHAT_COMMAND_START_ID", 
    "_UNIT_ACTION_END_ID", 
    "_UNIT_ACTION_START_ID", 
    "_UNIT_COMMAND_START_ID", 
    "adminChatCommandFromActionID", 
    "battleChatCommandFromActionID", 
    "getActionName", 
    "isBattleChatAction", 
    "isChatActionSusceptibleToBan", 
    "isRateLimitedBroadcastFromClient", 
    "isUnitChatAction", 
    "unitChatCommandFromActionID"
  ], 
  "bases": []
}

### messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.adminChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.battleChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.getActionName

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.isBattleChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.isChatActionSusceptibleToBan

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.isRateLimitedBroadcastFromClient

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.isUnitChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.unitChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_actionID", 
    "getCommandText", 
    "getCommandType", 
    "getID", 
    "getProtoType"
  ], 
  "bases": [
    "messenger.proto.entities._ChatCommand"
  ]
}

### messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator.getCommandText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/admin_chat_cmd.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator.getCommandType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/admin_chat_cmd.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/admin_chat_cmd.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/admin_chat_cmd.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._AdminCommandI18nError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.bw_chat2.errors._AdminCommandError"
  ]
}

### messenger.proto.bw_chat2.admin_chat_cmd._ArgsParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "parse_args", 
    "playerCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.admin_chat_cmd._ArgsParser.parse_args

- Kind: method
- Signature: (self, argsLine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ArgsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "argsLine"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/admin_chat_cmd.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_clientID", 
    "_protoData", 
    "getClientID", 
    "getCommandText", 
    "getCommandType", 
    "getProtoData", 
    "setClientID"
  ], 
  "bases": [
    "messenger.proto.entities.ChatEntity"
  ]
}

### messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.getCommandText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.getCommandType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.getProtoData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.setClientID

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._ERRORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CANNOT_BAN_ONESELF", 
    "COMMAND_IN_TEAM_COOLDOWN", 
    "CUSTOM_ERROR_ID", 
    "GENERIC_ERROR", 
    "IN_CHAT_BAN", 
    "IN_COOLDOWN", 
    "IS_BUSY", 
    "NOT_ALLOWED", 
    "NOT_READY", 
    "NO_ERROR", 
    "USER_NOT_FOUND", 
    "WRONG_ARGS", 
    "getErrorName"
  ], 
  "bases": []
}

### messenger.proto.bw_chat2.admin_chat_cmd._ERRORS.getErrorName

- Kind: method
- Signature: (errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ERRORS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "errorCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._MAX_BAN_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.bw_chat2.admin_chat_cmd._ParsingError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getError", 
    "hasError", 
    "i18nKey"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult"
  ]
}

### messenger.proto.bw_chat2.admin_chat_cmd._ParsingError.getError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ParsingError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/admin_chat_cmd.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._ParsingError.hasError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ParsingError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/admin_chat_cmd.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_next", 
    "args", 
    "getError", 
    "hasError", 
    "id", 
    "tail"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult._next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/admin_chat_cmd.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult.getError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/admin_chat_cmd.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult.hasError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/admin_chat_cmd.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._SimpleAdminCommandError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.bw_chat2.errors._AdminCommandError"
  ]
}

### messenger.proto.bw_chat2.admin_chat_cmd._UserBanArgsParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "parse_args"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser"
  ]
}

### messenger.proto.bw_chat2.admin_chat_cmd._UserBanArgsParser.parse_args

- Kind: method
- Signature: (self, argsLine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._UserBanArgsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "argsLine"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/admin_chat_cmd.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "parse_args"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.admin_chat_cmd._ArgsParser"
  ]
}

### messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser.parse_args

- Kind: method
- Signature: (self, argsLine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "argsLine"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/admin_chat_cmd.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd._UserUnBanArgsParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser"
  ]
}

### messenger.proto.bw_chat2.admin_chat_cmd.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.admin_chat_cmd.getCommandFromLine

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/admin_chat_cmd.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.isAccountNameValid

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "text", 
      "minLength"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "2"
    ], 
    "filename": "scripts/common/external_strings_utils.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.admin_chat_cmd.makeDecorator

- Kind: function
- Signature: (result, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "result", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/admin_chat_cmd.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.messageArgs

- Kind: function
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "int32Arg1", 
      "int64Arg1", 
      "floatArg1", 
      "strArg1", 
      "strArg2", 
      "int8Arg1"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "", 
      "", 
      "0"
    ], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.normalizedAccountName

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/external_strings_utils.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.parseCommandLine

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/admin_chat_cmd.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.admin_chat_cmd.unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.chat_action (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.chat_error (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_action (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_error_channel (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_error_contact (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_error_limit (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_error_shared (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.command_success (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.listview_emptylist (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.personalMissionText (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.MESSENGER_COMMAND_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.MessengerStorageDescriptor — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector.simple (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector.withParent (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.getActionName (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.isBattleChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.isUnitChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator.getCommandText (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator.getCommandType (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator.getID (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator.getProtoType (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator — INHERITS → messenger.proto.entities._ChatCommand (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._AdminCommandI18nError — INHERITS → messenger.proto.bw_chat2.errors._AdminCommandError (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._ArgsParser — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ArgsParser.parse_args (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ArgsParser — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.getClientID (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.getCommandText (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.getCommandType (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.getProtoData (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.setClientID (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand — INHERITS → messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._ERRORS — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ERRORS.getErrorName (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ParsingError — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ParsingError.getError (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ParsingError — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ParsingError.hasError (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ParsingError — INHERITS → messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult._next (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult.getError (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult.hasError (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._SimpleAdminCommandError — INHERITS → messenger.proto.bw_chat2.errors._AdminCommandError (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._UserBanArgsParser — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._UserBanArgsParser.parse_args (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._UserBanArgsParser — INHERITS → messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser — DECLARES_METHOD → messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser.parse_args (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser — INHERITS → messenger.proto.bw_chat2.admin_chat_cmd._ArgsParser (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._UserUnBanArgsParser — INHERITS → messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.long — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:32Z | runtime_introspection | Read-only REPL inventory: 91 symbols and 81 relationships.
