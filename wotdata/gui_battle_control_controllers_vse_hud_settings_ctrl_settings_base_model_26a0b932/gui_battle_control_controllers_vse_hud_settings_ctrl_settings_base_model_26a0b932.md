# gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models runtime API

- Module: gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:43Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseClientModel", 
    "TextClientModel", 
    "_logger", 
    "_normalizeParams", 
    "absolute_import", 
    "getPveHudLogger", 
    "i18n", 
    "typing", 
    "validateTemplateKey"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel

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

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel._getPluralText

- Kind: method
- Signature: (self, templateKey, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel", 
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

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel._getText

- Kind: method
- Signature: (self, templateKey, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel", 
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

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models._normalizeParams

- Kind: function
- Signature: (text, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "text", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/base_models.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.getPveHudLogger

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pve_battle_hud.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.validateTemplateKey

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/base_models.py", 
    "first_line": 12, 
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

- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel._getPluralText (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel._getText (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:43Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 7 relationships.
