# tutorial.gui runtime API

- Module: tutorial.gui
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:47Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### tutorial.gui

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ComponentDescr", 
    "Event", 
    "GUIDispatcher", 
    "GUIProxy", 
    "GUI_EFFECT_NAME", 
    "GuiType", 
    "IGuiImpl", 
    "IntEnum", 
    "LOG_ERROR", 
    "Scaleform", 
    "absolute_import", 
    "commands", 
    "controller", 
    "impl", 
    "typing", 
    "unique"
  ]
}

### tutorial.gui.ComponentDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ComponentDescr(ID, viewType, viewId, path)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ID", 
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "path", 
    "viewId", 
    "viewType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### tutorial.gui.ComponentDescr.ID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.ComponentDescr"
}

### tutorial.gui.ComponentDescr._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.ComponentDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.ComponentDescr._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ComponentDescr object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "tutorial.gui.ComponentDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.ComponentDescr._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ComponentDescr object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "tutorial.gui.ComponentDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### tutorial.gui.ComponentDescr.path

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.ComponentDescr"
}

### tutorial.gui.ComponentDescr.viewId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.ComponentDescr"
}

### tutorial.gui.ComponentDescr.viewType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.ComponentDescr"
}

### tutorial.gui.GUIDispatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clearGUI", 
    "findGUI", 
    "refuseTraining", 
    "setDisabled", 
    "start", 
    "startTraining", 
    "stop", 
    "stopTraining"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.GUIDispatcher.clearGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.GUIDispatcher.findGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "root"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.GUIDispatcher.refuseTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.GUIDispatcher.setDisabled

- Kind: method
- Signature: (self, disabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "disabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.GUIDispatcher.start

- Kind: method
- Signature: (self, loader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loader"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.GUIDispatcher.startTraining

- Kind: method
- Signature: (self, settingsID, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIDispatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsID", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.GUIDispatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.GUIDispatcher.stopTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.GUIProxy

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

### tutorial.gui.GUIProxy.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.closePopUps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.closeView

- Kind: method
- Signature: (self, layer, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.findItem

- Kind: method
- Signature: (self, itemID, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.getDispatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.getGuiRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.getItemsOnScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.getSceneID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.goToScene

- Kind: method
- Signature: (self, sceneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.hideWaiting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.invokeCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.isEffectRunning

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.isGuiDialogDisplayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.isTutorialDialogDisplayed

- Kind: method
- Signature: (self, dialogID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.isTutorialWindowDisplayed

- Kind: method
- Signature: (self, windowID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.isViewPresent

- Kind: method
- Signature: (self, layer, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.loadConfig

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.lock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.playEffect

- Kind: method
- Signature: (self, effectName, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.reloadConfig

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.setDispatcher

- Kind: method
- Signature: (self, dispatcher)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.showI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.showMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.showServiceMessage

- Kind: method
- Signature: (self, data, msgTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.showWaiting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUIProxy.stopEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.GUIProxy", 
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

### tutorial.gui.GUI_EFFECT_NAME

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

### tutorial.gui.GuiType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "SCALEFORM", 
    "UNDEFINED", 
    "WULF", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### tutorial.gui.IGuiImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "fini", 
    "hideEffect", 
    "isInited", 
    "setCriteria", 
    "setDescriptions", 
    "setSystemEnabled", 
    "setTriggers", 
    "setViewCriteria", 
    "showEffect", 
    "supportedViewTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.IGuiImpl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.IGuiImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.IGuiImpl.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.IGuiImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.IGuiImpl.hideEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.IGuiImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "componentID", 
      "viewID", 
      "effectType", 
      "effectBuilder"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.IGuiImpl.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.IGuiImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.IGuiImpl.setCriteria

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.IGuiImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.IGuiImpl.setDescriptions

- Kind: method
- Signature: (self, descriptions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.IGuiImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.IGuiImpl.setSystemEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.IGuiImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.IGuiImpl.setTriggers

- Kind: method
- Signature: (self, componentID, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.IGuiImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "triggers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.IGuiImpl.setViewCriteria

- Kind: method
- Signature: (self, componentID, viewUniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.IGuiImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "viewUniqueName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.IGuiImpl.showEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.IGuiImpl", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "componentID", 
      "viewID", 
      "effectType", 
      "effectData", 
      "effectBuilder"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.IGuiImpl.supportedViewTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.IGuiImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/__init__.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### tutorial.gui.LOG_ERROR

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

### tutorial.gui.unique

- Kind: function
- Signature: (enumeration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enumeration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 825, 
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

- tutorial.gui.ComponentDescr — DECLARES_METHOD → tutorial.gui.ComponentDescr._asdict (Runtime class dictionary)
- tutorial.gui.ComponentDescr — DECLARES_METHOD → tutorial.gui.ComponentDescr._make (Runtime class dictionary)
- tutorial.gui.ComponentDescr — DECLARES_METHOD → tutorial.gui.ComponentDescr._replace (Runtime class dictionary)
- tutorial.gui.ComponentDescr — DECLARES_PROPERTY → tutorial.gui.ComponentDescr.ID (Runtime property descriptor)
- tutorial.gui.ComponentDescr — DECLARES_PROPERTY → tutorial.gui.ComponentDescr.path (Runtime property descriptor)
- tutorial.gui.ComponentDescr — DECLARES_PROPERTY → tutorial.gui.ComponentDescr.viewId (Runtime property descriptor)
- tutorial.gui.ComponentDescr — DECLARES_PROPERTY → tutorial.gui.ComponentDescr.viewType (Runtime property descriptor)
- tutorial.gui.ComponentDescr — INHERITS → __builtin__.tuple (Runtime class __bases__)
- tutorial.gui.GUIDispatcher — DECLARES_METHOD → tutorial.gui.GUIDispatcher.clearGUI (Runtime class dictionary)
- tutorial.gui.GUIDispatcher — DECLARES_METHOD → tutorial.gui.GUIDispatcher.findGUI (Runtime class dictionary)
- tutorial.gui.GUIDispatcher — DECLARES_METHOD → tutorial.gui.GUIDispatcher.refuseTraining (Runtime class dictionary)
- tutorial.gui.GUIDispatcher — DECLARES_METHOD → tutorial.gui.GUIDispatcher.setDisabled (Runtime class dictionary)
- tutorial.gui.GUIDispatcher — DECLARES_METHOD → tutorial.gui.GUIDispatcher.start (Runtime class dictionary)
- tutorial.gui.GUIDispatcher — DECLARES_METHOD → tutorial.gui.GUIDispatcher.startTraining (Runtime class dictionary)
- tutorial.gui.GUIDispatcher — DECLARES_METHOD → tutorial.gui.GUIDispatcher.stop (Runtime class dictionary)
- tutorial.gui.GUIDispatcher — DECLARES_METHOD → tutorial.gui.GUIDispatcher.stopTraining (Runtime class dictionary)
- tutorial.gui.GUIDispatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.clear (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.closePopUps (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.closeView (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.findItem (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.fini (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.getDispatcher (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.getGuiRoot (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.getItemsOnScene (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.getSceneID (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.goToScene (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.hideWaiting (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.init (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.invokeCommand (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.isEffectRunning (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.isGuiDialogDisplayed (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.isTutorialDialogDisplayed (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.isTutorialWindowDisplayed (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.isViewPresent (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.loadConfig (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.lock (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.playEffect (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.release (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.reloadConfig (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.setDispatcher (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.show (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.showI18nMessage (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.showMessage (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.showServiceMessage (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.showWaiting (Runtime class dictionary)
- tutorial.gui.GUIProxy — DECLARES_METHOD → tutorial.gui.GUIProxy.stopEffect (Runtime class dictionary)
- tutorial.gui.GUIProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.GUI_EFFECT_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.GuiType — INHERITS → enum.IntEnum (Runtime class __bases__)
- tutorial.gui.IGuiImpl — DECLARES_METHOD → tutorial.gui.IGuiImpl.clear (Runtime class dictionary)
- tutorial.gui.IGuiImpl — DECLARES_METHOD → tutorial.gui.IGuiImpl.fini (Runtime class dictionary)
- tutorial.gui.IGuiImpl — DECLARES_METHOD → tutorial.gui.IGuiImpl.hideEffect (Runtime class dictionary)
- tutorial.gui.IGuiImpl — DECLARES_METHOD → tutorial.gui.IGuiImpl.isInited (Runtime class dictionary)
- tutorial.gui.IGuiImpl — DECLARES_METHOD → tutorial.gui.IGuiImpl.setCriteria (Runtime class dictionary)
- tutorial.gui.IGuiImpl — DECLARES_METHOD → tutorial.gui.IGuiImpl.setDescriptions (Runtime class dictionary)
- tutorial.gui.IGuiImpl — DECLARES_METHOD → tutorial.gui.IGuiImpl.setSystemEnabled (Runtime class dictionary)
- tutorial.gui.IGuiImpl — DECLARES_METHOD → tutorial.gui.IGuiImpl.setTriggers (Runtime class dictionary)
- tutorial.gui.IGuiImpl — DECLARES_METHOD → tutorial.gui.IGuiImpl.setViewCriteria (Runtime class dictionary)
- tutorial.gui.IGuiImpl — DECLARES_METHOD → tutorial.gui.IGuiImpl.showEffect (Runtime class dictionary)
- tutorial.gui.IGuiImpl — DECLARES_METHOD → tutorial.gui.IGuiImpl.supportedViewTypes (Runtime class dictionary)
- tutorial.gui.IGuiImpl — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- tutorial.gui.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- tutorial.gui — IMPORTS → Event (Runtime module namespace reference)
- tutorial.gui — IMPORTS → tutorial.gui.Scaleform (Runtime module namespace reference)
- tutorial.gui — IMPORTS → tutorial.gui.commands (Runtime module namespace reference)
- tutorial.gui — IMPORTS → tutorial.gui.controller (Runtime module namespace reference)
- tutorial.gui — IMPORTS → tutorial.gui.impl (Runtime module namespace reference)
- tutorial.gui — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:47Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 70 relationships.
