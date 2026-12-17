# messenger.gui.Scaleform.data.search_data_providers runtime API

- Module: messenger.gui.Scaleform.data.search_data_providers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:43Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.data.search_data_providers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ContactConverter", 
    "DAAPIDataProvider", 
    "ISearchHandler", 
    "LOG_DEBUG", 
    "MESSENGER", 
    "SearchChannelsDataProvider", 
    "SearchChannelsProcessor", 
    "SearchDataProvider", 
    "SearchUsersDataProvider", 
    "SearchUsersProcessor", 
    "SystemMessages", 
    "absolute_import", 
    "g_messengerEvents"
  ]
}

### messenger.gui.Scaleform.data.search_data_providers.ContactConverter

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

### messenger.gui.Scaleform.data.search_data_providers.ContactConverter._getColors

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.ContactConverter", 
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

### messenger.gui.Scaleform.data.search_data_providers.ContactConverter.getColor

- Kind: method
- Signature: (cls, tags, isOnline)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.ContactConverter", 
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

### messenger.gui.Scaleform.data.search_data_providers.ContactConverter.getGuiResourceID

- Kind: method
- Signature: (cls, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.ContactConverter", 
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

### messenger.gui.Scaleform.data.search_data_providers.ContactConverter.getIcons

- Kind: method
- Signature: (cls, tags, note)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.ContactConverter", 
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

### messenger.gui.Scaleform.data.search_data_providers.ContactConverter.makeBaseUserProps

- Kind: method
- Signature: (cls, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.ContactConverter", 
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

### messenger.gui.Scaleform.data.search_data_providers.ContactConverter.makeIconTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.ContactConverter", 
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

### messenger.gui.Scaleform.data.search_data_providers.ContactConverter.makeVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.ContactConverter", 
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

### messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_dispose", 
    "buildList", 
    "clearItemWrapper", 
    "collection", 
    "emptyItem", 
    "lengthHandler", 
    "pyLength", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "refresh", 
    "requestItemAtHandler", 
    "requestItemRangeHandler", 
    "setItemWrapper"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
  ]
}

### messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.buildList

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.clearItemWrapper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider"
}

### messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.lengthHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.pyLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.pyRequestItemAt

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.pyRequestItemRange

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider", 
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
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.requestItemAtHandler

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.requestItemRangeHandler

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider", 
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
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.setItemWrapper

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wrapper"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.ISearchHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onExcludeFromSearch", 
    "onSearchComplete", 
    "onSearchFailed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.search_data_providers.ISearchHandler.onExcludeFromSearch

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.ISearchHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.ISearchHandler.onSearchComplete

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.ISearchHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.ISearchHandler.onSearchFailed

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.ISearchHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.gui.Scaleform.data.search_data_providers.MESSENGER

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
  

### messenger.gui.Scaleform.data.search_data_providers.MESSENGER.chat_action

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.MESSENGER", 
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

### messenger.gui.Scaleform.data.search_data_providers.MESSENGER.chat_error

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.MESSENGER", 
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

### messenger.gui.Scaleform.data.search_data_providers.MESSENGER.client_action

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.MESSENGER", 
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

### messenger.gui.Scaleform.data.search_data_providers.MESSENGER.client_error_channel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.MESSENGER", 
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

### messenger.gui.Scaleform.data.search_data_providers.MESSENGER.client_error_contact

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.MESSENGER", 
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

### messenger.gui.Scaleform.data.search_data_providers.MESSENGER.client_error_limit

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.MESSENGER", 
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

### messenger.gui.Scaleform.data.search_data_providers.MESSENGER.client_error_shared

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.MESSENGER", 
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

### messenger.gui.Scaleform.data.search_data_providers.MESSENGER.command_success

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.MESSENGER", 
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

### messenger.gui.Scaleform.data.search_data_providers.MESSENGER.currencyUpdateSelect

- Kind: method
- Signature: (cls, operationName, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.MESSENGER", 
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

### messenger.gui.Scaleform.data.search_data_providers.MESSENGER.listview_emptylist

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.MESSENGER", 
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

### messenger.gui.Scaleform.data.search_data_providers.MESSENGER.personalMissionText

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.MESSENGER", 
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

### messenger.gui.Scaleform.data.search_data_providers.MESSENGER.server_error_user_room_creation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.MESSENGER", 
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

### messenger.gui.Scaleform.data.search_data_providers.SearchChannelsDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "buildList", 
    "emptyItem", 
    "onExcludeFromSearch"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider"
  ]
}

### messenger.gui.Scaleform.data.search_data_providers.SearchChannelsDataProvider.buildList

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchChannelsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/search_data_providers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchChannelsDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchChannelsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/search_data_providers.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchChannelsDataProvider.onExcludeFromSearch

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchChannelsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/search_data_providers.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_SearchChannelsProcessor__cm_onChannelExcludeFromSearch", 
    "_SearchChannelsProcessor__cm_onSearchTokenComplete", 
    "_SearchChannelsProcessor__cm_onSearchTokenFailed", 
    "find", 
    "fini", 
    "getChatCommand", 
    "getSearchCoolDown", 
    "getSearchResultLimit", 
    "init", 
    "isInCooldown", 
    "proto"
  ], 
  "bases": [
    "messenger.proto.search_processor.SearchProcessor"
  ]
}

### messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor._SearchChannelsProcessor__cm_onChannelExcludeFromSearch

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor._SearchChannelsProcessor__cm_onSearchTokenComplete

- Kind: method
- Signature: (self, requestID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor._SearchChannelsProcessor__cm_onSearchTokenFailed

- Kind: method
- Signature: (self, requestID, actionResponse, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "actionResponse", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor.find

- Kind: method
- Signature: (self, token, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor.getChatCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor.getSearchCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor.getSearchResultLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor.isInCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "collection", 
    "find", 
    "fini", 
    "init", 
    "onSearchComplete", 
    "onSearchFailed", 
    "processor"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider", 
    "messenger.proto.interfaces.ISearchHandler"
  ]
}

### messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider"
}

### messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider.find

- Kind: method
- Signature: (self, token, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/search_data_providers.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/search_data_providers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flashObject", 
      "exHandlers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/search_data_providers.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider.onSearchComplete

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/search_data_providers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider.onSearchFailed

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/search_data_providers.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider.processor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider"
}

### messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SearchUsersDataProvider__onUserActionReceived", 
    "_SearchUsersDataProvider__onUserStatusUpdated", 
    "_SearchUsersDataProvider__updateUserInSearch", 
    "_getSearchSortKey", 
    "buildList", 
    "emptyItem", 
    "fini", 
    "init"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider"
  ]
}

### messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider._SearchUsersDataProvider__onUserActionReceived

- Kind: method
- Signature: (self, _, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "user", 
      "shadowMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/search_data_providers.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider._SearchUsersDataProvider__onUserStatusUpdated

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/search_data_providers.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider._SearchUsersDataProvider__updateUserInSearch

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/search_data_providers.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider._getSearchSortKey

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/search_data_providers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider.buildList

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/search_data_providers.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/search_data_providers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/search_data_providers.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flashObject", 
      "exHandlers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/search_data_providers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SearchUsersProcessor__um_onSearchTokenComplete", 
    "_SearchUsersProcessor__um_onSearchTokenFailed", 
    "find", 
    "fini", 
    "getSearchCoolDown", 
    "getSearchResultLimit", 
    "init", 
    "proto"
  ], 
  "bases": [
    "messenger.proto.search_processor.SearchProcessor"
  ]
}

### messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor._SearchUsersProcessor__um_onSearchTokenComplete

- Kind: method
- Signature: (self, requestID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/search_processor.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor._SearchUsersProcessor__um_onSearchTokenFailed

- Kind: method
- Signature: (self, requestID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/search_processor.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor.find

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "token", 
      "onlineMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/search_processor.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/search_processor.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor.getSearchCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/search_processor.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor.getSearchResultLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/search_processor.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/search_processor.py", 
    "first_line": 18, 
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

- messenger.gui.Scaleform.data.search_data_providers.ContactConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.ContactConverter._getColors (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.ContactConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.ContactConverter.getColor (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.ContactConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.ContactConverter.getGuiResourceID (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.ContactConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.ContactConverter.getIcons (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.ContactConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.ContactConverter.makeBaseUserProps (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.ContactConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.ContactConverter.makeIconTag (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.ContactConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.ContactConverter.makeVO (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.ContactConverter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider._dispose (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.buildList (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.clearItemWrapper (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.emptyItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.lengthHandler (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.pyLength (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.refresh (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.requestItemAtHandler (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.requestItemRangeHandler (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.setItemWrapper (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider.collection (Runtime property descriptor)
- messenger.gui.Scaleform.data.search_data_providers.DAAPIDataProvider — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule (Runtime class __bases__)
- messenger.gui.Scaleform.data.search_data_providers.ISearchHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.ISearchHandler.onExcludeFromSearch (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.ISearchHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.ISearchHandler.onSearchComplete (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.ISearchHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.ISearchHandler.onSearchFailed (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.ISearchHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.search_data_providers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.MESSENGER.chat_action (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.MESSENGER.chat_error (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.MESSENGER.client_action (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.MESSENGER.client_error_channel (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.MESSENGER.client_error_contact (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.MESSENGER.client_error_limit (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.MESSENGER.client_error_shared (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.MESSENGER.command_success (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.MESSENGER.listview_emptylist (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.MESSENGER.personalMissionText (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.MESSENGER — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.search_data_providers.SearchChannelsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchChannelsDataProvider.buildList (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchChannelsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchChannelsDataProvider.emptyItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchChannelsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchChannelsDataProvider.onExcludeFromSearch (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchChannelsDataProvider — INHERITS → messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider (Runtime class __bases__)
- messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor._SearchChannelsProcessor__cm_onChannelExcludeFromSearch (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor._SearchChannelsProcessor__cm_onSearchTokenComplete (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor._SearchChannelsProcessor__cm_onSearchTokenFailed (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor.find (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor.fini (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor.getChatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor.getSearchCoolDown (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor.getSearchResultLimit (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor.init (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor.isInCooldown (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchChannelsProcessor — INHERITS → messenger.proto.search_processor.SearchProcessor (Runtime class __bases__)
- messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider.find (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider.fini (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider.init (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider.onSearchComplete (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider.onSearchFailed (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider.collection (Runtime property descriptor)
- messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider.processor (Runtime property descriptor)
- messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider — INHERITS → messenger.proto.interfaces.ISearchHandler (Runtime class __bases__)
- messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider._SearchUsersDataProvider__onUserActionReceived (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider._SearchUsersDataProvider__onUserStatusUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider._SearchUsersDataProvider__updateUserInSearch (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider._getSearchSortKey (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider.buildList (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider.emptyItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider.fini (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider.init (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchUsersDataProvider — INHERITS → messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider (Runtime class __bases__)
- messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor._SearchUsersProcessor__um_onSearchTokenComplete (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor._SearchUsersProcessor__um_onSearchTokenFailed (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor.find (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor.fini (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor.getSearchCoolDown (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor.getSearchResultLimit (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor — DECLARES_METHOD → messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor.init (Runtime class dictionary)
- messenger.gui.Scaleform.data.search_data_providers.SearchUsersProcessor — INHERITS → messenger.proto.search_processor.SearchProcessor (Runtime class __bases__)
- messenger.gui.Scaleform.data.search_data_providers — IMPORTS → gui.SystemMessages (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:43Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 81 relationships.
