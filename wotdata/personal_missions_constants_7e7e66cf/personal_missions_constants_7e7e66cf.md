# personal_missions_constants runtime API

- Module: personal_missions_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:15Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### personal_missions_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AverageDescription", 
    "CONDITION_ICON", 
    "CONFIG_KEYS", 
    "CONTAINER", 
    "CRIT_TYPES", 
    "DESCRIPTIONS", 
    "DISPLAY_TYPE", 
    "HeaderDescription", 
    "IClientDescription", 
    "MISSION_TYPES", 
    "MULTIPLIER_SCOPE", 
    "MULTIPLIER_TYPE", 
    "PROCESSOR_PARAMETERS", 
    "PROGRESS_TEMPLATE", 
    "RegularDescription", 
    "TARGET_NATIONS", 
    "VEHICLE_RESTRICTION_MAX_LEVEL", 
    "VEHICLE_RESTRICTION_MIN_LEVEL", 
    "VISIBLE_SCOPE"
  ]
}

### personal_missions_constants.AverageDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "counterID", 
    "iconID", 
    "isInOrGroup", 
    "limiterID", 
    "priority"
  ], 
  "bases": [
    "personal_missions_constants.RegularDescription"
  ]
}

### personal_missions_constants.CONDITION_ICON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "ASSIST", 
    "ASSIST_RADIO", 
    "ASSIST_STUN", 
    "ASSIST_STUN_DURATION", 
    "ASSIST_STUN_MULTY", 
    "ASSIST_TRACK", 
    "AWARD", 
    "BARREL_MARK", 
    "BASE_CAPTURE", 
    "BASE_DEF", 
    "BATTLES", 
    "CREDITS", 
    "DAMAGE", 
    "DAMAGE_BLOCK", 
    "DISCOVER", 
    "EXPERIENCE", 
    "FIRE", 
    "FOLDER", 
    "GET_DAMAGE", 
    "GET_HIT", 
    "HIT", 
    "HURT_1SHOT", 
    "HURT_VEHICLES", 
    "IMPROVE", 
    "KILL_1SHOT", 
    "KILL_VEHICLES", 
    "MAIN_REPEAT", 
    "MASTER", 
    "METERS", 
    "MODULE_CRIT", 
    "PREPARATION", 
    "PRESTIGE_POINTS", 
    "RAM", 
    "RANK_UP", 
    "SAVE_HP", 
    "SEC_ALIVE", 
    "SURVIVE", 
    "TIMES_GET_DAMAGE", 
    "TOP", 
    "WIN"
  ], 
  "bases": []
}

### personal_missions_constants.CONFIG_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLES_UNIQUE_VEHICLES", 
    "GOAL", 
    "IS_AWARD", 
    "IS_MAIN", 
    "PARAMS", 
    "UNIQUE_BATTLES_COUNT", 
    "UNIQUE_VEHICLE", 
    "VISIBLE_SCOPE"
  ], 
  "bases": []
}

### personal_missions_constants.CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BODY", 
    "HEADER"
  ], 
  "bases": []
}

### personal_missions_constants.CRIT_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL_MODULES", 
    "DESTROYED_INNER_MODULES_AND_TANKMAN", 
    "DESTROYED_TRACKS", 
    "INNER_MODULES_AND_TANKMEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### personal_missions_constants.DESCRIPTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AVERAGE", 
    "HEADER", 
    "REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### personal_missions_constants.DISPLAY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BIATHLON", 
    "COUNTER", 
    "LIMITED", 
    "NONE", 
    "SERIES", 
    "SIMPLE"
  ], 
  "bases": []
}

### personal_missions_constants.HeaderDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "displayType", 
    "getContainerType", 
    "isInOrGroup"
  ], 
  "bases": [
    "personal_missions_constants.IClientDescription"
  ]
}

### personal_missions_constants.HeaderDescription.getContainerType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions_constants.HeaderDescription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/personal_missions_constants.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### personal_missions_constants.IClientDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getContainerType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### personal_missions_constants.IClientDescription.getContainerType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions_constants.IClientDescription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/personal_missions_constants.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### personal_missions_constants.MISSION_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ASSIST", 
    "AUTO", 
    "DAMAGE", 
    "KILL", 
    "WIN"
  ], 
  "bases": []
}

### personal_missions_constants.MULTIPLIER_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CARD", 
    "POST_BATTLE"
  ], 
  "bases": []
}

### personal_missions_constants.MULTIPLIER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ATTEMPTS", 
    "PROGRESS"
  ], 
  "bases": []
}

### personal_missions_constants.PROCESSOR_PARAMETERS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "ASSIST_TYPES", 
    "ATTACKER_CLASSES", 
    "ATTACKER_DEALT_MORE_DAMAGE", 
    "ATTACKER_MOVING_SPEED_GREATER_OR_EQUAL", 
    "ATTACKER_STAY_ALIVE", 
    "ATTACKER_UNHARMED", 
    "ATTACKER_WAS_INVISIBLE", 
    "ATTACK_REASONS", 
    "CRIT_TYPES", 
    "DAMAGE_DEALT", 
    "DESIRED_POSITION", 
    "DIRECT_HITS_RECEIVED", 
    "DISTANCE_GREATER_OR_EQUAL", 
    "DISTANCE_IN_VISION_RADIUS", 
    "DISTANCE_SHORTER_OR_EQUAL", 
    "HITS", 
    "MARK_OF_MASTERY", 
    "MEDAL", 
    "SHOULD_BE_INVISIBLE", 
    "SHOULD_BE_UNSPOTTED", 
    "STUN_SEVERAL_TARGETS", 
    "TARGET_ALLIANCE", 
    "TARGET_CLASSES", 
    "TARGET_IMMOBILIZED", 
    "TARGET_IS_MOVING", 
    "TARGET_IS_NOT_SPOTTED", 
    "TARGET_IS_STATIONARY", 
    "TARGET_LEVEL_DIFF", 
    "TARGET_LEVEL_GREATER_OR_EQUAL", 
    "TARGET_NATIONS", 
    "UNIQUE_ATTACKER", 
    "UNIQUE_TARGET", 
    "VEHICLE_HEALTH_FACTOR"
  ], 
  "bases": []
}

### personal_missions_constants.PROGRESS_TEMPLATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BIATHLON", 
    "BINARY", 
    "COUNTER", 
    "VALUE"
  ], 
  "bases": []
}

### personal_missions_constants.RegularDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getContainerType", 
    "iconID", 
    "isInOrGroup", 
    "limiterID", 
    "priority"
  ], 
  "bases": [
    "personal_missions_constants.IClientDescription"
  ]
}

### personal_missions_constants.RegularDescription.getContainerType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions_constants.RegularDescription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/personal_missions_constants.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### personal_missions_constants.TARGET_NATIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ANOTHER_ALLIANCE", 
    "SAME_ALLIANCE"
  ], 
  "bases": []
}

### personal_missions_constants.VEHICLE_RESTRICTION_MAX_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### personal_missions_constants.VEHICLE_RESTRICTION_MIN_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### personal_missions_constants.VISIBLE_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BATTLE", 
    "HANGAR"
  ], 
  "bases": []
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- personal_missions_constants.AverageDescription — INHERITS → personal_missions_constants.RegularDescription (Runtime class __bases__)
- personal_missions_constants.CRIT_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- personal_missions_constants.DESCRIPTIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- personal_missions_constants.HeaderDescription — DECLARES_METHOD → personal_missions_constants.HeaderDescription.getContainerType (Runtime class dictionary)
- personal_missions_constants.HeaderDescription — INHERITS → personal_missions_constants.IClientDescription (Runtime class __bases__)
- personal_missions_constants.IClientDescription — DECLARES_METHOD → personal_missions_constants.IClientDescription.getContainerType (Runtime class dictionary)
- personal_missions_constants.IClientDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- personal_missions_constants.RegularDescription — DECLARES_METHOD → personal_missions_constants.RegularDescription.getContainerType (Runtime class dictionary)
- personal_missions_constants.RegularDescription — INHERITS → personal_missions_constants.IClientDescription (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:15Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 9 relationships.
