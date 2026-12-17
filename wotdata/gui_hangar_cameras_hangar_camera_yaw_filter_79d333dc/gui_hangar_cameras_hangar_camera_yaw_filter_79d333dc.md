# gui.hangar_cameras.hangar_camera_yaw_filter runtime API

- Module: gui.hangar_cameras.hangar_camera_yaw_filter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:40Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.hangar_cameras.hangar_camera_yaw_filter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "HangarCameraYawFilter", 
    "_EPS", 
    "math", 
    "math_utils"
  ]
}

### gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HangarCameraYawFilter__normalize", 
    "_HangarCameraYawFilter__refresh", 
    "getNextYaw", 
    "toLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter._HangarCameraYawFilter__normalize

- Kind: method
- Signature: (self, angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "angle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_yaw_filter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter._HangarCameraYawFilter__refresh

- Kind: method
- Signature: (self, angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "angle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_yaw_filter.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter.getNextYaw

- Kind: method
- Signature: (self, currentYaw, targetYaw, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currentYaw", 
      "targetYaw", 
      "delta"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_yaw_filter.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter.toLimit

- Kind: method
- Signature: (self, inAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inAngle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_yaw_filter.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_yaw_filter._EPS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter._HangarCameraYawFilter__normalize (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter._HangarCameraYawFilter__refresh (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter.getNextYaw (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter.toLimit (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_yaw_filter — IMPORTS → math (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_yaw_filter — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:40Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 7 relationships.
