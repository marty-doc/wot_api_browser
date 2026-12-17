# messenger.proto.bw_chat2.provider runtime API

- Module: messenger.proto.bw_chat2.provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:41Z
- Symbols: 98
- Resources: 0

## Runtime symbols

### messenger.proto.bw_chat2.provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "ActionsHandler", 
    "BWChatProvider", 
    "BattleReplay", 
    "BigWorld", 
    "CHAT_COMMANDS_THAT_IGNORE_COOLDOWNS", 
    "CHAT_COMMAND_COOLDOWN_TYPE_IDS", 
    "CallbackDataNames", 
    "ChatProviderReplayHelper", 
    "Event", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "REQUEST_SCOPE", 
    "RequestCooldownManager", 
    "ResponseDictHandler", 
    "ResponseHandler", 
    "ResponseSeqHandler", 
    "SequenceIDGenerator", 
    "_ACTIONS", 
    "_ChatCooldownManager", 
    "absolute_import", 
    "addCoolDowns", 
    "areSenderCooldownsActive", 
    "createCoolDownError", 
    "decimal_round", 
    "defaultdict", 
    "deque", 
    "g_messengerEvents", 
    "messageArgs", 
    "transport", 
    "viewitems", 
    "weakref"
  ]
}

### messenger.proto.bw_chat2.provider.ActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "clear", 
    "provider", 
    "registerHandlers", 
    "unregisterHandlers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.provider.ActionsHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ActionsHandler.provider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ActionsHandler.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ActionsHandler.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.BWChatProvider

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

### messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__addActionToQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__getCooldownTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__isCooldownInProcess

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__sendAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__sendActionsFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__shouldShowErrorMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider.clearActionCoolDown

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider.clearBattleActionCoolDown

- Kind: method
- Signature: (self, requestID, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider.filterInMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider.filterOutMessage

- Kind: method
- Signature: (self, text, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider.getActionCooldownData

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider.goToReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider.isActionInCoolDown

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider.onActionReceived

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider.registerHandler

- Kind: method
- Signature: (self, actionID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider.setActionCoolDown

- Kind: method
- Signature: (self, actionID, coolDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider.setBattleActionCoolDown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider.setEnable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider.setFilters

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.BWChatProvider.unregisterHandler

- Kind: method
- Signature: (self, actionID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider", 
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

### messenger.proto.bw_chat2.provider.CHAT_COMMAND_COOLDOWN_TYPE_IDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ATTENTION_TO_BLOCKED_COOLDOWN", 
    "OTHER_COMMANDS_COOLDOWN", 
    "PRIVATE_COMMANDS_COOLDOWN", 
    "SAME_COMMAND_COOLDOWN", 
    "TIMEFRAME_DATA_COOLDOWN"
  ], 
  "bases": []
}

### messenger.proto.bw_chat2.provider.CallbackDataNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "APPLY_ZOOM", 
    "BW_CHAT2_REPLAY_ACTION_RECEIVED_CALLBACK", 
    "CLIENT_VEHICLE_STATE_GROUP", 
    "DYN_SQUAD_ACCEPT_ACTION_NAME", 
    "DYN_SQUAD_REJECT_ACTION_NAME", 
    "DYN_SQUAD_SEND_ACTION_NAME", 
    "GUN_DAMAGE_SOUND", 
    "HIDE_AUTO_AIM_MARKER", 
    "HIDE_BATTLE_HINT", 
    "HINT_CLOSE", 
    "HINT_COMPLETE", 
    "HINT_HIDE", 
    "HINT_ONHIDED", 
    "HINT_SHOW", 
    "MT_CONFIG_CALLBACK", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "SHOW_AUTO_AIM_MARKER", 
    "SHOW_BATTLE_HINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.provider.ChatProviderReplayHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ChatProviderReplayHelper__isActionWrittenToReplay", 
    "_ChatProviderReplayHelper__onActionReceivedFromReplay", 
    "_ChatProviderReplayHelper__storeUnitChatActions", 
    "clear", 
    "goToReplay", 
    "onActionReceived"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.provider.ChatProviderReplayHelper._ChatProviderReplayHelper__isActionWrittenToReplay

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ChatProviderReplayHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ChatProviderReplayHelper._ChatProviderReplayHelper__onActionReceivedFromReplay

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ChatProviderReplayHelper", 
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
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ChatProviderReplayHelper._ChatProviderReplayHelper__storeUnitChatActions

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ChatProviderReplayHelper", 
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
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ChatProviderReplayHelper.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ChatProviderReplayHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ChatProviderReplayHelper.goToReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ChatProviderReplayHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ChatProviderReplayHelper.onActionReceived

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ChatProviderReplayHelper", 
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
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.LOG_ERROR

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

### messenger.proto.bw_chat2.provider.LOG_WARNING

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

### messenger.proto.bw_chat2.provider.REQUEST_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE_ACTION", 
    "BATTLE_CONTROL", 
    "BW_CHAT2", 
    "FORTIFICATION", 
    "GLOBAL", 
    "PRB_CONTROL", 
    "STRONGHOLD", 
    "WGCG", 
    "WGNP", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.provider.RequestCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_RequestCooldownManager__getCommonCooldownTimeLeft", 
    "_showSysMessage", 
    "adjust", 
    "fireEvent", 
    "getCommonCooldown", 
    "getCoolDownMessage", 
    "getDefaultCoolDown", 
    "getTime", 
    "isInProcess", 
    "lookupName", 
    "process", 
    "reset", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.provider.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.RequestCooldownManager._showSysMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.RequestCooldownManager.adjust

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.RequestCooldownManager.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.RequestCooldownManager.getCommonCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.RequestCooldownManager.getCoolDownMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.RequestCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.RequestCooldownManager.getTime

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.RequestCooldownManager.isInProcess

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.RequestCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.RequestCooldownManager.process

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.RequestCooldownManager.reset

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.RequestCooldownManager.validate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ResponseDictHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "clear", 
    "excludeRqsByValue", 
    "popRq", 
    "pushRq"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.provider.ResponseHandler"
  ]
}

### messenger.proto.bw_chat2.provider.ResponseDictHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseDictHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ResponseDictHandler.excludeRqsByValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseDictHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ResponseDictHandler.popRq

- Kind: method
- Signature: (self, reqID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseDictHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reqID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ResponseDictHandler.pushRq

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseDictHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reqID", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ResponseHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_onResponseFailure", 
    "_onResponseSuccess", 
    "popRq", 
    "pushRq", 
    "registerHandlers", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.provider.ActionsHandler"
  ]
}

### messenger.proto.bw_chat2.provider.ResponseHandler._onResponseFailure

- Kind: method
- Signature: (self, ids, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ids", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ResponseHandler._onResponseSuccess

- Kind: method
- Signature: (self, ids, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ids", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ResponseHandler.popRq

- Kind: method
- Signature: (self, reqID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reqID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ResponseHandler.pushRq

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reqID", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ResponseHandler.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ResponseHandler.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ResponseSeqHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "popRq", 
    "pushRq"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.provider.ResponseHandler"
  ]
}

### messenger.proto.bw_chat2.provider.ResponseSeqHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseSeqHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ResponseSeqHandler.popRq

- Kind: method
- Signature: (self, reqID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseSeqHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reqID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.ResponseSeqHandler.pushRq

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseSeqHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reqID", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.provider.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.provider.SequenceIDGenerator"
}

### messenger.proto.bw_chat2.provider.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.provider.SequenceIDGenerator"
}

### messenger.proto.bw_chat2.provider._ACTIONS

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

### messenger.proto.bw_chat2.provider._ACTIONS.adminChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider._ACTIONS", 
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

### messenger.proto.bw_chat2.provider._ACTIONS.battleChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider._ACTIONS", 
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

### messenger.proto.bw_chat2.provider._ACTIONS.getActionName

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider._ACTIONS", 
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

### messenger.proto.bw_chat2.provider._ACTIONS.isBattleChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider._ACTIONS", 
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

### messenger.proto.bw_chat2.provider._ACTIONS.isChatActionSusceptibleToBan

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider._ACTIONS", 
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

### messenger.proto.bw_chat2.provider._ACTIONS.isRateLimitedBroadcastFromClient

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider._ACTIONS", 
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

### messenger.proto.bw_chat2.provider._ACTIONS.isUnitChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider._ACTIONS", 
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

### messenger.proto.bw_chat2.provider._ACTIONS.unitChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider._ACTIONS", 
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

### messenger.proto.bw_chat2.provider._ChatCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

### messenger.proto.bw_chat2.provider._ChatCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider._ChatCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider._ChatCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.provider._ChatCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/provider.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.addCoolDowns

- Kind: function
- Signature: (currTime, listOfCoolDownTimeData, cmdID, cmdName, cmdCooldownTime, cmdTargetID, reqID, cooldownConf)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "currTime", 
      "listOfCoolDownTimeData", 
      "cmdID", 
      "cmdName", 
      "cmdCooldownTime", 
      "cmdTargetID", 
      "reqID", 
      "cooldownConf"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 1420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.areSenderCooldownsActive

- Kind: function
- Signature: (currTime, listOfCoolDownTimeData, cmdIDToSend, targetIDToSend)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "currTime", 
      "listOfCoolDownTimeData", 
      "cmdIDToSend", 
      "targetIDToSend"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 1365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.createCoolDownError

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "actionID", 
      "remainingTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/errors.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "number", 
      "precision", 
      "rounding"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "ROUND_HALF_UP"
    ], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.provider.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### messenger.proto.bw_chat2.provider.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.provider.messageArgs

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

### messenger.proto.bw_chat2.provider.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.bw_chat2.provider.ActionsHandler — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ActionsHandler.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ActionsHandler — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ActionsHandler.provider (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ActionsHandler — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ActionsHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ActionsHandler — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ActionsHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ActionsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__addActionToQueue (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__getCooldownTime (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__isCooldownInProcess (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__sendAction (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__sendActionsFromQueue (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__shouldShowErrorMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider.clearActionCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider.clearBattleActionCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider.doAction (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider.filterInMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider.filterOutMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider.getActionCooldownData (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider.goToReplay (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider.isActionInCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider.onActionReceived (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider.registerHandler (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider.setActionCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider.setBattleActionCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider.setEnable (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider.setFilters (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — DECLARES_METHOD → messenger.proto.bw_chat2.provider.BWChatProvider.unregisterHandler (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.CallbackDataNames — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.ChatProviderReplayHelper — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ChatProviderReplayHelper._ChatProviderReplayHelper__isActionWrittenToReplay (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ChatProviderReplayHelper — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ChatProviderReplayHelper._ChatProviderReplayHelper__onActionReceivedFromReplay (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ChatProviderReplayHelper — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ChatProviderReplayHelper._ChatProviderReplayHelper__storeUnitChatActions (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ChatProviderReplayHelper — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ChatProviderReplayHelper.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ChatProviderReplayHelper — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ChatProviderReplayHelper.goToReplay (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ChatProviderReplayHelper — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ChatProviderReplayHelper.onActionReceived (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ChatProviderReplayHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.REQUEST_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.RequestCooldownManager — DECLARES_METHOD → messenger.proto.bw_chat2.provider.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager — DECLARES_METHOD → messenger.proto.bw_chat2.provider.RequestCooldownManager._showSysMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager — DECLARES_METHOD → messenger.proto.bw_chat2.provider.RequestCooldownManager.adjust (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager — DECLARES_METHOD → messenger.proto.bw_chat2.provider.RequestCooldownManager.fireEvent (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager — DECLARES_METHOD → messenger.proto.bw_chat2.provider.RequestCooldownManager.getCommonCooldown (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager — DECLARES_METHOD → messenger.proto.bw_chat2.provider.RequestCooldownManager.getCoolDownMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager — DECLARES_METHOD → messenger.proto.bw_chat2.provider.RequestCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager — DECLARES_METHOD → messenger.proto.bw_chat2.provider.RequestCooldownManager.getTime (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager — DECLARES_METHOD → messenger.proto.bw_chat2.provider.RequestCooldownManager.isInProcess (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager — DECLARES_METHOD → messenger.proto.bw_chat2.provider.RequestCooldownManager.lookupName (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager — DECLARES_METHOD → messenger.proto.bw_chat2.provider.RequestCooldownManager.process (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager — DECLARES_METHOD → messenger.proto.bw_chat2.provider.RequestCooldownManager.reset (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager — DECLARES_METHOD → messenger.proto.bw_chat2.provider.RequestCooldownManager.validate (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.ResponseDictHandler — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ResponseDictHandler.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseDictHandler — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ResponseDictHandler.excludeRqsByValue (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseDictHandler — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ResponseDictHandler.popRq (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseDictHandler — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ResponseDictHandler.pushRq (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseDictHandler — INHERITS → messenger.proto.bw_chat2.provider.ResponseHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.ResponseHandler — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ResponseHandler._onResponseFailure (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseHandler — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ResponseHandler._onResponseSuccess (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseHandler — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ResponseHandler.popRq (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseHandler — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ResponseHandler.pushRq (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseHandler — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ResponseHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseHandler — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ResponseHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseHandler — INHERITS → messenger.proto.bw_chat2.provider.ActionsHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.ResponseSeqHandler — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ResponseSeqHandler.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseSeqHandler — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ResponseSeqHandler.popRq (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseSeqHandler — DECLARES_METHOD → messenger.proto.bw_chat2.provider.ResponseSeqHandler.pushRq (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseSeqHandler — INHERITS → messenger.proto.bw_chat2.provider.ResponseHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.SequenceIDGenerator — DECLARES_METHOD → messenger.proto.bw_chat2.provider.SequenceIDGenerator.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.SequenceIDGenerator — DECLARES_METHOD → messenger.proto.bw_chat2.provider.SequenceIDGenerator.max (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.SequenceIDGenerator — DECLARES_METHOD → messenger.proto.bw_chat2.provider.SequenceIDGenerator.next (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.SequenceIDGenerator — DECLARES_PROPERTY → messenger.proto.bw_chat2.provider.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- messenger.proto.bw_chat2.provider.SequenceIDGenerator — DECLARES_PROPERTY → messenger.proto.bw_chat2.provider.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- messenger.proto.bw_chat2.provider.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.provider._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.provider._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.provider._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.provider._ACTIONS.getActionName (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.provider._ACTIONS.isBattleChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.provider._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.provider._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.provider._ACTIONS.isUnitChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.provider._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ChatCooldownManager — DECLARES_METHOD → messenger.proto.bw_chat2.provider._ChatCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ChatCooldownManager — DECLARES_METHOD → messenger.proto.bw_chat2.provider._ChatCooldownManager.lookupName (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ChatCooldownManager — INHERITS → gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.provider — IMPORTS → BattleReplay (Runtime module namespace reference)
- messenger.proto.bw_chat2.provider — IMPORTS → BigWorld (Runtime module namespace reference)
- messenger.proto.bw_chat2.provider — IMPORTS → Event (Runtime module namespace reference)
- messenger.proto.bw_chat2.provider — IMPORTS → gui.shared.utils.transport (Runtime module namespace reference)
- messenger.proto.bw_chat2.provider — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:41Z | runtime_introspection | Read-only REPL inventory: 98 symbols and 91 relationships.
