# tutorial.gui.Scaleform.lobby runtime API

- Module: tutorial.gui.Scaleform.lobby
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:49Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### tutorial.gui.Scaleform.lobby

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "SfLobbyDispatcher", 
    "SfLobbyProxy", 
    "absolute_import", 
    "dispatcher", 
    "proxy"
  ]
}

### tutorial.gui.Scaleform.lobby.SfLobbyDispatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SfLobbyDispatcher__handleStartTraining", 
    "_SfLobbyDispatcher__handleStopTraining", 
    "start", 
    "stop"
  ], 
  "bases": [
    "tutorial.gui.GUIDispatcher"
  ]
}

### tutorial.gui.Scaleform.lobby.SfLobbyDispatcher._SfLobbyDispatcher__handleStartTraining

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/dispatcher.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.SfLobbyDispatcher._SfLobbyDispatcher__handleStopTraining

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/dispatcher.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.SfLobbyDispatcher.start

- Kind: method
- Signature: (self, loader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loader"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/dispatcher.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.SfLobbyDispatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/lobby/dispatcher.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.SfLobbyProxy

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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__findView

- Kind: method
- Signature: (self, layer, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__onAnimationComplete

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__onAppInitialized

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__onComponentFound

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__onComponentLost

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__onTriggerActivated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__onViewDisposed

- Kind: method
- Signature: (self, pyEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__onViewLoadError

- Kind: method
- Signature: (self, key, msg, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__onViewLoadInit

- Kind: method
- Signature: (self, pyEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__onViewLoaded

- Kind: method
- Signature: (self, pyEntity, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__unload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy"
}

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.clearScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.closeView

- Kind: method
- Signature: (self, layer, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.getItemsOnScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.getSceneID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.getViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.getViewsAliases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.goToScene

- Kind: method
- Signature: (self, sceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.hideWaiting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.invokeCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.isEffectRunning

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.isGuiDialogDisplayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.isTutorialDialogDisplayed

- Kind: method
- Signature: (self, dialogID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.isTutorialWindowDisplayed

- Kind: method
- Signature: (self, windowID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.isViewPresent

- Kind: method
- Signature: (self, layer, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.loadConfig

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.lock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.playEffect

- Kind: method
- Signature: (self, effectName, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.reloadConfig

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.showAwardWindow

- Kind: method
- Signature: (self, windowID, windowType, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.showI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.showMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.showServiceMessage

- Kind: method
- Signature: (self, data, msgTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.showWaiting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.SfLobbyProxy.stopEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.SfLobbyProxy", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.gui.Scaleform.lobby.SfLobbyDispatcher — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyDispatcher._SfLobbyDispatcher__handleStartTraining (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyDispatcher — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyDispatcher._SfLobbyDispatcher__handleStopTraining (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyDispatcher — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyDispatcher.start (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyDispatcher — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyDispatcher.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyDispatcher — INHERITS → tutorial.gui.GUIDispatcher (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__findView (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__load (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__onAnimationComplete (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__onAppInitialized (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__onComponentFound (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__onComponentLost (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__onTriggerActivated (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__onViewDisposed (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__onViewLoadError (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__onViewLoadInit (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__onViewLoaded (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy._SfLobbyProxy__unload (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.clearScene (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.closeView (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.getItemsOnScene (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.getSceneID (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.getViewSettings (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.getViewsAliases (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.goToScene (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.hideWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.init (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.invokeCommand (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.isEffectRunning (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.isGuiDialogDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.isTutorialDialogDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.isTutorialWindowDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.isViewPresent (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.loadConfig (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.lock (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.playEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.release (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.reloadConfig (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.showAwardWindow (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.showI18nMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.showMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.showServiceMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.showWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.SfLobbyProxy.stopEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.SfLobbyProxy.app (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.SfLobbyProxy — INHERITS → tutorial.gui.GUIProxy (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby — IMPORTS → tutorial.gui.Scaleform.lobby.dispatcher (Runtime module namespace reference)
- tutorial.gui.Scaleform.lobby — IMPORTS → tutorial.gui.Scaleform.lobby.proxy (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:49Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 49 relationships.
