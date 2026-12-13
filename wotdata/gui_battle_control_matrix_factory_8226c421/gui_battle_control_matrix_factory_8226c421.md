# gui.battle_control.matrix_factory runtime API

- Module: gui.battle_control.matrix_factory
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:17Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.battle_control.matrix_factory

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_WARNING", 
    "Math", 
    "VEHICLE_LOCATION", 
    "absolute_import", 
    "convertToLastSpottedVehicleMP", 
    "getEntityMatrix", 
    "getInputHandler", 
    "getVehicleMPAndLocation", 
    "makeArcadeCameraMatrix", 
    "makeAttachedVehicleMatrix", 
    "makeDefaultCameraMatrix", 
    "makeOwnVehicleMatrix", 
    "makePositionMP", 
    "makePostmortemCameraMatrix", 
    "makeStrategicCameraMatrix", 
    "makeVehicleEntityMP", 
    "makeVehicleEntityMPCopy", 
    "makeVehicleMPByLocation", 
    "makeVehicleTurretMatrixMP"
  ]
}

### gui.battle_control.matrix_factory.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.matrix_factory.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.matrix_factory.VEHICLE_LOCATION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AOI", 
    "AOI_TO_FAR", 
    "FAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.matrix_factory.convertToLastSpottedVehicleMP

- Kind: function
- Signature: (matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.matrix_factory.getEntityMatrix

- Kind: function
- Signature: (entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.matrix_factory.getInputHandler

- Kind: function
- Signature: (avatar=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.matrix_factory.getVehicleMPAndLocation

- Kind: function
- Signature: (vehicleID, positions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.matrix_factory.makeArcadeCameraMatrix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.matrix_factory.makeAttachedVehicleMatrix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.matrix_factory.makeDefaultCameraMatrix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.matrix_factory.makeOwnVehicleMatrix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.matrix_factory.makePositionMP

- Kind: function
- Signature: (position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.matrix_factory.makePostmortemCameraMatrix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.matrix_factory.makeStrategicCameraMatrix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.matrix_factory.makeVehicleEntityMP

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.matrix_factory.makeVehicleEntityMPCopy

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.matrix_factory.makeVehicleMPByLocation

- Kind: function
- Signature: (vehicleID, location, positions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.matrix_factory.makeVehicleTurretMatrixMP

- Kind: function
- Signature: ()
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

- gui.battle_control.matrix_factory.VEHICLE_LOCATION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.matrix_factory — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.matrix_factory — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:17Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 3 relationships.
