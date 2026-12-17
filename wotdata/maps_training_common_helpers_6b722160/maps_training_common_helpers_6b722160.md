# maps_training_common.helpers runtime API

- Module: maps_training_common.helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:41Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### maps_training_common.helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "MAPS_REWARDS_INDEX", 
    "MAX_SCENARIO_PROGRESS", 
    "PROGRESS_DATA_MASK", 
    "VEHICLE_CLASSES", 
    "VEHICLE_CLASS_INDICES", 
    "VEHICLE_TYPE", 
    "absolute_import", 
    "bonus_readers", 
    "extractScenarioProgress", 
    "getMapsTrainingAwards", 
    "getUpdatedScenarioProgress", 
    "listvalues", 
    "packMapsTrainingRewards", 
    "packMapsTrainingScenarios", 
    "unpackMapsTrainingRewards", 
    "unpackMapsTrainingScenarios", 
    "viewitems"
  ]
}

### maps_training_common.helpers.MAX_SCENARIO_PROGRESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### maps_training_common.helpers.PROGRESS_DATA_MASK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### maps_training_common.helpers.VEHICLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL_TEAMS", 
    "ALL_TYPES", 
    "HEAVY", 
    "MEDIUM", 
    "OFFSET", 
    "TEAM1", 
    "TEAM2"
  ], 
  "bases": []
}

### maps_training_common.helpers.extractScenarioProgress

- Kind: function
- Signature: (progress, team, veh_type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "progress", 
      "team", 
      "veh_type"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/maps_training_common/helpers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### maps_training_common.helpers.getMapsTrainingAwards

- Kind: function
- Signature: (mapRewards, historyBestResult, currentResult, mapComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "mapRewards", 
      "historyBestResult", 
      "currentResult", 
      "mapComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/maps_training_common/helpers.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### maps_training_common.helpers.getUpdatedScenarioProgress

- Kind: function
- Signature: (progress, team, veh_type, new_level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "progress", 
      "team", 
      "veh_type", 
      "new_level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/maps_training_common/helpers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### maps_training_common.helpers.listvalues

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

### maps_training_common.helpers.packMapsTrainingRewards

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/maps_training_common/helpers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### maps_training_common.helpers.packMapsTrainingScenarios

- Kind: function
- Signature: (scenarios)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "scenarios"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/maps_training_common/helpers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### maps_training_common.helpers.unpackMapsTrainingRewards

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/maps_training_common/helpers.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### maps_training_common.helpers.unpackMapsTrainingScenarios

- Kind: function
- Signature: (scenarios)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "scenarios"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/maps_training_common/helpers.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### maps_training_common.helpers.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- maps_training_common.helpers — IMPORTS → bonus_readers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:41Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 1 relationships.
