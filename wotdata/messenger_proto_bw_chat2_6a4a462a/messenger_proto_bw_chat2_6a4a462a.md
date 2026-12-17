# messenger.proto.bw_chat2 runtime API

- Module: messenger.proto.bw_chat2
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:31Z
- Symbols: 95
- Resources: 0

## Runtime symbols

### messenger.proto.bw_chat2

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BWChatProvider", 
    "BWProtoPlugin", 
    "BWServerSettings", 
    "IProtoPlugin", 
    "MESSENGER_SCOPE", 
    "PROTO_TYPE", 
    "UsersHandler", 
    "VOIPChatController", 
    "VOIPChatProvider", 
    "absolute_import", 
    "admin_chat_cmd", 
    "battle_chat_cmd", 
    "chat_handlers", 
    "entities", 
    "errors", 
    "find_criteria", 
    "g_messengerEvents", 
    "g_settings", 
    "limits", 
    "provider", 
    "search_processor", 
    "unit_chat_cmd", 
    "wrappers"
  ]
}

### messenger.proto.bw_chat2.BWChatProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_BWChatProvider__addActionToQueue", 
    "_BWChatProvider__battleCmdCooldowns", 
    "_BWChatProvider__coolDown", 
    "_BWChatProvider__getCooldownTime", 
    "_BWChatProvider__handlers", 
    "_BWChatProvider__idGen", 
    "_BWChatProvider__isCooldownInProcess", 
    "_BWChatProvider__isEnabled", 
    "_BWChatProvider__msgFilters", 
    "_BWChatProvider__queue", 
    "_BWChatProvider__replayHelper", 
    "_BWChatProvider__sendAction", 
    "_BWChatProvider__sendActionsFromQueue", 
    "_BWChatProvider__shouldShowErrorMessage", 
    "clear", 
    "clearActionCoolDown", 
    "clearBattleActionCoolDown", 
    "doAction", 
    "filterInMessage", 
    "filterOutMessage", 
    "getActionCooldownData", 
    "goToReplay", 
    "isActionInCoolDown", 
    "onActionReceived", 
    "registerHandler", 
    "setActionCoolDown", 
    "setBattleActionCoolDown", 
    "setEnable", 
    "setFilters", 
    "unregisterHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__addActionToQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "actionID", 
      "reqID", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__getCooldownTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionID", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__isCooldownInProcess

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionID", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__sendAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "actionID", 
      "reqID", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__sendActionsFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__shouldShowErrorMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionID", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider.clearActionCoolDown

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider.clearBattleActionCoolDown

- Kind: method
- Signature: (self, requestID, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "actionID", 
      "args", 
      "response", 
      "skipCoolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider.filterInMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider.filterOutMessage

- Kind: method
- Signature: (self, text, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "text", 
      "limits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider.getActionCooldownData

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider.goToReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider.isActionInCoolDown

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider.onActionReceived

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "actionID", 
      "reqID", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider.registerHandler

- Kind: method
- Signature: (self, actionID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider.setActionCoolDown

- Kind: method
- Signature: (self, actionID, coolDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider.setBattleActionCoolDown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "reqID", 
      "actionID", 
      "targetID", 
      "cooldownConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider.setEnable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider.setFilters

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msgFilterChain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWChatProvider.unregisterHandler

- Kind: method
- Signature: (self, actionID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWProtoPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_BWProtoPlugin__adminChat", 
    "_BWProtoPlugin__arenaChat", 
    "_BWProtoPlugin__battleCmd", 
    "_BWProtoPlugin__isConnected", 
    "_BWProtoPlugin__provider", 
    "_BWProtoPlugin__unitChat", 
    "_BWProtoPlugin__users", 
    "_BWProtoPlugin__voipCtrl", 
    "_BWProtoPlugin__voipProvider", 
    "adminChat", 
    "arenaChat", 
    "battleCmd", 
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "isConnected", 
    "onActionReceived", 
    "provider", 
    "setFilters", 
    "unitChat", 
    "users", 
    "view", 
    "voipController", 
    "voipProvider"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

### messenger.proto.bw_chat2.BWProtoPlugin.adminChat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

### messenger.proto.bw_chat2.BWProtoPlugin.arenaChat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

### messenger.proto.bw_chat2.BWProtoPlugin.battleCmd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

### messenger.proto.bw_chat2.BWProtoPlugin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/__init__.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWProtoPlugin.connect

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/__init__.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWProtoPlugin.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/__init__.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWProtoPlugin.goToReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/__init__.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWProtoPlugin.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/__init__.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWProtoPlugin.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/__init__.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWProtoPlugin.onActionReceived

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "actionID", 
      "reqID", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/__init__.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWProtoPlugin.provider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

### messenger.proto.bw_chat2.BWProtoPlugin.setFilters

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msgFilterChain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/__init__.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWProtoPlugin.unitChat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

### messenger.proto.bw_chat2.BWProtoPlugin.users

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

### messenger.proto.bw_chat2.BWProtoPlugin.view

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/__init__.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWProtoPlugin.voipController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

### messenger.proto.bw_chat2.BWProtoPlugin.voipProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

### messenger.proto.bw_chat2.IProtoPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "isConnected", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.IProtoPlugin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.IProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.IProtoPlugin.connect

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.IProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.IProtoPlugin.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.IProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.IProtoPlugin.goToReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.IProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.IProtoPlugin.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.IProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.IProtoPlugin.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.IProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.IProtoPlugin.setFilters

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.IProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msgFilterChain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.IProtoPlugin.view

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.IProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.MESSENGER_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY", 
    "LOGIN", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.PROTO_TYPE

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

### messenger.proto.bw_chat2.UsersHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_onResponseFailure", 
    "_onResponseSuccess", 
    "clear", 
    "findUsers", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.provider.ResponseDictHandler"
  ]
}

### messenger.proto.bw_chat2.UsersHandler._onResponseFailure

- Kind: method
- Signature: (self, ids, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ids", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/UsersHandler.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.UsersHandler._onResponseSuccess

- Kind: method
- Signature: (self, ids, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ids", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/UsersHandler.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.UsersHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/UsersHandler.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.UsersHandler.findUsers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "namePattern", 
      "searchOnlineOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/UsersHandler.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_VOIPChatController__applyUserSettings", 
    "_VOIPChatController__callbacks", 
    "_VOIPChatController__captureDevicesCallbacks", 
    "_VOIPChatController__captureDevicesResponse", 
    "_VOIPChatController__failedResponse", 
    "_VOIPChatController__initResponse", 
    "_VOIPChatController__initialize", 
    "_VOIPChatController__initializeSettings", 
    "_VOIPChatController__onCaptureDeviceSet", 
    "_VOIPChatController__onJoinedChannel", 
    "_VOIPChatController__onLeftChannel", 
    "_VOIPChatController__onPlayerSpeaking", 
    "_VOIPChatController__onToggleChannelEnabled", 
    "_VOIPChatController__showMessage", 
    "enableCurrentChannel", 
    "invalidateInitialization", 
    "invalidateMicrophoneMute", 
    "isCurrentChannelEnabled", 
    "isPlayerSpeaking", 
    "isReady", 
    "isVOIPEnabled", 
    "isVivox", 
    "requestCaptureDevices", 
    "setMicrophoneMute", 
    "settingsCore", 
    "start", 
    "stop"
  ], 
  "bases": [
    "messenger.proto.interfaces.IVOIPChatController"
  ]
}

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__applyUserSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__captureDevicesResponse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__failedResponse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__initResponse

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__initialize

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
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

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__initializeSettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onCaptureDeviceSet

- Kind: method
- Signature: (self, deviceName, success)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "deviceName", 
      "success"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onJoinedChannel

- Kind: method
- Signature: (self, channel, isTestChannel, isRejoin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "channel", 
      "isTestChannel", 
      "isRejoin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onLeftChannel

- Kind: method
- Signature: (self, channel, wasTestChannel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channel", 
      "wasTestChannel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onPlayerSpeaking

- Kind: method
- Signature: (self, accountDBID, isSpeak)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountDBID", 
      "isSpeak"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onToggleChannelEnabled

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__showMessage

- Kind: method
- Signature: (enable, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "enable", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.enableCurrentChannel

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.invalidateInitialization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.invalidateMicrophoneMute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.isCurrentChannelEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.isPlayerSpeaking

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.isVivox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.requestCaptureDevices

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw_chat2.VOIPChatController.setMicrophoneMute

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isMuted", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatProvider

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

### messenger.proto.bw_chat2.VOIPChatProvider._VOIPChatProvider__onChannelAvailable

- Kind: method
- Signature: (self, _, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider", 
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

### messenger.proto.bw_chat2.VOIPChatProvider._VOIPChatProvider__onChannelLost

- Kind: method
- Signature: (self, ids, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider", 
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

### messenger.proto.bw_chat2.VOIPChatProvider._onResponseFailure

- Kind: method
- Signature: (self, ids, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider", 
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

### messenger.proto.bw_chat2.VOIPChatProvider._onResponseSuccess

- Kind: method
- Signature: (self, ids, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider", 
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

### messenger.proto.bw_chat2.VOIPChatProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider", 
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

### messenger.proto.bw_chat2.VOIPChatProvider.getChannelParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider", 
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

### messenger.proto.bw_chat2.VOIPChatProvider.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider", 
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

### messenger.proto.bw_chat2.VOIPChatProvider.logVivoxLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider", 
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

### messenger.proto.bw_chat2.VOIPChatProvider.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider", 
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

### messenger.proto.bw_chat2.VOIPChatProvider.requestCredentials

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider", 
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

### messenger.proto.bw_chat2.VOIPChatProvider.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__addActionToQueue (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__getCooldownTime (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__isCooldownInProcess (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__sendAction (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__sendActionsFromQueue (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__shouldShowErrorMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider.clearActionCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider.clearBattleActionCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider.doAction (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider.filterInMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider.filterOutMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider.getActionCooldownData (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider.goToReplay (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider.isActionInCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider.onActionReceived (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider.registerHandler (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider.setActionCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider.setBattleActionCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider.setEnable (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider.setFilters (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.BWChatProvider.unregisterHandler (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw_chat2.BWProtoPlugin.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw_chat2.BWProtoPlugin.connect (Runtime class dictionary)
- messenger.proto.bw_chat2.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw_chat2.BWProtoPlugin.disconnect (Runtime class dictionary)
- messenger.proto.bw_chat2.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw_chat2.BWProtoPlugin.goToReplay (Runtime class dictionary)
- messenger.proto.bw_chat2.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw_chat2.BWProtoPlugin.init (Runtime class dictionary)
- messenger.proto.bw_chat2.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw_chat2.BWProtoPlugin.isConnected (Runtime class dictionary)
- messenger.proto.bw_chat2.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw_chat2.BWProtoPlugin.onActionReceived (Runtime class dictionary)
- messenger.proto.bw_chat2.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw_chat2.BWProtoPlugin.setFilters (Runtime class dictionary)
- messenger.proto.bw_chat2.BWProtoPlugin — DECLARES_METHOD → messenger.proto.bw_chat2.BWProtoPlugin.view (Runtime class dictionary)
- messenger.proto.bw_chat2.BWProtoPlugin — DECLARES_PROPERTY → messenger.proto.bw_chat2.BWProtoPlugin.adminChat (Runtime property descriptor)
- messenger.proto.bw_chat2.BWProtoPlugin — DECLARES_PROPERTY → messenger.proto.bw_chat2.BWProtoPlugin.arenaChat (Runtime property descriptor)
- messenger.proto.bw_chat2.BWProtoPlugin — DECLARES_PROPERTY → messenger.proto.bw_chat2.BWProtoPlugin.battleCmd (Runtime property descriptor)
- messenger.proto.bw_chat2.BWProtoPlugin — DECLARES_PROPERTY → messenger.proto.bw_chat2.BWProtoPlugin.provider (Runtime property descriptor)
- messenger.proto.bw_chat2.BWProtoPlugin — DECLARES_PROPERTY → messenger.proto.bw_chat2.BWProtoPlugin.unitChat (Runtime property descriptor)
- messenger.proto.bw_chat2.BWProtoPlugin — DECLARES_PROPERTY → messenger.proto.bw_chat2.BWProtoPlugin.users (Runtime property descriptor)
- messenger.proto.bw_chat2.BWProtoPlugin — DECLARES_PROPERTY → messenger.proto.bw_chat2.BWProtoPlugin.voipController (Runtime property descriptor)
- messenger.proto.bw_chat2.BWProtoPlugin — DECLARES_PROPERTY → messenger.proto.bw_chat2.BWProtoPlugin.voipProvider (Runtime property descriptor)
- messenger.proto.bw_chat2.BWProtoPlugin — INHERITS → messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.bw_chat2.IProtoPlugin — DECLARES_METHOD → messenger.proto.bw_chat2.IProtoPlugin.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.IProtoPlugin — DECLARES_METHOD → messenger.proto.bw_chat2.IProtoPlugin.connect (Runtime class dictionary)
- messenger.proto.bw_chat2.IProtoPlugin — DECLARES_METHOD → messenger.proto.bw_chat2.IProtoPlugin.disconnect (Runtime class dictionary)
- messenger.proto.bw_chat2.IProtoPlugin — DECLARES_METHOD → messenger.proto.bw_chat2.IProtoPlugin.goToReplay (Runtime class dictionary)
- messenger.proto.bw_chat2.IProtoPlugin — DECLARES_METHOD → messenger.proto.bw_chat2.IProtoPlugin.init (Runtime class dictionary)
- messenger.proto.bw_chat2.IProtoPlugin — DECLARES_METHOD → messenger.proto.bw_chat2.IProtoPlugin.isConnected (Runtime class dictionary)
- messenger.proto.bw_chat2.IProtoPlugin — DECLARES_METHOD → messenger.proto.bw_chat2.IProtoPlugin.setFilters (Runtime class dictionary)
- messenger.proto.bw_chat2.IProtoPlugin — DECLARES_METHOD → messenger.proto.bw_chat2.IProtoPlugin.view (Runtime class dictionary)
- messenger.proto.bw_chat2.IProtoPlugin — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.MESSENGER_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.UsersHandler — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler._onResponseFailure (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler._onResponseSuccess (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler — DECLARES_METHOD → messenger.proto.bw_chat2.UsersHandler.findUsers (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler — INHERITS → messenger.proto.bw_chat2.provider.ResponseDictHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__applyUserSettings (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__captureDevicesResponse (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__failedResponse (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__initResponse (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__initialize (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__initializeSettings (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onCaptureDeviceSet (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onJoinedChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onLeftChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onPlayerSpeaking (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onToggleChannelEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__showMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.enableCurrentChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.invalidateInitialization (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.invalidateMicrophoneMute (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.isCurrentChannelEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.isPlayerSpeaking (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.isReady (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.isVOIPEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.isVivox (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.requestCaptureDevices (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.setMicrophoneMute (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.start (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.stop (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController — INHERITS → messenger.proto.interfaces.IVOIPChatController (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider._VOIPChatProvider__onChannelAvailable (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider._VOIPChatProvider__onChannelLost (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider._onResponseFailure (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider._onResponseSuccess (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.getChannelParams (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.leave (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.logVivoxLogin (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.registerHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.requestCredentials (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatProvider.unregisterHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider — INHERITS → messenger.proto.bw_chat2.provider.ResponseDictHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatProvider — INHERITS → messenger.proto.interfaces.IVOIPChatProvider (Runtime class __bases__)
- messenger.proto.bw_chat2 — IMPORTS → messenger.proto.bw_chat2.BWServerSettings (Runtime module namespace reference)
- messenger.proto.bw_chat2 — IMPORTS → messenger.proto.bw_chat2.admin_chat_cmd (Runtime module namespace reference)
- messenger.proto.bw_chat2 — IMPORTS → messenger.proto.bw_chat2.battle_chat_cmd (Runtime module namespace reference)
- messenger.proto.bw_chat2 — IMPORTS → messenger.proto.bw_chat2.chat_handlers (Runtime module namespace reference)
- messenger.proto.bw_chat2 — IMPORTS → messenger.proto.bw_chat2.entities (Runtime module namespace reference)
- messenger.proto.bw_chat2 — IMPORTS → messenger.proto.bw_chat2.errors (Runtime module namespace reference)
- messenger.proto.bw_chat2 — IMPORTS → messenger.proto.bw_chat2.find_criteria (Runtime module namespace reference)
- messenger.proto.bw_chat2 — IMPORTS → messenger.proto.bw_chat2.limits (Runtime module namespace reference)
- messenger.proto.bw_chat2 — IMPORTS → messenger.proto.bw_chat2.provider (Runtime module namespace reference)
- messenger.proto.bw_chat2 — IMPORTS → messenger.proto.bw_chat2.search_processor (Runtime module namespace reference)
- messenger.proto.bw_chat2 — IMPORTS → messenger.proto.bw_chat2.unit_chat_cmd (Runtime module namespace reference)
- messenger.proto.bw_chat2 — IMPORTS → messenger.proto.bw_chat2.wrappers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:31Z | runtime_introspection | Read-only REPL inventory: 95 symbols and 107 relationships.
