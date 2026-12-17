# VehicleAchievementsComponent runtime API

- Module: VehicleAchievementsComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:26Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### VehicleAchievementsComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BigWorld", 
    "ID2NAME", 
    "VehicleAchievementsComponent", 
    "absolute_import", 
    "logger", 
    "logging"
  ]
}

### VehicleAchievementsComponent.VehicleAchievementsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setSlice_achievements"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### VehicleAchievementsComponent.VehicleAchievementsComponent.setSlice_achievements

- Kind: method
- Signature: (self, changePath, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAchievementsComponent.VehicleAchievementsComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "changePath", 
      "oldValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "in_battle_achievements/scripts/client/VehicleAchievementsComponent.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleAchievementsComponent.logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VehicleAchievementsComponent.VehicleAchievementsComponent — DECLARES_METHOD → VehicleAchievementsComponent.VehicleAchievementsComponent.setSlice_achievements (Runtime class dictionary)
- VehicleAchievementsComponent.VehicleAchievementsComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleAchievementsComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- VehicleAchievementsComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- VehicleAchievementsComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:26Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 5 relationships.
