# battle_royale.gui.impl.gen.view_models.views.lobby.enums runtime API

- Module: battle_royale.gui.impl.gen.view_models.views.lobby.enums
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:17Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.gen.view_models.views.lobby.enums

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CoinType", 
    "Enum", 
    "SubMode"
  ]
}

### battle_royale.gui.impl.gen.view_models.views.lobby.enums.CoinType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BRCOIN", 
    "STPCOIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battle_royale.gui.impl.gen.view_models.views.lobby.enums.Enum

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

### battle_royale.gui.impl.gen.view_models.views.lobby.enums.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.enums.Enum", 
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

### battle_royale.gui.impl.gen.view_models.views.lobby.enums.SubMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT", 
    "STPATRICK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.impl.gen.view_models.views.lobby.enums.CoinType — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.gen.view_models.views.lobby.enums.Enum — DECLARES_METHOD → battle_royale.gui.impl.gen.view_models.views.lobby.enums.Enum._convert (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.enums.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.gen.view_models.views.lobby.enums.SubMode — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:17Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
