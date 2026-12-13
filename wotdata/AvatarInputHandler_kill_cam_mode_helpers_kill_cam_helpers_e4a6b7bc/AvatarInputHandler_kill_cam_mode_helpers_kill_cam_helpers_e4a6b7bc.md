# AvatarInputHandler.kill_cam_mode_helpers.kill_cam_helpers runtime API

- Module: AvatarInputHandler.kill_cam_mode_helpers.kill_cam_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:39Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### AvatarInputHandler.kill_cam_mode_helpers.kill_cam_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Math", 
    "_SHELL_TRAJECTORY_EPSILON_CAMERA", 
    "absolute_import", 
    "calculateSPGTrajectory", 
    "computeProjectileTrajectoryWithEnd", 
    "getMiddlePointWithOffset"
  ]
}

### AvatarInputHandler.kill_cam_mode_helpers.kill_cam_helpers._SHELL_TRAJECTORY_EPSILON_CAMERA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.kill_cam_mode_helpers.kill_cam_helpers.calculateSPGTrajectory

- Kind: function
- Signature: (start, end, velocity, gravity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.kill_cam_mode_helpers.kill_cam_helpers.computeProjectileTrajectoryWithEnd

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

wg_computeProjectileTrajectoryWithEnd(arg0: Vector3, arg1: Vector3, arg2: Vector3, arg3: Vector3, arg4: float) -> BW::ScriptList


Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.kill_cam_mode_helpers.kill_cam_helpers.getMiddlePointWithOffset

- Kind: function
- Signature: (points, direction, offset)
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

- AvatarInputHandler.kill_cam_mode_helpers.kill_cam_helpers — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:39Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 1 relationships.
