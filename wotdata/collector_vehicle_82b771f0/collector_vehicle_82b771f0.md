# collector_vehicle runtime API

- Module: collector_vehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:35Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### collector_vehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CollectorVehicleConfig", 
    "CollectorVehicleConsts", 
    "absolute_import"
  ]
}

### collector_vehicle.CollectorVehicleConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CollectorVehicleConfig__config", 
    "isEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### collector_vehicle.CollectorVehicleConfig.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "collector_vehicle.CollectorVehicleConfig"
}

### collector_vehicle.CollectorVehicleConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COLLECTOR_MEDAL_PREFIX", 
    "COLLECTOR_VEHICLES_TAG", 
    "CONFIG_NAME", 
    "IS_ENABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- collector_vehicle.CollectorVehicleConfig — DECLARES_PROPERTY → collector_vehicle.CollectorVehicleConfig.isEnabled (Runtime property descriptor)
- collector_vehicle.CollectorVehicleConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- collector_vehicle.CollectorVehicleConsts — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:35Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
