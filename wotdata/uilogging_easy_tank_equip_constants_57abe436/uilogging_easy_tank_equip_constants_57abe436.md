# uilogging.easy_tank_equip.constants runtime API

- Module: uilogging.easy_tank_equip.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:58Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### uilogging.easy_tank_equip.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EasyTankEquipLogActions", 
    "EasyTankEquipLogItems", 
    "EasyTankEquipSwapInitiators", 
    "Enum", 
    "FEATURE", 
    "ITEM_TYPES", 
    "ITEM_TYPE_NAMES", 
    "absolute_import"
  ]
}

### uilogging.easy_tank_equip.constants.EasyTankEquipLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CLICK", 
    "CLOSE", 
    "OPEN", 
    "SWAP_SLOTS", 
    "SWITCH_PRESET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.easy_tank_equip.constants.EasyTankEquipLogItems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "APPLY_BUTTON", 
    "CANCEL_BUTTON", 
    "CONSUMABLES", 
    "CREW", 
    "MAIN_VIEW", 
    "OPT_DEVICES", 
    "SHELLS", 
    "STYLES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.easy_tank_equip.constants.EasyTankEquipSwapInitiators

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DRAG_AND_DROP", 
    "SWAP_BUTTON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.easy_tank_equip.constants.Enum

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

### uilogging.easy_tank_equip.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.easy_tank_equip.constants.Enum", 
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

### uilogging.easy_tank_equip.constants.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.easy_tank_equip.constants.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- uilogging.easy_tank_equip.constants.EasyTankEquipLogActions — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.easy_tank_equip.constants.EasyTankEquipLogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.easy_tank_equip.constants.EasyTankEquipLogItems — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.easy_tank_equip.constants.EasyTankEquipLogItems — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.easy_tank_equip.constants.EasyTankEquipSwapInitiators — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.easy_tank_equip.constants.EasyTankEquipSwapInitiators — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.easy_tank_equip.constants.Enum — DECLARES_METHOD → uilogging.easy_tank_equip.constants.Enum._convert (Runtime class dictionary)
- uilogging.easy_tank_equip.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.easy_tank_equip.constants — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:58Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 9 relationships.
