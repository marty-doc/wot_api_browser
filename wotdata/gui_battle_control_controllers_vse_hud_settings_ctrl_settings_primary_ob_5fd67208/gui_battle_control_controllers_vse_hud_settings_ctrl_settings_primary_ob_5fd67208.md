# gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective runtime API

- Module: gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:45Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "List", 
    "PrimaryObjectiveClientModel", 
    "TextClientModel", 
    "absolute_import", 
    "typing"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "countdownSound", 
    "countdownTimer", 
    "failure", 
    "failureIcon", 
    "failureSound", 
    "getFailure", 
    "getHeader", 
    "getSubheader", 
    "getSuccess", 
    "header", 
    "id", 
    "remindSound", 
    "remindTimers", 
    "startSound", 
    "subheader", 
    "success", 
    "successIcon", 
    "successSound"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel.getFailure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/primary_objective.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel.getHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/primary_objective.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel.getSubheader

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/primary_objective.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel.getSuccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/primary_objective.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getPluralText", 
    "_getText"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel._getPluralText

- Kind: method
- Signature: (self, templateKey, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "templateKey"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/base_models.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel._getText

- Kind: method
- Signature: (self, templateKey, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "templateKey"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/base_models.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.List — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel.getFailure (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel.getHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel.getSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel.getSuccess (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel._getPluralText (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel._getText (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:45Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 11 relationships.
