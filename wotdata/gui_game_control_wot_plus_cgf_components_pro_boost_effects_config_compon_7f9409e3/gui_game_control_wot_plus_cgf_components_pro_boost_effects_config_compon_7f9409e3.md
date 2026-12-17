# gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component runtime API

- Module: gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:00Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "ProBoostEffectsConfigComponent", 
    "absolute_import", 
    "registerComponent"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ProBoostEffectsConfigComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "activationPrefab", 
    "category", 
    "deactivationPrefab", 
    "domain", 
    "editorTitle", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.applyIndex (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty — DECLARES_PROPERTY → gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.index (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty — DECLARES_PROPERTY → gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.metadata (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty — DECLARES_PROPERTY → gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.name (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty — DECLARES_PROPERTY → gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty.ownerName (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component.ProBoostEffectsConfigComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effects_config_component — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:00Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
