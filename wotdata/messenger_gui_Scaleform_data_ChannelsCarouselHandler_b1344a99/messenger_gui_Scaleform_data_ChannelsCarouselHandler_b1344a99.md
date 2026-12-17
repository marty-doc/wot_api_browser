# messenger.gui.Scaleform.data.ChannelsCarouselHandler runtime API

- Module: messenger.gui.Scaleform.data.ChannelsCarouselHandler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:35Z
- Symbols: 123
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.data.ChannelsCarouselHandler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ChannelCarouselEvent", 
    "ChannelFindCriteria", 
    "ChannelManagementEvent", 
    "ChannelsCarouselHandler", 
    "ChannelsDataProvider", 
    "ChatSessionController", 
    "EVENT_BUS_SCOPE", 
    "ExternalCriteria", 
    "IPlatoonController", 
    "LOG_ERROR", 
    "MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES", 
    "PreBattleChannelEvent", 
    "WindowLayer", 
    "absolute_import", 
    "channel_num_gen", 
    "dependency", 
    "events_dispatcher", 
    "g_eventBus", 
    "sf_lobby", 
    "typing", 
    "viewvalues"
  ]
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelCarouselEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLOSE_ALL_EXCEPT_CURRENT", 
    "CLOSE_BUTTON_CLICK", 
    "MINIMIZE_ALL_CHANNELS", 
    "ON_WINDOW_CHANGE_FOCUS", 
    "ON_WINDOW_CHANGE_OPEN_STATE", 
    "OPEN_BUTTON_CLICK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "find"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.containers.ExternalCriteria"
  ]
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelFindCriteria.find

- Kind: method
- Signature: (self, name, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelFindCriteria", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "obj"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelManagementEvent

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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler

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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__adjustAndAddChannel

- Kind: method
- Signature: (self, event, targetList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__closeChannel

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__closeExcept

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__closeNonSystemChannel

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleCloseButtonClick

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOnWindowChangeFocus

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOnWindowChangeOpenState

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOpenButtonClick

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToAdd

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToAddPrebattle

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToChange

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToRemove

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToRemovePreBattle

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToShow

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handlerCloseAllExceptCurrent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handlerMinimizeAll

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__removeChannelFromList

- Kind: method
- Signature: (self, event, targetList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__setItemField

- Kind: method
- Signature: (self, clientID, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__updateItemField

- Kind: method
- Signature: (self, clientID, wndType, key, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.addChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.channelsDP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.getManagerWindowGeometry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.getWindowGeometry

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.handlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.notifyChannel

- Kind: method
- Signature: (self, channel, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.preBattleChannelsDP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.removeChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.removeChannels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.setManagerWindowGeometry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.setNextWindowGeometry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.setWindowGeometry

- Kind: method
- Signature: (self, clientID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.updateChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler", 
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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addItem", 
    "buildList", 
    "clear", 
    "clearItemField", 
    "collection", 
    "refresh", 
    "removeItem", 
    "setItemField", 
    "setItemFields"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.addItem

- Kind: method
- Signature: (self, clientID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsDataProvider.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.buildList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsDataProvider.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsDataProvider.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.clearItemField

- Kind: method
- Signature: (self, clientID, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientID", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsDataProvider.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider"
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsDataProvider.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.removeItem

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsDataProvider.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.setItemField

- Kind: method
- Signature: (self, clientID, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsDataProvider.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.setItemFields

- Kind: method
- Signature: (self, clientID, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientID", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsDataProvider.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ChatSessionController__gameSession", 
    "_ChatSessionController__onUserStatusUpdated", 
    "_addListeners", 
    "_removeListeners", 
    "_sendMsg", 
    "activate", 
    "exit", 
    "hasUntrustedMembers", 
    "isJoined", 
    "isMinorMessagesRestricted", 
    "notifyMinorChatRestriction", 
    "setHistory", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController"
  ]
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController._ChatSessionController__onUserStatusUpdated

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController._sendMsg

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.hasUntrustedMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.isJoined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.isMinorMessagesRestricted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.notifyMinorChatRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.setHistory

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "history"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.EVENT_BUS_SCOPE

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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ExternalCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "find"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ExternalCriteria.find

- Kind: method
- Signature: (self, name, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ExternalCriteria", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "obj"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startAutoSearchOnUnitJoin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toggleUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isExit", 
      "ignoreConfirmation", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "mapID", 
      "entity", 
      "currentVehicle", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "platoonTank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xPopoverOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skipAmmocheck", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.LOG_ERROR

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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CHANNEL_CAROUSEL_ITEM_TYPE_MESSENGER", 
    "CHANNEL_CAROUSEL_ITEM_TYPE_PREBATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.PreBattleChannelEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "REQUEST_TO_ADD_PRE_BATTLE_CHANNEL", 
    "REQUEST_TO_REMOVE_PRE_BATTLE_CHANNEL"
  ], 
  "bases": [
    "gui.shared.events.ChannelManagementEvent"
  ]
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.sf_lobby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.viewvalues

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
    "first_line": 296, 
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

- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelCarouselEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelFindCriteria — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelFindCriteria.find (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelFindCriteria — INHERITS → gui.Scaleform.framework.managers.containers.ExternalCriteria (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelManagementEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__adjustAndAddChannel (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__closeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__closeExcept (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__closeNonSystemChannel (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleCloseButtonClick (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOnWindowChangeFocus (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOnWindowChangeOpenState (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOpenButtonClick (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToAdd (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToAddPrebattle (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToChange (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToRemove (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToRemovePreBattle (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToShow (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handlerCloseAllExceptCurrent (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handlerMinimizeAll (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__removeChannelFromList (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__setItemField (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__updateItemField (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.addChannel (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.getManagerWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.getWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.init (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.notifyChannel (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.removeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.removeChannels (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.setManagerWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.setNextWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.setWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.start (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.stop (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.updateChannel (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_PROPERTY → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.app (Runtime property descriptor)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_PROPERTY → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.channelsDP (Runtime property descriptor)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_PROPERTY → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.handlers (Runtime property descriptor)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — DECLARES_PROPERTY → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.preBattleChannelsDP (Runtime property descriptor)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.addItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.buildList (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.clearItemField (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.refresh (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.removeItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.setItemField (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.setItemFields (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.collection (Runtime property descriptor)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController._ChatSessionController__onUserStatusUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController._sendMsg (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.activate (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.exit (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.hasUntrustedMembers (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.isJoined (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.isMinorMessagesRestricted (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.notifyMinorChatRestriction (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.setHistory (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController — INHERITS → messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ExternalCriteria — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.ExternalCriteria.find (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ExternalCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.canStartSearch (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.cancelSearch (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.createPlatoon (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.destroyUI (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getChannelController (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getFunctionalState (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPermissions (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPopoverParams (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPrbEntity (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getQueueType (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getSquadManStates (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isInCoolDown (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isInPlatoon (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isInQueue (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isInSearch (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.leavePlatoon (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.setPopoverParams (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.startSearch (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — DECLARES_METHOD → messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.PreBattleChannelEvent — INHERITS → gui.shared.events.ChannelManagementEvent (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.sf_lobby — INHERITS → gui.app_loader.decorators.app_getter (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler — IMPORTS → messenger.ext.channel_num_gen (Runtime module namespace reference)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler — IMPORTS → messenger.gui.events_dispatcher (Runtime module namespace reference)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:35Z | runtime_introspection | Read-only REPL inventory: 123 symbols and 124 relationships.
