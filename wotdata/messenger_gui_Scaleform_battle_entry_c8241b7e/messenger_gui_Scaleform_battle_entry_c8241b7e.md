# messenger.gui.Scaleform.battle_entry runtime API

- Module: messenger.gui.Scaleform.battle_entry
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:23Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.battle_entry

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BATTLE_CHANNEL", 
    "BattleEntry", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "ChannelManagementEvent", 
    "ChannelsStorage", 
    "EVENT_BUS_SCOPE", 
    "FILL_COLORS", 
    "IGUIEntry", 
    "Keys", 
    "LOG_ERROR", 
    "MESSENGER_COMMAND_TYPE", 
    "MESSENGER_SCOPE", 
    "MessengerEvent", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "absolute_import", 
    "channels", 
    "g_eventBus", 
    "g_messengerEvents", 
    "g_settings", 
    "getMessageFormatter", 
    "getUserActionReceivedMessage", 
    "proto_getter", 
    "weakref"
  ]
}

### messenger.gui.Scaleform.battle_entry.BATTLE_CHANNEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "NAMES", 
    "REQUIRED", 
    "SQUAD", 
    "TEAM", 
    "_ITEM", 
    "isInitialized"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.battle_entry.BATTLE_CHANNEL.isInitialized

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BATTLE_CHANNEL", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_BattleEntry__handleCTRLPressed", 
    "_BattleEntry__handleChannelControllerInited", 
    "_BattleEntry__handleEnterPressed", 
    "_BattleEntry__handleRegisterBattleView", 
    "_BattleEntry__handleUnregisterBattleView", 
    "_BattleEntry__me_onBattleUserActionReceived", 
    "_BattleEntry__me_onCommandReceived", 
    "_BattleEntry__me_onCustomMessage", 
    "_BattleEntry__me_onErrorReceived", 
    "_BattleEntry__me_onHistoryReceived", 
    "_BattleEntry__me_onMessageReceived", 
    "_BattleEntry__ms_onColorsSchemesUpdated", 
    "_BattleEntry__ms_onUserPreferencesUpdated", 
    "_BattleEntry__setEnable", 
    "_BattleEntry__setFocused", 
    "_BattleEntry__setNextReceiver", 
    "_BattleEntry__showCustomMessage", 
    "_BattleEntry__showErrorMessage", 
    "addClientMessage", 
    "channelsCtrl", 
    "channelsStorage", 
    "clear", 
    "close", 
    "enable", 
    "handleKey", 
    "init", 
    "isFocused", 
    "proto", 
    "show"
  ], 
  "bases": [
    "messenger.gui.interfaces.IGUIEntry"
  ]
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleCTRLPressed

- Kind: method
- Signature: (self, isLeftCtrl, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLeftCtrl", 
      "isDown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleChannelControllerInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleEnterPressed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleRegisterBattleView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleUnregisterBattleView

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onBattleUserActionReceived

- Kind: method
- Signature: (self, action, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "action", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onCommandReceived

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onCustomMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onErrorReceived

- Kind: method
- Signature: (self, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "error"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onHistoryReceived

- Kind: method
- Signature: (self, history, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "history", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onMessageReceived

- Kind: method
- Signature: (self, message, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__ms_onColorsSchemesUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__ms_onUserPreferencesUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__setEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__setFocused

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__setNextReceiver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__showCustomMessage

- Kind: method
- Signature: (self, actionMessage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionMessage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__showErrorMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry.addClientMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "isCurrentPlayer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry.channelsCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

### messenger.gui.Scaleform.battle_entry.BattleEntry.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry.close

- Kind: method
- Signature: (self, nextScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nextScope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry.handleKey

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry.isFocused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.BattleEntry.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/battle_entry.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.battle_entry.ChannelManagementEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "MESSAGE_FADING_ENABLED", 
    "REGISTER_BATTLE", 
    "REQUEST_TO_ACTIVATE", 
    "REQUEST_TO_ADD", 
    "REQUEST_TO_CHANGE", 
    "REQUEST_TO_DEACTIVATE", 
    "REQUEST_TO_EXIT", 
    "REQUEST_TO_REMOVE", 
    "REQUEST_TO_SHOW", 
    "UNREGISTER_BATTLE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### messenger.gui.Scaleform.battle_entry.ChannelsStorage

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

### messenger.gui.Scaleform.battle_entry.ChannelsStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.ChannelsStorage", 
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

### messenger.gui.Scaleform.battle_entry.ChannelsStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.ChannelsStorage", 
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

### messenger.gui.Scaleform.battle_entry.ChannelsStorage.addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.ChannelsStorage", 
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

### messenger.gui.Scaleform.battle_entry.ChannelsStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.ChannelsStorage", 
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

### messenger.gui.Scaleform.battle_entry.ChannelsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.ChannelsStorage", 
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

### messenger.gui.Scaleform.battle_entry.ChannelsStorage.getChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.ChannelsStorage", 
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

### messenger.gui.Scaleform.battle_entry.ChannelsStorage.getChannelByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.ChannelsStorage", 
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

### messenger.gui.Scaleform.battle_entry.ChannelsStorage.getChannelsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.ChannelsStorage", 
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

### messenger.gui.Scaleform.battle_entry.ChannelsStorage.removeChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.ChannelsStorage", 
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

### messenger.gui.Scaleform.battle_entry.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### messenger.gui.Scaleform.battle_entry.FILL_COLORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BLACK", 
    "BROWN", 
    "GREEN", 
    "RED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.battle_entry.IGUIEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addClientMessage", 
    "channelsCtrl", 
    "clear", 
    "close", 
    "handleKey", 
    "init", 
    "invoke", 
    "isFocused", 
    "show"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.battle_entry.IGUIEntry.addClientMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.IGUIEntry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "isCurrentPlayer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.IGUIEntry.channelsCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.battle_entry.IGUIEntry"
}

### messenger.gui.Scaleform.battle_entry.IGUIEntry.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.IGUIEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.IGUIEntry.close

- Kind: method
- Signature: (self, nextScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.IGUIEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nextScope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.IGUIEntry.handleKey

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.IGUIEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.IGUIEntry.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.IGUIEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.IGUIEntry.invoke

- Kind: method
- Signature: (self, method, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.IGUIEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.gui.Scaleform.battle_entry.IGUIEntry.isFocused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.IGUIEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.IGUIEntry.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.IGUIEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.LOG_ERROR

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

### messenger.gui.Scaleform.battle_entry.MESSENGER_COMMAND_TYPE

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

### messenger.gui.Scaleform.battle_entry.MESSENGER_SCOPE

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

### messenger.gui.Scaleform.battle_entry.MessengerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_CHANNEL_CTRL_DESTROY", 
    "BATTLE_CHANNEL_CTRL_INITED", 
    "LAZY_CHANNEL_CTRL_DESTROYED", 
    "LAZY_CHANNEL_CTRL_INITED", 
    "LOBBY_CHANNEL_CTRL_DESTROYED", 
    "LOBBY_CHANNEL_CTRL_INITED", 
    "PRB_CHANNEL_CTRL_DESTROYED", 
    "PRB_CHANNEL_CTRL_INITED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### messenger.gui.Scaleform.battle_entry.MessengerStorageDescriptor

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

### messenger.gui.Scaleform.battle_entry.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.MessengerStorageDescriptor", 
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

### messenger.gui.Scaleform.battle_entry.PROTO_TYPE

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

### messenger.gui.Scaleform.battle_entry.getMessageFormatter

- Kind: function
- Signature: (actionMessage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionMessage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/message_formatters.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.getUserActionReceivedMessage

- Kind: function
- Signature: (actionIndex, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "actionIndex", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/users_messages.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.battle_entry.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### messenger.gui.Scaleform.battle_entry.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.battle_entry.proto_getter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 200, 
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

- messenger.gui.Scaleform.battle_entry.BATTLE_CHANNEL — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BATTLE_CHANNEL.isInitialized (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BATTLE_CHANNEL — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleCTRLPressed (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleChannelControllerInited (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleEnterPressed (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleRegisterBattleView (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleUnregisterBattleView (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onBattleUserActionReceived (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onCommandReceived (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onCustomMessage (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onErrorReceived (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onHistoryReceived (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onMessageReceived (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__ms_onColorsSchemesUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__ms_onUserPreferencesUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__setEnable (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__setFocused (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__setNextReceiver (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__showCustomMessage (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__showErrorMessage (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry.addClientMessage (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry.clear (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry.close (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry.enable (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry.handleKey (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry.init (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry.isFocused (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.BattleEntry.show (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry — DECLARES_PROPERTY → messenger.gui.Scaleform.battle_entry.BattleEntry.channelsCtrl (Runtime property descriptor)
- messenger.gui.Scaleform.battle_entry.BattleEntry — INHERITS → messenger.gui.interfaces.IGUIEntry (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.ChannelManagementEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.ChannelsStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.ChannelsStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.FILL_COLORS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.IGUIEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.IGUIEntry.addClientMessage (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.IGUIEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.IGUIEntry.clear (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.IGUIEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.IGUIEntry.close (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.IGUIEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.IGUIEntry.handleKey (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.IGUIEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.IGUIEntry.init (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.IGUIEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.IGUIEntry.invoke (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.IGUIEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.IGUIEntry.isFocused (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.IGUIEntry — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.IGUIEntry.show (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.IGUIEntry — DECLARES_PROPERTY → messenger.gui.Scaleform.battle_entry.IGUIEntry.channelsCtrl (Runtime property descriptor)
- messenger.gui.Scaleform.battle_entry.IGUIEntry — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.MESSENGER_COMMAND_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.MESSENGER_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.MessengerEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.MessengerStorageDescriptor — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.proto_getter — DECLARES_METHOD → messenger.gui.Scaleform.battle_entry.proto_getter.get (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry — IMPORTS → BigWorld (Runtime module namespace reference)
- messenger.gui.Scaleform.battle_entry — IMPORTS → Keys (Runtime module namespace reference)
- messenger.gui.Scaleform.battle_entry — IMPORTS → messenger.gui.Scaleform.channels (Runtime module namespace reference)
- messenger.gui.Scaleform.battle_entry — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:23Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 66 relationships.
