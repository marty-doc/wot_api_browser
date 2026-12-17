# gui.game_control.wotlda.constants runtime API

- Module: gui.game_control.wotlda.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:06Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.game_control.wotlda.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "EQUIPMENT_ARCHETYPE_1", 
    "EQUIPMENT_ARCHETYPE_2", 
    "EQUIPMENT_ARCHETYPE_3", 
    "ExpectedArchetypes", 
    "LAST_UPDATE_TIMESTAMP", 
    "LOADOUT_USAGE_PERCENTAGE", 
    "OptDeviceAssistType", 
    "SupportedWTRRange", 
    "SupportedWotldaLoadoutType", 
    "absolute_import", 
    "enum", 
    "listvalues"
  ]
}

### gui.game_control.wotlda.constants.EQUIPMENT_ARCHETYPE_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wotlda.constants.EQUIPMENT_ARCHETYPE_2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wotlda.constants.EQUIPMENT_ARCHETYPE_3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wotlda.constants.LAST_UPDATE_TIMESTAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wotlda.constants.LOADOUT_USAGE_PERCENTAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wotlda.constants.OptDeviceAssistType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMBINED", 
    "LINKED", 
    "NODATA", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.wotlda.constants.SupportedWTRRange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "GOLD", 
    "LEGEND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "allRanges"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.wotlda.constants.SupportedWTRRange.allRanges

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.constants.SupportedWTRRange", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/constants.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.constants.SupportedWotldaLoadoutType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREW", 
    "EASY_TANK_EQUIP", 
    "ONSLAUGHT", 
    "RANDOM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.wotlda.constants.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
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

- gui.game_control.wotlda.constants.OptDeviceAssistType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.wotlda.constants.SupportedWTRRange — DECLARES_METHOD → gui.game_control.wotlda.constants.SupportedWTRRange.allRanges (Runtime class dictionary)
- gui.game_control.wotlda.constants.SupportedWTRRange — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.wotlda.constants.SupportedWotldaLoadoutType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.wotlda.constants — IMPORTS → enum (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:06Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 5 relationships.
