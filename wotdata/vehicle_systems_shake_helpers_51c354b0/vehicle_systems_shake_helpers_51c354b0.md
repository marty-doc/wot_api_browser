# vehicle_systems.shake_helpers runtime API

- Module: vehicle_systems.shake_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:28Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### vehicle_systems.shake_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "Math", 
    "ShakeReason", 
    "TankNodeNames", 
    "absolute_import", 
    "shakeMultiGunPlayerDynamicCamera", 
    "shakeMultiGunsPlayerDynamicCamera", 
    "shakePlayerDynamicCamera", 
    "typing"
  ]
}

### vehicle_systems.shake_helpers.ShakeReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "HIT", 
    "HIT_NO_DAMAGE", 
    "OWN_SHOT", 
    "OWN_SHOT_DELAYED", 
    "SPLASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.shake_helpers.TankNodeNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.shake_helpers.shakeMultiGunPlayerDynamicCamera

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.shake_helpers.shakeMultiGunsPlayerDynamicCamera

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.shake_helpers.shakePlayerDynamicCamera

- Kind: function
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

- vehicle_systems.shake_helpers.ShakeReason — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.shake_helpers.TankNodeNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.shake_helpers — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_systems.shake_helpers — IMPORTS → Math (Runtime module namespace reference)
- vehicle_systems.shake_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:28Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
