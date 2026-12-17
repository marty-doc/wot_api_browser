# story_mode_common.configs.task_conditions runtime API

- Module: story_mode_common.configs.task_conditions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:29Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### story_mode_common.configs.task_conditions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "SLOT_TYPE", 
    "TaskConditionType", 
    "_VALUE_FIELD_BY_TYPE", 
    "_VSE_SLOT_BY_TYPE", 
    "absolute_import", 
    "enum", 
    "fields"
  ]
}

### story_mode_common.configs.task_conditions.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode_common.configs.task_conditions.TaskConditionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FLOAT", 
    "INT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getSchemaFieldType", 
    "getVseSlotType"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode_common.configs.task_conditions.TaskConditionType.getSchemaFieldType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.task_conditions.TaskConditionType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/task_conditions.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.task_conditions.TaskConditionType.getVseSlotType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.task_conditions.TaskConditionType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/task_conditions.py", 
    "first_line": 18, 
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

- story_mode_common.configs.task_conditions.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode_common.configs.task_conditions.TaskConditionType — DECLARES_METHOD → story_mode_common.configs.task_conditions.TaskConditionType.getSchemaFieldType (Runtime class dictionary)
- story_mode_common.configs.task_conditions.TaskConditionType — DECLARES_METHOD → story_mode_common.configs.task_conditions.TaskConditionType.getVseSlotType (Runtime class dictionary)
- story_mode_common.configs.task_conditions.TaskConditionType — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode_common.configs.task_conditions.TaskConditionType — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode_common.configs.task_conditions — IMPORTS → dict2model.fields (Runtime module namespace reference)
- story_mode_common.configs.task_conditions — IMPORTS → enum (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:29Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 7 relationships.
