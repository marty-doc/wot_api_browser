# maps_training_common.helpers runtime API

- Module: maps_training_common.helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:01Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### maps_training_common.helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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
  "attribute_count": 9, 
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
  "callable": true
}

### maps_training_common.helpers.getMapsTrainingAwards

- Kind: function
- Signature: (mapRewards, historyBestResult, currentResult, mapComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### maps_training_common.helpers.getUpdatedScenarioProgress

- Kind: function
- Signature: (progress, team, veh_type, new_level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### maps_training_common.helpers.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### maps_training_common.helpers.packMapsTrainingRewards

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### maps_training_common.helpers.packMapsTrainingScenarios

- Kind: function
- Signature: (scenarios)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### maps_training_common.helpers.unpackMapsTrainingRewards

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### maps_training_common.helpers.unpackMapsTrainingScenarios

- Kind: function
- Signature: (scenarios)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### maps_training_common.helpers.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- maps_training_common.helpers — IMPORTS → bonus_readers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:01Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 1 relationships.
