# tutorial.gui.Scaleform.lobby.proxy runtime API

- Module: tutorial.gui.Scaleform.lobby.proxy
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:50Z
- Symbols: 165
- Resources: 0

## Runtime symbols

### tutorial.gui.Scaleform.lobby.proxy

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "CLIENT_CHECKED_TRIGGERS", 
    "ClickEvent", 
    "ClickOutsideEvent", 
    "DisableEvent", 
    "EVENT_BUS_SCOPE", 
    "EnableEvent", 
    "EnabledChangeEvent", 
    "EscEvent", 
    "GUICommandsFactory", 
    "GUIEffectScope", 
    "GUIProxy", 
    "GUI_EFFECT_NAME", 
    "HANGAR_LOADING_STATE", 
    "IGuiLoader", 
    "IStatisticsCollector", 
    "ITutorialLoader", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "PROTO_TYPE", 
    "SCH_CLIENT_MSG_TYPE", 
    "SFViewLoadParams", 
    "SfLobbyProxy", 
    "SoftException", 
    "SystemMessages", 
    "TUTORIAL_TRIGGER_TYPES", 
    "VisibleChangeEvent", 
    "Waiting", 
    "WindowLayer", 
    "_AppEvent", 
    "_EventClassByTriggerType", 
    "_TEvent", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "gui_config", 
    "proto_getter", 
    "sf_lobby", 
    "weakref"
  ]
}

### tutorial.gui.Scaleform.lobby.proxy.APP_NAME_SPACE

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

### tutorial.gui.Scaleform.lobby.proxy.ClickEvent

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

### tutorial.gui.Scaleform.lobby.proxy.ClickOutsideEvent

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

### tutorial.gui.Scaleform.lobby.proxy.DisableEvent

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

### tutorial.gui.Scaleform.lobby.proxy.EVENT_BUS_SCOPE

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

### tutorial.gui.Scaleform.lobby.proxy.EnableEvent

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

### tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent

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

### tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent.getStateName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent", 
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

### tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent.getStateValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent", 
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

### tutorial.gui.Scaleform.lobby.proxy.EscEvent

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

### tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_factory", 
    "invoke"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory._factory

- Kind: method
- Signature: (self, cmdType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmdType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/commands.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory.invoke

- Kind: method
- Signature: (self, root, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "root", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/commands.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIEffectScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMPONENT", 
    "SCENE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "clear", 
    "closePopUps", 
    "closeView", 
    "findItem", 
    "fini", 
    "getDispatcher", 
    "getGuiRoot", 
    "getItemsOnScene", 
    "getSceneID", 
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
    "release", 
    "reloadConfig", 
    "setDispatcher", 
    "show", 
    "showI18nMessage", 
    "showMessage", 
    "showServiceMessage", 
    "showWaiting", 
    "stopEffect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.closePopUps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.closeView

- Kind: method
- Signature: (self, layer, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.findItem

- Kind: method
- Signature: (self, itemID, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemID", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.getDispatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.getGuiRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.getItemsOnScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.getSceneID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.goToScene

- Kind: method
- Signature: (self, sceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.hideWaiting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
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
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.invokeCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isEffectRunning

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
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
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isGuiDialogDisplayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isTutorialDialogDisplayed

- Kind: method
- Signature: (self, dialogID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dialogID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isTutorialWindowDisplayed

- Kind: method
- Signature: (self, windowID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "windowID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isViewPresent

- Kind: method
- Signature: (self, layer, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.loadConfig

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.lock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.playEffect

- Kind: method
- Signature: (self, effectName, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectName", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.reloadConfig

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.setDispatcher

- Kind: method
- Signature: (self, dispatcher)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dispatcher"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.showI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.showMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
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
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.showServiceMessage

- Kind: method
- Signature: (self, data, msgTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "msgTypeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.showWaiting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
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
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.stopEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy", 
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
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.GUI_EFFECT_NAME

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

### tutorial.gui.Scaleform.lobby.proxy.HANGAR_LOADING_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CONNECTED", 
    "COUNT", 
    "DISCONNECTED", 
    "FINISH_LOADING_SPACE", 
    "FINISH_LOADING_TUTORIAL", 
    "FINISH_LOADING_VEHICLE", 
    "HANGAR_READY", 
    "HANGAR_UI_READY", 
    "LOGIN", 
    "QUESTS_SYNC", 
    "SHOW_GUI", 
    "START_LOADING_SPACE", 
    "START_LOADING_TUTORIAL", 
    "START_LOADING_VEHICLE", 
    "TRAINING_UI_READY", 
    "USER_SERVER_SETTINGS_SYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.getSessionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "andStop"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.needCollectSessionData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.needCollectSystemData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.noteHangarLoadingState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "initialState", 
      "showSummaryNow"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.noteLastArenaData

- Kind: method
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "arenaUniqueID", 
      "arenaTeam", 
      "randomEvents", 
      "blArenaPeriod"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.update

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector"
}

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "fini", 
    "gui", 
    "hintsManager", 
    "init", 
    "isRunning", 
    "isTutorialStopped", 
    "refuse", 
    "run", 
    "stop", 
    "tutorial", 
    "tutorialID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader"
}

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.hintsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader"
}

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.isRunning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader"
}

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.isTutorialStopped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.refuse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.run

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsID", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "restore"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader"
}

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.tutorialID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader"
}

### tutorial.gui.Scaleform.lobby.proxy.LOG_CURRENT_EXCEPTION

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

### tutorial.gui.Scaleform.lobby.proxy.LOG_DEBUG

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/logger.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.LOG_ERROR

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/logger.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.LOG_WARNING

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/logger.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.PROTO_TYPE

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

### tutorial.gui.Scaleform.lobby.proxy.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.lobby.proxy.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### tutorial.gui.Scaleform.lobby.proxy.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SFViewLoadParams"
}

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy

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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__findView

- Kind: method
- Signature: (self, layer, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onAnimationComplete

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onAppInitialized

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onComponentFound

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onComponentLost

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onTriggerActivated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onViewDisposed

- Kind: method
- Signature: (self, pyEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoadError

- Kind: method
- Signature: (self, key, msg, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoadInit

- Kind: method
- Signature: (self, pyEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoaded

- Kind: method
- Signature: (self, pyEntity, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__unload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.clearScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.closeView

- Kind: method
- Signature: (self, layer, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.getItemsOnScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.getSceneID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.getViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.getViewsAliases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.goToScene

- Kind: method
- Signature: (self, sceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.hideWaiting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.invokeCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isEffectRunning

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isGuiDialogDisplayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isTutorialDialogDisplayed

- Kind: method
- Signature: (self, dialogID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isTutorialWindowDisplayed

- Kind: method
- Signature: (self, windowID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isViewPresent

- Kind: method
- Signature: (self, layer, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.loadConfig

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.lock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.playEffect

- Kind: method
- Signature: (self, effectName, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.reloadConfig

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showAwardWindow

- Kind: method
- Signature: (self, windowID, windowType, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showServiceMessage

- Kind: method
- Signature: (self, data, msgTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showWaiting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.stopEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy", 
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

### tutorial.gui.Scaleform.lobby.proxy.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### tutorial.gui.Scaleform.lobby.proxy.TUTORIAL_TRIGGER_TYPES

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

### tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent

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

### tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent.getStateName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent", 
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

### tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent.getStateValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent", 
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

### tutorial.gui.Scaleform.lobby.proxy.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.lobby.proxy.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.WindowLayer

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

### tutorial.gui.Scaleform.lobby.proxy._AppEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CREATING", 
    "DESTROYED", 
    "INITIALIZED", 
    "INITIALIZING", 
    "ns"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### tutorial.gui.Scaleform.lobby.proxy._AppEvent.ns

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy._AppEvent"
}

### tutorial.gui.Scaleform.lobby.proxy._TEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IMPORTANT_HINT_SHOWING", 
    "ON_ANIMATION_COMPLETE", 
    "ON_COMPONENT_FOUND", 
    "ON_COMPONENT_LOST", 
    "ON_TRIGGER_ACTIVATED", 
    "START_TRAINING", 
    "STOP_TRAINING", 
    "UPDATE_TUTORIAL_HINTS", 
    "getState"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### tutorial.gui.Scaleform.lobby.proxy._TEvent.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy._TEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/events.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.lobby.proxy.proto_getter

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

### tutorial.gui.Scaleform.lobby.proxy.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.proto_getter", 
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

### tutorial.gui.Scaleform.lobby.proxy.sf_lobby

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.gui.Scaleform.lobby.proxy.APP_NAME_SPACE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.ClickEvent — INHERITS → tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.ClickOutsideEvent — INHERITS → tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.DisableEvent — INHERITS → tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.EnableEvent — INHERITS → tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent.getStateName (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent.getStateValue (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent — INHERITS → tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.EscEvent — INHERITS → tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory._factory (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory.invoke (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.GUIEffectScope — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.closePopUps (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.closeView (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.findItem (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.getDispatcher (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.getGuiRoot (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.getItemsOnScene (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.getSceneID (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.goToScene (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.hideWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.init (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.invokeCommand (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isEffectRunning (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isGuiDialogDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isTutorialDialogDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isTutorialWindowDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isViewPresent (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.loadConfig (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.lock (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.playEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.release (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.reloadConfig (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.setDispatcher (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.show (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.showI18nMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.showMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.showServiceMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.showWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.GUIProxy.stopEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.GUI_EFFECT_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.HANGAR_LOADING_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.init (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.entitiesFactory (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.formatters (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.layoutManager (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.resourceManager (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.scale (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.systemLocale (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.tutorial (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.uiLogger (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.windowsManager (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.getSessionData (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.getStatistics (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.init (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.reset (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.start (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.update (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.init (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.isTutorialStopped (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.refuse (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.run (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.gui (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.hintsManager (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.isRunning (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.tutorial (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.tutorialID (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.SCH_CLIENT_MSG_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.SFViewLoadParams — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.proxy.SFViewLoadParams.uiImpl (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__findView (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__load (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onAnimationComplete (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onAppInitialized (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onComponentFound (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onComponentLost (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onTriggerActivated (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onViewDisposed (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoadError (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoadInit (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoaded (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__unload (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.clearScene (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.closeView (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.getItemsOnScene (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.getSceneID (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.getViewSettings (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.getViewsAliases (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.goToScene (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.hideWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.init (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.invokeCommand (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isEffectRunning (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isGuiDialogDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isTutorialDialogDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isTutorialWindowDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isViewPresent (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.loadConfig (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.lock (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.playEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.release (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.reloadConfig (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showAwardWindow (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showI18nMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showServiceMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.stopEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.app (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy — INHERITS → tutorial.gui.GUIProxy (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.TUTORIAL_TRIGGER_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent.getStateName (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent.getStateValue (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent — INHERITS → tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.Waiting._Waiting__getWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.Waiting.cancelCallback (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.Waiting.close (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.Waiting.getSuspendedWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.Waiting.getWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.Waiting.getWaitingView (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.Waiting.hide (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.Waiting.isOpened (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.Waiting.isResumeLocked (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.Waiting.isSuspended (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.Waiting.isVisible (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.Waiting.resume (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.Waiting.rollback (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.Waiting.show (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.Waiting.snapshort (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.Waiting.suspend (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy._AppEvent — DECLARES_PROPERTY → tutorial.gui.Scaleform.lobby.proxy._AppEvent.ns (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy._AppEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy._TEvent — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy._TEvent.getState (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy._TEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.proto_getter — DECLARES_METHOD → tutorial.gui.Scaleform.lobby.proxy.proto_getter.get (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.sf_lobby — INHERITS → gui.app_loader.decorators.app_getter (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- tutorial.gui.Scaleform.lobby.proxy — IMPORTS → gui.shared.events (Runtime module namespace reference)
- tutorial.gui.Scaleform.lobby.proxy — IMPORTS → helpers.dependency (Runtime module namespace reference)
- tutorial.gui.Scaleform.lobby.proxy — IMPORTS → tutorial.doc_loader.gui_config (Runtime module namespace reference)
- tutorial.gui.Scaleform.lobby.proxy — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:50Z | runtime_introspection | Read-only REPL inventory: 165 symbols and 165 relationships.
