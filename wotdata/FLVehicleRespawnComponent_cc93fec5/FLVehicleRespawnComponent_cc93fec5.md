# FLVehicleRespawnComponent runtime API

- Module: FLVehicleRespawnComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:17Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### FLVehicleRespawnComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FLVehicleRespawnComponent", 
    "RespawnDestroyEffect", 
    "VehicleRespawnComponent", 
    "absolute_import"
  ]
}

### FLVehicleRespawnComponent.FLVehicleRespawnComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_explodeVehicleBeforeRespawn"
  ], 
  "bases": [
    "VehicleRespawnComponent.VehicleRespawnComponent"
  ]
}

### FLVehicleRespawnComponent.FLVehicleRespawnComponent._explodeVehicleBeforeRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLVehicleRespawnComponent.FLVehicleRespawnComponent"
}

### FLVehicleRespawnComponent.RespawnDestroyEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_RespawnDestroyEffect__playDestroyEffect", 
    "play"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### FLVehicleRespawnComponent.RespawnDestroyEffect._RespawnDestroyEffect__playDestroyEffect

- Kind: method
- Signature: (cls, entity, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLVehicleRespawnComponent.RespawnDestroyEffect"
}

### FLVehicleRespawnComponent.RespawnDestroyEffect.play

- Kind: method
- Signature: (cls, vehicle_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLVehicleRespawnComponent.RespawnDestroyEffect"
}

### FLVehicleRespawnComponent.VehicleRespawnComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_explodeVehicleBeforeRespawn", 
    "_onVehicleAppeared", 
    "_respawnVehicle", 
    "chooseSpawnGroup", 
    "guiSessionProvider", 
    "onDestroy", 
    "onSetSpawnTime", 
    "onVehicleRespawned", 
    "set_respawnState", 
    "set_spawnTime", 
    "waitForRespawnReadiness"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### FLVehicleRespawnComponent.VehicleRespawnComponent._explodeVehicleBeforeRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLVehicleRespawnComponent.VehicleRespawnComponent"
}

### FLVehicleRespawnComponent.VehicleRespawnComponent._onVehicleAppeared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLVehicleRespawnComponent.VehicleRespawnComponent"
}

### FLVehicleRespawnComponent.VehicleRespawnComponent._respawnVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLVehicleRespawnComponent.VehicleRespawnComponent"
}

### FLVehicleRespawnComponent.VehicleRespawnComponent.chooseSpawnGroup

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLVehicleRespawnComponent.VehicleRespawnComponent"
}

### FLVehicleRespawnComponent.VehicleRespawnComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLVehicleRespawnComponent.VehicleRespawnComponent"
}

### FLVehicleRespawnComponent.VehicleRespawnComponent.set_respawnState

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLVehicleRespawnComponent.VehicleRespawnComponent"
}

### FLVehicleRespawnComponent.VehicleRespawnComponent.set_spawnTime

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLVehicleRespawnComponent.VehicleRespawnComponent"
}

### FLVehicleRespawnComponent.VehicleRespawnComponent.waitForRespawnReadiness

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLVehicleRespawnComponent.VehicleRespawnComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- FLVehicleRespawnComponent.FLVehicleRespawnComponent — DECLARES_METHOD → FLVehicleRespawnComponent.FLVehicleRespawnComponent._explodeVehicleBeforeRespawn (Runtime class dictionary)
- FLVehicleRespawnComponent.FLVehicleRespawnComponent — INHERITS → VehicleRespawnComponent.VehicleRespawnComponent (Runtime class __bases__)
- FLVehicleRespawnComponent.RespawnDestroyEffect — DECLARES_METHOD → FLVehicleRespawnComponent.RespawnDestroyEffect._RespawnDestroyEffect__playDestroyEffect (Runtime class dictionary)
- FLVehicleRespawnComponent.RespawnDestroyEffect — DECLARES_METHOD → FLVehicleRespawnComponent.RespawnDestroyEffect.play (Runtime class dictionary)
- FLVehicleRespawnComponent.RespawnDestroyEffect — INHERITS → __builtin__.object (Runtime class __bases__)
- FLVehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → FLVehicleRespawnComponent.VehicleRespawnComponent._explodeVehicleBeforeRespawn (Runtime class dictionary)
- FLVehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → FLVehicleRespawnComponent.VehicleRespawnComponent._onVehicleAppeared (Runtime class dictionary)
- FLVehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → FLVehicleRespawnComponent.VehicleRespawnComponent._respawnVehicle (Runtime class dictionary)
- FLVehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → FLVehicleRespawnComponent.VehicleRespawnComponent.chooseSpawnGroup (Runtime class dictionary)
- FLVehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → FLVehicleRespawnComponent.VehicleRespawnComponent.onDestroy (Runtime class dictionary)
- FLVehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → FLVehicleRespawnComponent.VehicleRespawnComponent.set_respawnState (Runtime class dictionary)
- FLVehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → FLVehicleRespawnComponent.VehicleRespawnComponent.set_spawnTime (Runtime class dictionary)
- FLVehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → FLVehicleRespawnComponent.VehicleRespawnComponent.waitForRespawnReadiness (Runtime class dictionary)
- FLVehicleRespawnComponent.VehicleRespawnComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:30Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 14 relationships.
