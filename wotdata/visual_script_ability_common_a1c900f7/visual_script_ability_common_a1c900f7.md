# visual_script.ability_common runtime API

- Module: visual_script.ability_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:53Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### visual_script.ability_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "EQUIPMENT_ERROR_STATES", 
    "EQUIPMENT_STAGES", 
    "EquipmentErrorState", 
    "Stage", 
    "VScriptEnum", 
    "absolute_import", 
    "typing"
  ]
}

### visual_script.ability_common.EQUIPMENT_ERROR_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "ALREADY_ACTIVATED", 
    "CANNOT_BE_ACTIVATED", 
    "CAN_BE_ACTIVATED", 
    "GUN_TEMPERATURE_LOW", 
    "NOT_SUITABLE_LOADING_STATE", 
    "NO_DAMAGED_ENEMY_VEHICLES", 
    "VEHICLE_IS_NOT_DAMAGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.ability_common.EQUIPMENT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### visual_script.ability_common.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.ability_common.EQUIPMENT_STAGES"
}

### visual_script.ability_common.EquipmentErrorState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script.ability_common.EquipmentErrorState.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.ability_common.EquipmentErrorState"
}

### visual_script.ability_common.EquipmentErrorState.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.ability_common.EquipmentErrorState"
}

### visual_script.ability_common.Stage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script.ability_common.Stage.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.ability_common.Stage"
}

### visual_script.ability_common.Stage.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.ability_common.Stage"
}

### visual_script.ability_common.VScriptEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "slotType", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.ability_common.VScriptEnum._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.ability_common.VScriptEnum"
}

### visual_script.ability_common.VScriptEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.ability_common.VScriptEnum"
}

### visual_script.ability_common.VScriptEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.ability_common.VScriptEnum"
}

### visual_script.ability_common.VScriptEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.ability_common.VScriptEnum"
}

### visual_script.ability_common.VScriptEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.ability_common.VScriptEnum"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- visual_script.ability_common.EQUIPMENT_ERROR_STATES — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.ability_common.EQUIPMENT_STAGES — DECLARES_METHOD → visual_script.ability_common.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- visual_script.ability_common.EquipmentErrorState — DECLARES_METHOD → visual_script.ability_common.EquipmentErrorState.vs_enum (Runtime class dictionary)
- visual_script.ability_common.EquipmentErrorState — DECLARES_METHOD → visual_script.ability_common.EquipmentErrorState.vs_name (Runtime class dictionary)
- visual_script.ability_common.EquipmentErrorState — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.ability_common.Stage — DECLARES_METHOD → visual_script.ability_common.Stage.vs_enum (Runtime class dictionary)
- visual_script.ability_common.Stage — DECLARES_METHOD → visual_script.ability_common.Stage.vs_name (Runtime class dictionary)
- visual_script.ability_common.Stage — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.ability_common.VScriptEnum — DECLARES_METHOD → visual_script.ability_common.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script.ability_common.VScriptEnum — DECLARES_METHOD → visual_script.ability_common.VScriptEnum.slotType (Runtime class dictionary)
- visual_script.ability_common.VScriptEnum — DECLARES_METHOD → visual_script.ability_common.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script.ability_common.VScriptEnum — DECLARES_METHOD → visual_script.ability_common.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script.ability_common.VScriptEnum — DECLARES_METHOD → visual_script.ability_common.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script.ability_common.VScriptEnum — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.ability_common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:53Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
