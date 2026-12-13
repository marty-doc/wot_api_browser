# LSFairplayVehicleBattleStatsComponent runtime API

- Module: LSFairplayVehicleBattleStatsComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:56Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### LSFairplayVehicleBattleStatsComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FairplayVehicleBattleStatsComponent", 
    "LSFairplayVehicleBattleStatsComponent", 
    "absolute_import"
  ]
}

### LSFairplayVehicleBattleStatsComponent.FairplayVehicleBattleStatsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSFairplayVehicleBattleStatsComponent.LSFairplayVehicleBattleStatsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "FairplayVehicleBattleStatsComponent.FairplayVehicleBattleStatsComponent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- LSFairplayVehicleBattleStatsComponent.FairplayVehicleBattleStatsComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSFairplayVehicleBattleStatsComponent.LSFairplayVehicleBattleStatsComponent — INHERITS → FairplayVehicleBattleStatsComponent.FairplayVehicleBattleStatsComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:56Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
