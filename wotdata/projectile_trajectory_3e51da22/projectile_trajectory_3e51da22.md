# projectile_trajectory runtime API

- Module: projectile_trajectory
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:29Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### projectile_trajectory

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BigWorld", 
    "Math", 
    "absolute_import", 
    "computeProjectileTrajectory", 
    "computeProjectileTrajectoryWithEnd", 
    "division", 
    "getShotAngles"
  ]
}

### projectile_trajectory.computeProjectileTrajectory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

wg_computeProjectileTrajectory(arg0: Vector3, arg1: Vector3, arg2: Vector3, arg3: float, arg4: float) -> BW::ScriptList


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "wg_computeProjectileTrajectory(arg0: Vector3, arg1: Vector3, arg2: Vector3, arg3: float, arg4: float) -> BW::ScriptList\n", 
    "kind": "native_callable"
  }
}

### projectile_trajectory.computeProjectileTrajectoryWithEnd

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

wg_computeProjectileTrajectoryWithEnd(arg0: Vector3, arg1: Vector3, arg2: Vector3, arg3: Vector3, arg4: float) -> BW::ScriptList


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "wg_computeProjectileTrajectoryWithEnd(arg0: Vector3, arg1: Vector3, arg2: Vector3, arg3: Vector3, arg4: float) -> BW::ScriptList\n", 
    "kind": "native_callable"
  }
}

### projectile_trajectory.getShotAngles

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "vehTypeDescr", 
      "vehMatrix", 
      "point", 
      "overrideGunPosition", 
      "overrideShotDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/projectile_trajectory.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- projectile_trajectory — IMPORTS → BigWorld (Runtime module namespace reference)
- projectile_trajectory — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:29Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 2 relationships.
