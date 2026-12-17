# gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective runtime API

- Module: gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:46Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "SecondaryObjectiveClientModel", 
    "TextClientModel", 
    "absolute_import", 
    "typing"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "countdownSound", 
    "countdownTimer", 
    "failureSound", 
    "getHeader", 
    "getSubheader", 
    "header", 
    "icon", 
    "id", 
    "startSound", 
    "subheader", 
    "successSound"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel.getHeader

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/secondary_objective.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel.getSubheader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/secondary_objective.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel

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

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel._getPluralText

- Kind: method
- Signature: (self, templateKey, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel", 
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

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel._getText

- Kind: method
- Signature: (self, templateKey, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel", 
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

- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel.getHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel.getSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel._getPluralText (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel._getText (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:46Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 7 relationships.
