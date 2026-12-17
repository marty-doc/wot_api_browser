# gui.hangar_cameras runtime API

- Module: gui.hangar_cameras
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:37Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.hangar_cameras

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "IHangarCameraSounds", 
    "c11n_hangar_camera_manager", 
    "getHangarCamerasConfig", 
    "hangar_camera_common", 
    "hangar_camera_flyby", 
    "hangar_camera_idle", 
    "hangar_camera_parallax", 
    "hangar_camera_settings_listener", 
    "hangar_camera_sounds", 
    "hangar_camera_yaw_filter", 
    "hangar_space_listener"
  ]
}

### gui.hangar_cameras.IHangarCameraSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fini", 
    "init", 
    "playMotionToMain", 
    "playMotionToObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.IHangarCameraSounds.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.IHangarCameraSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/hangar_cameras.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.IHangarCameraSounds.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.IHangarCameraSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/hangar_cameras.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.IHangarCameraSounds.playMotionToMain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.IHangarCameraSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/hangar_cameras.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.IHangarCameraSounds.playMotionToObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.IHangarCameraSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/hangar_cameras.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.getHangarCamerasConfig

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "manager"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/__init__.py", 
    "first_line": 8, 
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

- gui.hangar_cameras.IHangarCameraSounds — DECLARES_METHOD → gui.hangar_cameras.IHangarCameraSounds.fini (Runtime class dictionary)
- gui.hangar_cameras.IHangarCameraSounds — DECLARES_METHOD → gui.hangar_cameras.IHangarCameraSounds.init (Runtime class dictionary)
- gui.hangar_cameras.IHangarCameraSounds — DECLARES_METHOD → gui.hangar_cameras.IHangarCameraSounds.playMotionToMain (Runtime class dictionary)
- gui.hangar_cameras.IHangarCameraSounds — DECLARES_METHOD → gui.hangar_cameras.IHangarCameraSounds.playMotionToObject (Runtime class dictionary)
- gui.hangar_cameras.IHangarCameraSounds — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras — IMPORTS → gui.hangar_cameras.c11n_hangar_camera_manager (Runtime module namespace reference)
- gui.hangar_cameras — IMPORTS → gui.hangar_cameras.hangar_camera_common (Runtime module namespace reference)
- gui.hangar_cameras — IMPORTS → gui.hangar_cameras.hangar_camera_flyby (Runtime module namespace reference)
- gui.hangar_cameras — IMPORTS → gui.hangar_cameras.hangar_camera_idle (Runtime module namespace reference)
- gui.hangar_cameras — IMPORTS → gui.hangar_cameras.hangar_camera_parallax (Runtime module namespace reference)
- gui.hangar_cameras — IMPORTS → gui.hangar_cameras.hangar_camera_settings_listener (Runtime module namespace reference)
- gui.hangar_cameras — IMPORTS → gui.hangar_cameras.hangar_camera_sounds (Runtime module namespace reference)
- gui.hangar_cameras — IMPORTS → gui.hangar_cameras.hangar_camera_yaw_filter (Runtime module namespace reference)
- gui.hangar_cameras — IMPORTS → gui.hangar_cameras.hangar_space_listener (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:37Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 14 relationships.
