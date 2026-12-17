# comp7.gui.battle_control.arena_info.arena_vos runtime API

- Module: comp7.gui.battle_control.arena_info.arena_vos
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:53:21Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### comp7.gui.battle_control.arena_info.arena_vos

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Comp7CoreKeys", 
    "Comp7Keys", 
    "Enum", 
    "TournamentComp7Keys", 
    "_DEFAULT_PLAYER_DIVISION", 
    "_DEFAULT_PLAYER_RANK", 
    "_DEFAULT_ROLE_SKILL_LEVEL", 
    "absolute_import"
  ]
}

### comp7.gui.battle_control.arena_info.arena_vos.Comp7CoreKeys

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

### comp7.gui.battle_control.arena_info.arena_vos.Comp7Keys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "IS_QUAL_ACTIVE", 
    "RANK", 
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

### comp7.gui.battle_control.arena_info.arena_vos.Comp7Keys.getKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.arena_info.arena_vos.Comp7Keys", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "comp7/scripts/client/comp7/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.arena_info.arena_vos.Comp7Keys.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.arena_info.arena_vos.Comp7Keys", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "comp7/scripts/client/comp7/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.arena_info.arena_vos.Enum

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

### comp7.gui.battle_control.arena_info.arena_vos.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.arena_info.arena_vos.Enum", 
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

### comp7.gui.battle_control.arena_info.arena_vos.TournamentComp7Keys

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

### comp7.gui.battle_control.arena_info.arena_vos.TournamentComp7Keys.getKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.arena_info.arena_vos.TournamentComp7Keys", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "comp7/scripts/client/comp7/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.arena_info.arena_vos.TournamentComp7Keys.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_control.arena_info.arena_vos.TournamentComp7Keys", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "comp7/scripts/client/comp7/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_control.arena_info.arena_vos._DEFAULT_PLAYER_DIVISION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7.gui.battle_control.arena_info.arena_vos._DEFAULT_PLAYER_RANK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7.gui.battle_control.arena_info.arena_vos._DEFAULT_ROLE_SKILL_LEVEL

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

- comp7.gui.battle_control.arena_info.arena_vos.Comp7CoreKeys — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.battle_control.arena_info.arena_vos.Comp7Keys — DECLARES_METHOD → comp7.gui.battle_control.arena_info.arena_vos.Comp7Keys.getKeys (Runtime class dictionary)
- comp7.gui.battle_control.arena_info.arena_vos.Comp7Keys — DECLARES_METHOD → comp7.gui.battle_control.arena_info.arena_vos.Comp7Keys.getSortingKeys (Runtime class dictionary)
- comp7.gui.battle_control.arena_info.arena_vos.Comp7Keys — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.battle_control.arena_info.arena_vos.Enum — DECLARES_METHOD → comp7.gui.battle_control.arena_info.arena_vos.Enum._convert (Runtime class dictionary)
- comp7.gui.battle_control.arena_info.arena_vos.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.battle_control.arena_info.arena_vos.TournamentComp7Keys — DECLARES_METHOD → comp7.gui.battle_control.arena_info.arena_vos.TournamentComp7Keys.getKeys (Runtime class dictionary)
- comp7.gui.battle_control.arena_info.arena_vos.TournamentComp7Keys — DECLARES_METHOD → comp7.gui.battle_control.arena_info.arena_vos.TournamentComp7Keys.getSortingKeys (Runtime class dictionary)
- comp7.gui.battle_control.arena_info.arena_vos.TournamentComp7Keys — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:53:21Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 9 relationships.
