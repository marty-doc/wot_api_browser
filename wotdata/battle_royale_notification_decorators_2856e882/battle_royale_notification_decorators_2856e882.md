# battle_royale.notification.decorators runtime API

- Module: battle_royale.notification.decorators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:27Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### battle_royale.notification.decorators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BRProgressionLockButtonDecorator", 
    "IBRProgressionOnTokensController", 
    "MessageDecorator", 
    "NOTIFICATION_BUTTON_STATE", 
    "absolute_import", 
    "dependency"
  ]
}

### battle_royale.notification.decorators.BRProgressionLockButtonDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BRProgressionLockButtonDecorator__update", 
    "_BRProgressionLockButtonDecorator__updateEntityButtons", 
    "_brProgressionController", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### battle_royale.notification.decorators.BRProgressionLockButtonDecorator._BRProgressionLockButtonDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.BRProgressionLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/notification/decorators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.notification.decorators.BRProgressionLockButtonDecorator._BRProgressionLockButtonDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.BRProgressionLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/notification/decorators.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.notification.decorators.BRProgressionLockButtonDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.BRProgressionLockButtonDecorator", 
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
    "filename": "battle_royale/scripts/client/battle_royale/notification/decorators.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.notification.decorators.BRProgressionLockButtonDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.BRProgressionLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/notification/decorators.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PROGRESSION_COMPLETE_TOKEN", 
    "fini", 
    "getCurPoints", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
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

### battle_royale.notification.decorators.IBRProgressionOnTokensController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.getCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.getProgessionPointsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController"
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.isFinished

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController"
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.saveCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/skeletons/game_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.notification.decorators.MessageDecorator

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

### battle_royale.notification.decorators.MessageDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.MessageDecorator", 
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

### battle_royale.notification.decorators.MessageDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.MessageDecorator", 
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

### battle_royale.notification.decorators.MessageDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.MessageDecorator", 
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

### battle_royale.notification.decorators.MessageDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.MessageDecorator", 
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

### battle_royale.notification.decorators.MessageDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.MessageDecorator", 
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

### battle_royale.notification.decorators.MessageDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.MessageDecorator", 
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

### battle_royale.notification.decorators.NOTIFICATION_BUTTON_STATE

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

- battle_royale.notification.decorators.BRProgressionLockButtonDecorator — DECLARES_METHOD → battle_royale.notification.decorators.BRProgressionLockButtonDecorator._BRProgressionLockButtonDecorator__update (Runtime class dictionary)
- battle_royale.notification.decorators.BRProgressionLockButtonDecorator — DECLARES_METHOD → battle_royale.notification.decorators.BRProgressionLockButtonDecorator._BRProgressionLockButtonDecorator__updateEntityButtons (Runtime class dictionary)
- battle_royale.notification.decorators.BRProgressionLockButtonDecorator — DECLARES_METHOD → battle_royale.notification.decorators.BRProgressionLockButtonDecorator._make (Runtime class dictionary)
- battle_royale.notification.decorators.BRProgressionLockButtonDecorator — DECLARES_METHOD → battle_royale.notification.decorators.BRProgressionLockButtonDecorator.clear (Runtime class dictionary)
- battle_royale.notification.decorators.BRProgressionLockButtonDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.notification.decorators.IBRProgressionOnTokensController.fini (Runtime class dictionary)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.notification.decorators.IBRProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.notification.decorators.IBRProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.notification.decorators.IBRProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.notification.decorators.IBRProgressionOnTokensController.getProgressionData (Runtime class dictionary)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.notification.decorators.IBRProgressionOnTokensController.init (Runtime class dictionary)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.notification.decorators.IBRProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.notification.decorators.IBRProgressionOnTokensController.setSettings (Runtime class dictionary)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_PROPERTY → battle_royale.notification.decorators.IBRProgressionOnTokensController.isEnabled (Runtime property descriptor)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_PROPERTY → battle_royale.notification.decorators.IBRProgressionOnTokensController.isFinished (Runtime property descriptor)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.notification.decorators.MessageDecorator — DECLARES_METHOD → battle_royale.notification.decorators.MessageDecorator._make (Runtime class dictionary)
- battle_royale.notification.decorators.MessageDecorator — DECLARES_METHOD → battle_royale.notification.decorators.MessageDecorator.getGroup (Runtime class dictionary)
- battle_royale.notification.decorators.MessageDecorator — DECLARES_METHOD → battle_royale.notification.decorators.MessageDecorator.getOrder (Runtime class dictionary)
- battle_royale.notification.decorators.MessageDecorator — DECLARES_METHOD → battle_royale.notification.decorators.MessageDecorator.getSavedData (Runtime class dictionary)
- battle_royale.notification.decorators.MessageDecorator — DECLARES_METHOD → battle_royale.notification.decorators.MessageDecorator.getType (Runtime class dictionary)
- battle_royale.notification.decorators.MessageDecorator — DECLARES_METHOD → battle_royale.notification.decorators.MessageDecorator.update (Runtime class dictionary)
- battle_royale.notification.decorators.MessageDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- battle_royale.notification.decorators.NOTIFICATION_BUTTON_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.notification.decorators — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:27Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 25 relationships.
