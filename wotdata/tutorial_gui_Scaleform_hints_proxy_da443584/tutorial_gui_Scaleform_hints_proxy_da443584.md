# tutorial.gui.Scaleform.hints.proxy runtime API

- Module: tutorial.gui.Scaleform.hints.proxy
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:49Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### tutorial.gui.Scaleform.hints.proxy

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTION_TAGS", 
    "APP_NAME_SPACE", 
    "ClickEvent", 
    "EVENT_BUS_SCOPE", 
    "EnabledChangeEvent", 
    "Event", 
    "GUI_EFFECT_NAME", 
    "HintsProxy", 
    "SfLobbyProxy", 
    "TUTORIAL_TRIGGER_TYPES", 
    "VisibleChangeEvent", 
    "absolute_import", 
    "effects_player", 
    "events", 
    "g_eventBus", 
    "weakref"
  ]
}

### tutorial.gui.Scaleform.hints.proxy.APP_NAME_SPACE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.hints.proxy.ClickEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

### tutorial.gui.Scaleform.hints.proxy.EVENT_BUS_SCOPE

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

### tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getStateName", 
    "getStateValue"
  ], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

### tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent.getStateName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/events.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent.getStateValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.GUI_EFFECT_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "PLAY_ANIMATION", 
    "SET_CRITERIA", 
    "SET_ITEM_PROPS", 
    "SET_TRIGGER", 
    "SET_VIEW_CRITERIA", 
    "SHOW_DIALOG", 
    "SHOW_HINT", 
    "SHOW_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.hints.proxy.HintsProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_HintsProxy__load", 
    "_HintsProxy__onAppInitialized", 
    "_HintsProxy__onImportantHintShowing", 
    "_HintsProxy__onItemFound", 
    "_HintsProxy__onItemLost", 
    "_HintsProxy__onTriggerActivated", 
    "_HintsProxy__onUpdateTutorialHints", 
    "fini", 
    "hideHint", 
    "init", 
    "showHint"
  ], 
  "bases": [
    "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
  ]
}

### tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onAppInitialized

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onImportantHintShowing

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onItemFound

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onItemLost

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onTriggerActivated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onUpdateTutorialHints

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.HintsProxy.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.HintsProxy.hideHint

- Kind: method
- Signature: (self, hintID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hintID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.HintsProxy.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.HintsProxy.showHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "props", 
      "ignoreOutsideClick", 
      "silent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/tutorial/gui/Scaleform/hints/proxy.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "_SfLobbyProxy__findView", 
    "_SfLobbyProxy__guiLoader", 
    "_SfLobbyProxy__load", 
    "_SfLobbyProxy__onAnimationComplete", 
    "_SfLobbyProxy__onAppInitialized", 
    "_SfLobbyProxy__onComponentFound", 
    "_SfLobbyProxy__onComponentLost", 
    "_SfLobbyProxy__onTriggerActivated", 
    "_SfLobbyProxy__onViewDisposed", 
    "_SfLobbyProxy__onViewLoadError", 
    "_SfLobbyProxy__onViewLoadInit", 
    "_SfLobbyProxy__onViewLoaded", 
    "_SfLobbyProxy__tutorialLoader", 
    "_SfLobbyProxy__unload", 
    "app", 
    "clear", 
    "clearScene", 
    "closeView", 
    "fini", 
    "getItemsOnScene", 
    "getSceneID", 
    "getViewSettings", 
    "getViewsAliases", 
    "goToScene", 
    "hideWaiting", 
    "init", 
    "invokeCommand", 
    "isEffectRunning", 
    "isGuiDialogDisplayed", 
    "isTutorialDialogDisplayed", 
    "isTutorialWindowDisplayed", 
    "isViewPresent", 
    "loadConfig", 
    "lock", 
    "playEffect", 
    "proto", 
    "release", 
    "reloadConfig", 
    "showAwardWindow", 
    "showI18nMessage", 
    "showMessage", 
    "showServiceMessage", 
    "showWaiting", 
    "statsCollector", 
    "stopEffect"
  ], 
  "bases": [
    "tutorial.gui.GUIProxy"
  ]
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__findView

- Kind: method
- Signature: (self, layer, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onAnimationComplete

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onAppInitialized

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onComponentFound

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onComponentLost

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onTriggerActivated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onViewDisposed

- Kind: method
- Signature: (self, pyEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoadError

- Kind: method
- Signature: (self, key, msg, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "msg", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoadInit

- Kind: method
- Signature: (self, pyEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoaded

- Kind: method
- Signature: (self, pyEntity, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pyEntity", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__unload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.clearScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.closeView

- Kind: method
- Signature: (self, layer, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.getItemsOnScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.getSceneID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.getViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.getViewsAliases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.goToScene

- Kind: method
- Signature: (self, sceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.hideWaiting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "messageID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.invokeCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isEffectRunning

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effectName", 
      "effectID", 
      "effectSubType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isGuiDialogDisplayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isTutorialDialogDisplayed

- Kind: method
- Signature: (self, dialogID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dialogID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isTutorialWindowDisplayed

- Kind: method
- Signature: (self, windowID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "windowID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isViewPresent

- Kind: method
- Signature: (self, layer, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.loadConfig

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.lock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.playEffect

- Kind: method
- Signature: (self, effectName, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectName", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.reloadConfig

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showAwardWindow

- Kind: method
- Signature: (self, windowID, windowType, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "windowID", 
      "windowType", 
      "content"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "text", 
      "lookupType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showServiceMessage

- Kind: method
- Signature: (self, data, msgTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "msgTypeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showWaiting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "messageID", 
      "isSingle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.stopEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effectName", 
      "effectID", 
      "effectSubType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/proxy.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.TUTORIAL_TRIGGER_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLICK_OUTSIDE_TYPE", 
    "CLICK_TYPE", 
    "DISABLED", 
    "ENABLED", 
    "ENABLED_CHANGE", 
    "ESCAPE", 
    "VISIBLE_CHANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getStateName", 
    "getStateValue"
  ], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

### tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent.getStateName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/events.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent.getStateValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/data/events.py", 
    "first_line": 85, 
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

- tutorial.gui.Scaleform.hints.proxy.APP_NAME_SPACE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.hints.proxy.ClickEvent — INHERITS → tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.hints.proxy.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent.getStateName (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent.getStateValue (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent — INHERITS → tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.hints.proxy.GUI_EFFECT_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__load (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onAppInitialized (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onImportantHintShowing (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onItemFound (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onItemLost (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onTriggerActivated (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onUpdateTutorialHints (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.HintsProxy.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.HintsProxy.hideHint (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.HintsProxy.init (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.HintsProxy.showHint (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy — INHERITS → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy (Runtime class __bases__)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__findView (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__load (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onAnimationComplete (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onAppInitialized (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onComponentFound (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onComponentLost (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onTriggerActivated (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onViewDisposed (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoadError (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoadInit (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoaded (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__unload (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.clearScene (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.closeView (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.getItemsOnScene (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.getSceneID (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.getViewSettings (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.getViewsAliases (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.goToScene (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.hideWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.init (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.invokeCommand (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isEffectRunning (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isGuiDialogDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isTutorialDialogDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isTutorialWindowDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isViewPresent (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.loadConfig (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.lock (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.playEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.release (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.reloadConfig (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showAwardWindow (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showI18nMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showServiceMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.stopEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — DECLARES_PROPERTY → tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.app (Runtime property descriptor)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy — INHERITS → tutorial.gui.GUIProxy (Runtime class __bases__)
- tutorial.gui.Scaleform.hints.proxy.TUTORIAL_TRIGGER_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent.getStateName (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent — DECLARES_METHOD → tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent.getStateValue (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent — INHERITS → tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.hints.proxy — IMPORTS → Event (Runtime module namespace reference)
- tutorial.gui.Scaleform.hints.proxy — IMPORTS → gui.shared.events (Runtime module namespace reference)
- tutorial.gui.Scaleform.hints.proxy — IMPORTS → tutorial.gui.Scaleform.effects_player (Runtime module namespace reference)
- tutorial.gui.Scaleform.hints.proxy — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:49Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 69 relationships.
