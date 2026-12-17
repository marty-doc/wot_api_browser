# gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow runtime API

- Module: gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:33:19Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseRallyMainWindow", 
    "BaseRallyMainWindowMeta", 
    "BigWorld", 
    "FUNCTIONAL_FLAG", 
    "FocusEvent", 
    "IGlobalListener", 
    "LOG_ERROR", 
    "MESSENGER_VIEW_ALIAS", 
    "PREBATTLE_TYPE", 
    "R", 
    "absolute_import", 
    "backport", 
    "channel_num_gen", 
    "events_dispatcher"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "LEADERSHIP_NOTIFICATION_TIME", 
    "_cancelLeadershipNotification", 
    "_clearLeadershipNotification", 
    "_dispose", 
    "_handleChannelControllerInited", 
    "_loadBrowserView", 
    "_loadIntroView", 
    "_loadRoomView", 
    "_loadView", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "_showLeadershipNotification", 
    "canGoBack", 
    "chat", 
    "getBrowserViewAlias", 
    "getClientID", 
    "getIntroViewAlias", 
    "getPrbChatType", 
    "getPrbType", 
    "getRoomViewAlias", 
    "isPlayerInSlot", 
    "onBackClick", 
    "onFocusIn", 
    "onPrbEntitySwitched", 
    "onSourceLoaded"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.BaseRallyMainWindowMeta", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._cancelLeadershipNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._clearLeadershipNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._handleChannelControllerInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._loadBrowserView

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._loadIntroView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._loadRoomView

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._loadView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._showLeadershipNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.canGoBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.chat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.getBrowserViewAlias

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.getIntroViewAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.getPrbChatType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.getPrbType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.getRoomViewAlias

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.isPlayerInSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.onBackClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.onFocusIn

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.onSourceLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyMainWindow.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getClientID", 
    "onBackClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.AbstractRallyWindow.AbstractRallyWindow"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindowMeta.getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindowMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyMainWindowMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindowMeta.onBackClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindowMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyMainWindowMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.FocusEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "COMPONENT_FOCUSED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.LOG_ERROR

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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.MESSENGER_VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANNEL_COMPONENT", 
    "CHANNEL_MANAGEMENT_WINDOW", 
    "CONNECT_TO_SECURE_CHANNEL_WINDOW", 
    "FAQ_WINDOW", 
    "LAZY_CHANNEL_WINDOW", 
    "LOBBY_CHANNEL_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindowMeta.getClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindowMeta.onBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindowMeta — INHERITS → gui.Scaleform.daapi.view.lobby.rally.AbstractRallyWindow.AbstractRallyWindow (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._cancelLeadershipNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._clearLeadershipNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._handleChannelControllerInited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._loadBrowserView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._loadIntroView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._loadRoomView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._loadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow._showLeadershipNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.canGoBack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.getBrowserViewAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.getClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.getIntroViewAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.getPrbChatType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.getPrbType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.getRoomViewAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.isPlayerInSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.onBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.onFocusIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.onSourceLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow.chat (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — INHERITS → gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.BaseRallyMainWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.BaseRallyMainWindow — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.FocusEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow.MESSENGER_VIEW_ALIAS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow — IMPORTS → messenger.ext.channel_num_gen (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyMainWindow — IMPORTS → messenger.gui.events_dispatcher (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:33:19Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 46 relationships.
