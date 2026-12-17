# gui.impl.lobby.battle_matters.battle_matters_constants runtime API

- Module: gui.impl.lobby.battle_matters.battle_matters_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:21Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_matters.battle_matters_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CARDS_CONFIG_XML_PATH", 
    "Enum", 
    "QuestCardSections", 
    "SequenceNumber", 
    "absolute_import"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_constants.CARDS_CONFIG_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.battle_matters.battle_matters_constants.Enum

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

### gui.impl.lobby.battle_matters.battle_matters_constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_constants.Enum", 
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

### gui.impl.lobby.battle_matters.battle_matters_constants.QuestCardSections

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ID", 
    "LESSON_ID", 
    "SWF_PATH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_constants.SequenceNumber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FIRST", 
    "LAST", 
    "MIDDLE", 
    "SINGLE", 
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

- gui.impl.lobby.battle_matters.battle_matters_constants.Enum — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_constants.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_constants.QuestCardSections — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_constants.SequenceNumber — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:21Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 4 relationships.
