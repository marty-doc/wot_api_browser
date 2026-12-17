# comp7_light.notification.decorators runtime API

- Module: comp7_light.notification.decorators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:35Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### comp7_light.notification.decorators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Comp7LightProgressionLockButtonDecorator", 
    "IComp7LightProgressionController", 
    "MessageDecorator", 
    "NOTIFICATION_BUTTON_STATE", 
    "absolute_import", 
    "dependency"
  ]
}

### comp7_light.notification.decorators.Comp7LightProgressionLockButtonDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_Comp7LightProgressionLockButtonDecorator__update", 
    "_Comp7LightProgressionLockButtonDecorator__updateEntityButtons", 
    "_comp7LightProgressionController", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### comp7_light.notification.decorators.Comp7LightProgressionLockButtonDecorator._Comp7LightProgressionLockButtonDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.Comp7LightProgressionLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/notification/decorators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.Comp7LightProgressionLockButtonDecorator._Comp7LightProgressionLockButtonDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.Comp7LightProgressionLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/notification/decorators.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.Comp7LightProgressionLockButtonDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.Comp7LightProgressionLockButtonDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "comp7_light/scripts/client/comp7_light/notification/decorators.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.Comp7LightProgressionLockButtonDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.Comp7LightProgressionLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/notification/decorators.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.IComp7LightProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "getCurPoints", 
    "getCurrentStageData", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "getProgressionLevelsData", 
    "init", 
    "isEnabled", 
    "isFinished", 
    "onProgressPointsUpdated", 
    "onSettingsChanged", 
    "progressionToken", 
    "saveCurPoints", 
    "setSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7_light.notification.decorators.IComp7LightProgressionController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.IComp7LightProgressionController.getCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.IComp7LightProgressionController.getCurrentStageData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.IComp7LightProgressionController.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.IComp7LightProgressionController.getProgessionPointsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.IComp7LightProgressionController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.IComp7LightProgressionController.getProgressionLevelsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.IComp7LightProgressionController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.IComp7LightProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.notification.decorators.IComp7LightProgressionController"
}

### comp7_light.notification.decorators.IComp7LightProgressionController.isFinished

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.notification.decorators.IComp7LightProgressionController"
}

### comp7_light.notification.decorators.IComp7LightProgressionController.progressionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.notification.decorators.IComp7LightProgressionController"
}

### comp7_light.notification.decorators.IComp7LightProgressionController.saveCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.IComp7LightProgressionController.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.MessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_make", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### comp7_light.notification.decorators.MessageDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.MessageDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.MessageDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.MessageDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.MessageDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.MessageDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.MessageDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.notification.decorators.MessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.notification.decorators.NOTIFICATION_BUTTON_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT", 
    "ENABLED", 
    "HIDDEN", 
    "VISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.notification.decorators.Comp7LightProgressionLockButtonDecorator — DECLARES_METHOD → comp7_light.notification.decorators.Comp7LightProgressionLockButtonDecorator._Comp7LightProgressionLockButtonDecorator__update (Runtime class dictionary)
- comp7_light.notification.decorators.Comp7LightProgressionLockButtonDecorator — DECLARES_METHOD → comp7_light.notification.decorators.Comp7LightProgressionLockButtonDecorator._Comp7LightProgressionLockButtonDecorator__updateEntityButtons (Runtime class dictionary)
- comp7_light.notification.decorators.Comp7LightProgressionLockButtonDecorator — DECLARES_METHOD → comp7_light.notification.decorators.Comp7LightProgressionLockButtonDecorator._make (Runtime class dictionary)
- comp7_light.notification.decorators.Comp7LightProgressionLockButtonDecorator — DECLARES_METHOD → comp7_light.notification.decorators.Comp7LightProgressionLockButtonDecorator.clear (Runtime class dictionary)
- comp7_light.notification.decorators.Comp7LightProgressionLockButtonDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- comp7_light.notification.decorators.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.notification.decorators.IComp7LightProgressionController.fini (Runtime class dictionary)
- comp7_light.notification.decorators.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.notification.decorators.IComp7LightProgressionController.getCurPoints (Runtime class dictionary)
- comp7_light.notification.decorators.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.notification.decorators.IComp7LightProgressionController.getCurrentStageData (Runtime class dictionary)
- comp7_light.notification.decorators.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.notification.decorators.IComp7LightProgressionController.getPrevPoints (Runtime class dictionary)
- comp7_light.notification.decorators.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.notification.decorators.IComp7LightProgressionController.getProgessionPointsData (Runtime class dictionary)
- comp7_light.notification.decorators.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.notification.decorators.IComp7LightProgressionController.getProgressionData (Runtime class dictionary)
- comp7_light.notification.decorators.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.notification.decorators.IComp7LightProgressionController.getProgressionLevelsData (Runtime class dictionary)
- comp7_light.notification.decorators.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.notification.decorators.IComp7LightProgressionController.init (Runtime class dictionary)
- comp7_light.notification.decorators.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.notification.decorators.IComp7LightProgressionController.saveCurPoints (Runtime class dictionary)
- comp7_light.notification.decorators.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.notification.decorators.IComp7LightProgressionController.setSettings (Runtime class dictionary)
- comp7_light.notification.decorators.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.notification.decorators.IComp7LightProgressionController.isEnabled (Runtime property descriptor)
- comp7_light.notification.decorators.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.notification.decorators.IComp7LightProgressionController.isFinished (Runtime property descriptor)
- comp7_light.notification.decorators.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.notification.decorators.IComp7LightProgressionController.progressionToken (Runtime property descriptor)
- comp7_light.notification.decorators.IComp7LightProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.notification.decorators.MessageDecorator — DECLARES_METHOD → comp7_light.notification.decorators.MessageDecorator._make (Runtime class dictionary)
- comp7_light.notification.decorators.MessageDecorator — DECLARES_METHOD → comp7_light.notification.decorators.MessageDecorator.getGroup (Runtime class dictionary)
- comp7_light.notification.decorators.MessageDecorator — DECLARES_METHOD → comp7_light.notification.decorators.MessageDecorator.getOrder (Runtime class dictionary)
- comp7_light.notification.decorators.MessageDecorator — DECLARES_METHOD → comp7_light.notification.decorators.MessageDecorator.getSavedData (Runtime class dictionary)
- comp7_light.notification.decorators.MessageDecorator — DECLARES_METHOD → comp7_light.notification.decorators.MessageDecorator.getType (Runtime class dictionary)
- comp7_light.notification.decorators.MessageDecorator — DECLARES_METHOD → comp7_light.notification.decorators.MessageDecorator.update (Runtime class dictionary)
- comp7_light.notification.decorators.MessageDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- comp7_light.notification.decorators.NOTIFICATION_BUTTON_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.notification.decorators — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:35Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 28 relationships.
