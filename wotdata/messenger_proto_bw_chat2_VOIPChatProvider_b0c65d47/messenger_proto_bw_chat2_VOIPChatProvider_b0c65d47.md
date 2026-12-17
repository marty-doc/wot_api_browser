# messenger.proto.bw_chat2.VOIPChatProvider runtime API

- Module: messenger.proto.bw_chat2.VOIPChatProvider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:46Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### messenger.proto.bw_chat2.VOIPChatProvider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "IVOIPChatProvider", 
    "LOG_NOTE", 
    "LOG_WARNING", 
    "VOIPChatProvider", 
    "_ACTIONS", 
    "_EMPTY_CHANNELS_PARAMS", 
    "_LIMITS", 
    "absolute_import", 
    "bw2_provider", 
    "errors", 
    "g_messengerEvents", 
    "messageArgs"
  ]
}

### messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getChannelParams", 
    "logVivoxLogin", 
    "requestCredentials"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider.getChannelParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider.logVivoxLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider.requestCredentials

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatProvider.LOG_NOTE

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
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw_chat2.VOIPChatProvider.LOG_WARNING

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

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_VOIPChatProvider__onChannelAvailable", 
    "_VOIPChatProvider__onChannelLost", 
    "_onResponseFailure", 
    "_onResponseSuccess", 
    "clear", 
    "getChannelParams", 
    "leave", 
    "logVivoxLogin", 
    "registerHandlers", 
    "requestCredentials", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.provider.ResponseDictHandler", 
    "messenger.proto.interfaces.IVOIPChatProvider"
  ]
}

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider._VOIPChatProvider__onChannelAvailable

- Kind: method
- Signature: (self, _, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatProvider.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider._VOIPChatProvider__onChannelLost

- Kind: method
- Signature: (self, ids, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ids", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatProvider.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider._onResponseFailure

- Kind: method
- Signature: (self, ids, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ids", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatProvider.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider._onResponseSuccess

- Kind: method
- Signature: (self, ids, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ids", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatProvider.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatProvider.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.getChannelParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatProvider.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatProvider.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.logVivoxLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatProvider.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatProvider.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.requestCredentials

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reset", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatProvider.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatProvider.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS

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

### messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.adminChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS", 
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

### messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.battleChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS", 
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

### messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.getActionName

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS", 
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

### messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.isBattleChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS", 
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

### messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.isChatActionSusceptibleToBan

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS", 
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

### messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.isRateLimitedBroadcastFromClient

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS", 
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

### messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.isUnitChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS", 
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

### messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.unitChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS", 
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

### messenger.proto.bw_chat2.VOIPChatProvider._LIMITS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ADMIN_COMMANDS_FROM_CLIENT_COOLDOWN_SEC", 
    "BATTLE_CHANNEL_MESSAGE_MAX_SIZE", 
    "BATTLE_CHAT_HISTORY_ON_SERVER_MAX_LEN", 
    "BROADCASTS_FROM_CLIENT_COOLDOWN_SEC", 
    "FIND_USERS_BY_NAME_MAX_RESULT_SIZE", 
    "FIND_USERS_BY_NAME_REQUEST_COOLDOWN_SEC", 
    "UNIT_CHANNEL_MESSAGE_MAX_SIZE", 
    "UNIT_CHAT_HISTORY_ON_SERVER_MAX_LEN", 
    "VOIP_CREDENTIALS_REQUEST_COOLDOWN_SEC"
  ], 
  "bases": []
}

### messenger.proto.bw_chat2.VOIPChatProvider.messageArgs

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider.getChannelParams (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider.logVivoxLogin (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider.requestCredentials (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider._VOIPChatProvider__onChannelAvailable (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider._VOIPChatProvider__onChannelLost (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider._onResponseFailure (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider._onResponseSuccess (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.getChannelParams (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.leave (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.logVivoxLogin (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.registerHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.requestCredentials (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.unregisterHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider — INHERITS → messenger.proto.bw_chat2.provider.ResponseDictHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider — INHERITS → messenger.proto.interfaces.IVOIPChatProvider (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.getActionName (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.isBattleChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.isUnitChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider — IMPORTS → messenger.proto.bw_chat2.errors (Runtime module namespace reference)
- messenger.proto.bw_chat2.VOIPChatProvider — IMPORTS → messenger.proto.bw_chat2.provider (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:46Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 27 relationships.
