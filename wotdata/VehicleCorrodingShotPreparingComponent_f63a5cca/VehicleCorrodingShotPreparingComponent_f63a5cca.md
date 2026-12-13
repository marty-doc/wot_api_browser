# VehicleCorrodingShotPreparingComponent runtime API

- Module: VehicleCorrodingShotPreparingComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:32Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### VehicleCorrodingShotPreparingComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BattleRoyaleEquipments", 
    "BigWorld", 
    "VehicleCorrodingShotPreparingComponent", 
    "absolute_import"
  ]
}

### VehicleCorrodingShotPreparingComponent.BattleRoyaleEquipments

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AFTER_BURNING", 
    "ARCADE_SMOKE", 
    "BERSERKER", 
    "BOMBER", 
    "CLING_BRANDER", 
    "CORRODING_SHOT", 
    "FIRE_CIRCLE", 
    "HEAL_POINT", 
    "KAMIKAZE", 
    "LARGE_REPAIRKIT", 
    "MINE_FIELD", 
    "REGENERATION_KIT", 
    "REPAIR_POINT", 
    "SELF_BUFF", 
    "SHOT_PASSION", 
    "SMOKE", 
    "SMOKE_WITH_DAMAGE", 
    "THUNDER_STRIKE", 
    "TRAP_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleCorrodingShotPreparingComponent.VehicleCorrodingShotPreparingComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "EQUIPMENT_NAME"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VehicleCorrodingShotPreparingComponent.BattleRoyaleEquipments — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleCorrodingShotPreparingComponent.VehicleCorrodingShotPreparingComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleCorrodingShotPreparingComponent — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:32Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
