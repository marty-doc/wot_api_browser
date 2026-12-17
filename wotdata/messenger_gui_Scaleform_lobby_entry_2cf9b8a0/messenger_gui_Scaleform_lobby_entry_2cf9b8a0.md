# messenger.gui.Scaleform.lobby_entry runtime API

- Module: messenger.gui.Scaleform.lobby_entry
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:44Z
- Symbols: 96
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.lobby_entry

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ChannelManagementEvent", 
    "ChannelsCarouselHandler", 
    "ChannelsStorage", 
    "DialogsInterface", 
    "EVENT_BUS_SCOPE", 
    "IGUIEntry", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LobbyEntry", 
    "MESSENGER_SCOPE", 
    "MessengerEvent", 
    "MessengerStorageDescriptor", 
    "SystemMessages", 
    "TARGET_ID", 
    "absolute_import", 
    "antispam_message", 
    "channels", 
    "defaultdict", 
    "dialogs", 
    "events_dispatcher", 
    "g_eventBus", 
    "g_messengerEvents", 
    "g_windowsStoredData", 
    "getUserActionReceivedMessage", 
    "weakref"
  ]
}

### messenger.gui.Scaleform.lobby_entry.ChannelManagementEvent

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

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_ChannelsCarouselHandler__adjustAndAddChannel", 
    "_ChannelsCarouselHandler__closeChannel", 
    "_ChannelsCarouselHandler__closeExcept", 
    "_ChannelsCarouselHandler__closeNonSystemChannel", 
    "_ChannelsCarouselHandler__handleCloseButtonClick", 
    "_ChannelsCarouselHandler__handleOnWindowChangeFocus", 
    "_ChannelsCarouselHandler__handleOnWindowChangeOpenState", 
    "_ChannelsCarouselHandler__handleOpenButtonClick", 
    "_ChannelsCarouselHandler__handleRequestToAdd", 
    "_ChannelsCarouselHandler__handleRequestToAddPrebattle", 
    "_ChannelsCarouselHandler__handleRequestToChange", 
    "_ChannelsCarouselHandler__handleRequestToRemove", 
    "_ChannelsCarouselHandler__handleRequestToRemovePreBattle", 
    "_ChannelsCarouselHandler__handleRequestToShow", 
    "_ChannelsCarouselHandler__handlerCloseAllExceptCurrent", 
    "_ChannelsCarouselHandler__handlerMinimizeAll", 
    "_ChannelsCarouselHandler__platoonCtrl", 
    "_ChannelsCarouselHandler__removeChannelFromList", 
    "_ChannelsCarouselHandler__setItemField", 
    "_ChannelsCarouselHandler__updateItemField", 
    "addChannel", 
    "app", 
    "channelsDP", 
    "clear", 
    "getManagerWindowGeometry", 
    "getWindowGeometry", 
    "handlers", 
    "init", 
    "notifyChannel", 
    "preBattleChannelsDP", 
    "removeChannel", 
    "removeChannels", 
    "setManagerWindowGeometry", 
    "setNextWindowGeometry", 
    "setWindowGeometry", 
    "start", 
    "stop", 
    "updateChannel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__adjustAndAddChannel

- Kind: method
- Signature: (self, event, targetList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "targetList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__closeChannel

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__closeExcept

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__closeNonSystemChannel

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleCloseButtonClick

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOnWindowChangeFocus

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOnWindowChangeOpenState

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOpenButtonClick

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToAdd

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToAddPrebattle

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToChange

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToRemove

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToRemovePreBattle

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToShow

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handlerCloseAllExceptCurrent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handlerMinimizeAll

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__removeChannelFromList

- Kind: method
- Signature: (self, event, targetList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "targetList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__setItemField

- Kind: method
- Signature: (self, clientID, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "clientID", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__updateItemField

- Kind: method
- Signature: (self, clientID, wndType, key, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "clientID", 
      "wndType", 
      "key", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.addChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "channel", 
      "lazy", 
      "isNotified"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.channelsDP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.getManagerWindowGeometry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.getWindowGeometry

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.handlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.notifyChannel

- Kind: method
- Signature: (self, channel, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channel", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.preBattleChannelsDP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.removeChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.removeChannels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.setManagerWindowGeometry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.setNextWindowGeometry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.setWindowGeometry

- Kind: method
- Signature: (self, clientID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientID", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.updateChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage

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

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsStorage", 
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

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsStorage", 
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

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage.addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsStorage", 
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

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsStorage", 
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

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsStorage", 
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

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage.getChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsStorage", 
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

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage.getChannelByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsStorage", 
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

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage.getChannelsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsStorage", 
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

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage.removeChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsStorage", 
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

### messenger.gui.Scaleform.lobby_entry.EVENT_BUS_SCOPE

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

### messenger.gui.Scaleform.lobby_entry.IGUIEntry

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

### messenger.gui.Scaleform.lobby_entry.IGUIEntry.addClientMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.IGUIEntry", 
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

### messenger.gui.Scaleform.lobby_entry.IGUIEntry.channelsCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.lobby_entry.IGUIEntry"
}

### messenger.gui.Scaleform.lobby_entry.IGUIEntry.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.IGUIEntry", 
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

### messenger.gui.Scaleform.lobby_entry.IGUIEntry.close

- Kind: method
- Signature: (self, nextScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.IGUIEntry", 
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

### messenger.gui.Scaleform.lobby_entry.IGUIEntry.handleKey

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.IGUIEntry", 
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

### messenger.gui.Scaleform.lobby_entry.IGUIEntry.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.IGUIEntry", 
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

### messenger.gui.Scaleform.lobby_entry.IGUIEntry.invoke

- Kind: method
- Signature: (self, method, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.IGUIEntry", 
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

### messenger.gui.Scaleform.lobby_entry.IGUIEntry.isFocused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.IGUIEntry", 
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

### messenger.gui.Scaleform.lobby_entry.IGUIEntry.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.IGUIEntry", 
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

### messenger.gui.Scaleform.lobby_entry.LOG_DEBUG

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

### messenger.gui.Scaleform.lobby_entry.LOG_ERROR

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

### messenger.gui.Scaleform.lobby_entry.LobbyEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_LobbyEntry__handleLazyChannelCtlDestroyed", 
    "_LobbyEntry__handleLazyChannelCtlInited", 
    "_LobbyEntry__handleLobbyChannelCtlDestroyed", 
    "_LobbyEntry__handleLobbyChannelCtlInited", 
    "_LobbyEntry__handlePrbChannelControllerInited", 
    "_LobbyEntry__handleRqActivateChannel", 
    "_LobbyEntry__handleRqDeactivateChannel", 
    "_LobbyEntry__handleRqExitFromChannel", 
    "_LobbyEntry__me_onChannelInfoUpdated", 
    "_LobbyEntry__me_onCommandReceived", 
    "_LobbyEntry__me_onConnectingToSecureChannel", 
    "_LobbyEntry__me_onErrorReceived", 
    "_LobbyEntry__me_onHistoryReceived", 
    "_LobbyEntry__me_onMessageReceived", 
    "_LobbyEntry__me_onPlayerEnterChannelByAction", 
    "_LobbyEntry__me_onUserActionReceived", 
    "_LobbyEntry__setView4Ctrl", 
    "addClientMessage", 
    "carouselHandler", 
    "channelsCtrl", 
    "channelsStorage", 
    "clear", 
    "close", 
    "init", 
    "show"
  ], 
  "bases": [
    "messenger.gui.interfaces.IGUIEntry"
  ]
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleLazyChannelCtlDestroyed

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleLazyChannelCtlInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleLobbyChannelCtlDestroyed

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleLobbyChannelCtlInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handlePrbChannelControllerInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleRqActivateChannel

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleRqDeactivateChannel

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleRqExitFromChannel

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onChannelInfoUpdated

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onCommandReceived

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onConnectingToSecureChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onErrorReceived

- Kind: method
- Signature: (self, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "error"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onHistoryReceived

- Kind: method
- Signature: (self, history, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "history", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onMessageReceived

- Kind: method
- Signature: (self, message, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onPlayerEnterChannelByAction

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onUserActionReceived

- Kind: method
- Signature: (self, action, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "action", 
      "user", 
      "shadowMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__setView4Ctrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry.addClientMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry.carouselHandler

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry.channelsCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry.close

- Kind: method
- Signature: (self, nextScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nextScope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.lobby_entry.MESSENGER_SCOPE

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

### messenger.gui.Scaleform.lobby_entry.MessengerEvent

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

### messenger.gui.Scaleform.lobby_entry.MessengerStorageDescriptor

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

### messenger.gui.Scaleform.lobby_entry.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.MessengerStorageDescriptor", 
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

### messenger.gui.Scaleform.lobby_entry.TARGET_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "CHANNEL_CAROUSEL", 
    "CHAT_MANAGEMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.lobby_entry.defaultdict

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

### messenger.gui.Scaleform.lobby_entry.g_windowsStoredData

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_WindowsStoredDataManager__targetMask", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_WindowsStoredDataManager__isStarted", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_WindowsStoredDataManager__storedData", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_WindowsStoredDataManager__supported", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_WindowsStoredDataManager__trustedCriteria", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_WindowsStoredDataManager__loader", 
      "type": "gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader"
    }
  ], 
  "class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager"
}

### messenger.gui.Scaleform.lobby_entry.getUserActionReceivedMessage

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.gui.Scaleform.lobby_entry.ChannelManagementEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__adjustAndAddChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__closeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__closeExcept (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__closeNonSystemChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleCloseButtonClick (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOnWindowChangeFocus (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOnWindowChangeOpenState (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOpenButtonClick (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToAdd (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToAddPrebattle (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToChange (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToRemove (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToRemovePreBattle (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToShow (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handlerCloseAllExceptCurrent (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handlerMinimizeAll (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__removeChannelFromList (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__setItemField (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__updateItemField (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.addChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.clear (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.getManagerWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.getWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.init (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.notifyChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.removeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.removeChannels (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.setManagerWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.setNextWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.setWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.start (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.stop (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.updateChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_PROPERTY → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.app (Runtime property descriptor)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_PROPERTY → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.channelsDP (Runtime property descriptor)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_PROPERTY → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.handlers (Runtime property descriptor)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — DECLARES_PROPERTY → messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.preBattleChannelsDP (Runtime property descriptor)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.IGUIEntry.addClientMessage (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.IGUIEntry.clear (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.IGUIEntry.close (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.IGUIEntry.handleKey (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.IGUIEntry.init (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.IGUIEntry.invoke (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.IGUIEntry.isFocused (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.IGUIEntry.show (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry — DECLARES_PROPERTY → messenger.gui.Scaleform.lobby_entry.IGUIEntry.channelsCtrl (Runtime property descriptor)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleLazyChannelCtlDestroyed (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleLazyChannelCtlInited (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleLobbyChannelCtlDestroyed (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleLobbyChannelCtlInited (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handlePrbChannelControllerInited (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleRqActivateChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleRqDeactivateChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleRqExitFromChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onChannelInfoUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onCommandReceived (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onConnectingToSecureChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onErrorReceived (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onHistoryReceived (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onMessageReceived (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onPlayerEnterChannelByAction (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onUserActionReceived (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__setView4Ctrl (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry.addClientMessage (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry.clear (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry.close (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry.init (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.LobbyEntry.show (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_PROPERTY → messenger.gui.Scaleform.lobby_entry.LobbyEntry.carouselHandler (Runtime property descriptor)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — DECLARES_PROPERTY → messenger.gui.Scaleform.lobby_entry.LobbyEntry.channelsCtrl (Runtime property descriptor)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry — INHERITS → messenger.gui.interfaces.IGUIEntry (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry.MESSENGER_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry.MessengerEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry.MessengerStorageDescriptor — DECLARES_METHOD → messenger.gui.Scaleform.lobby_entry.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry.TARGET_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager (Instance found in module global namespace)
- messenger.gui.Scaleform.lobby_entry — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- messenger.gui.Scaleform.lobby_entry — IMPORTS → gui.Scaleform.daapi.view.dialogs (Runtime module namespace reference)
- messenger.gui.Scaleform.lobby_entry — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- messenger.gui.Scaleform.lobby_entry — IMPORTS → messenger.gui.Scaleform.channels (Runtime module namespace reference)
- messenger.gui.Scaleform.lobby_entry — IMPORTS → messenger.gui.Scaleform.view.lobby.antispam_message (Runtime module namespace reference)
- messenger.gui.Scaleform.lobby_entry — IMPORTS → messenger.gui.events_dispatcher (Runtime module namespace reference)
- messenger.gui.Scaleform.lobby_entry — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:44Z | runtime_introspection | Read-only REPL inventory: 96 symbols and 99 relationships.
