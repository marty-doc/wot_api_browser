# comp7_light.gui.battle_control.arena_info.arena_vos runtime API

- Module: comp7_light.gui.battle_control.arena_info.arena_vos
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:46Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### comp7_light.gui.battle_control.arena_info.arena_vos

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "Comp7CoreKeys", 
    "Comp7LightKeys", 
    "Enum", 
    "_DEFAULT_ROLE_SKILL_LEVEL", 
    "absolute_import"
  ]
}

### comp7_light.gui.battle_control.arena_info.arena_vos.Comp7CoreKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ROLE_SKILL_LEVEL", 
    "VOIP_CONNECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys.getKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_control.arena_info.arena_vos.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.battle_control.arena_info.arena_vos.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.arena_info.arena_vos.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.battle_control.arena_info.arena_vos._DEFAULT_ROLE_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.battle_control.arena_info.arena_vos.Comp7CoreKeys — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys — DECLARES_METHOD → comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys.getKeys (Runtime class dictionary)
- comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys — DECLARES_METHOD → comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys.getSortingKeys (Runtime class dictionary)
- comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.battle_control.arena_info.arena_vos.Enum — DECLARES_METHOD → comp7_light.gui.battle_control.arena_info.arena_vos.Enum._convert (Runtime class dictionary)
- comp7_light.gui.battle_control.arena_info.arena_vos.Enum — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:46Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 6 relationships.
