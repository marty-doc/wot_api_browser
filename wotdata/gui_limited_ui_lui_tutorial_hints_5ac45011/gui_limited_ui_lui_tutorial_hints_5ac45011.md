# gui.limited_ui.lui_tutorial_hints runtime API

- Module: gui.limited_ui.lui_tutorial_hints
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:26Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### gui.limited_ui.lui_tutorial_hints

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ILimitedUIController", 
    "LUI_RULES", 
    "LimitedUIHintChecker", 
    "dependency"
  ]
}

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController"
}

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController"
}

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController"
}

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController"
}

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController"
}

### gui.limited_ui.lui_tutorial_hints.LimitedUIHintChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_tutorial_hints.LimitedUIHintChecker.check

- Kind: method
- Signature: (self, aliasId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tutorial_hints.LimitedUIHintChecker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aliasId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tutorial_hints.py", 
    "first_line": 8, 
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

- gui.limited_ui.lui_tutorial_hints.ILimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_tutorial_hints.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_tutorial_hints.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_tutorial_hints.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_tutorial_hints.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_tutorial_hints.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_tutorial_hints.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_tutorial_hints.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController — DECLARES_METHOD → gui.limited_ui.lui_tutorial_hints.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController — DECLARES_PROPERTY → gui.limited_ui.lui_tutorial_hints.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController — DECLARES_PROPERTY → gui.limited_ui.lui_tutorial_hints.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController — DECLARES_PROPERTY → gui.limited_ui.lui_tutorial_hints.ILimitedUIController.isInited (Runtime property descriptor)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController — DECLARES_PROPERTY → gui.limited_ui.lui_tutorial_hints.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController — DECLARES_PROPERTY → gui.limited_ui.lui_tutorial_hints.ILimitedUIController.version (Runtime property descriptor)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.limited_ui.lui_tutorial_hints.LimitedUIHintChecker — DECLARES_METHOD → gui.limited_ui.lui_tutorial_hints.LimitedUIHintChecker.check (Runtime class dictionary)
- gui.limited_ui.lui_tutorial_hints.LimitedUIHintChecker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_tutorial_hints — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:26Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 17 relationships.
