# skeletons.gui.hangar_cameras runtime API

- Module: skeletons.gui.hangar_cameras
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:27Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### skeletons.gui.hangar_cameras

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "IHangarCameraSounds"
  ]
}

### skeletons.gui.hangar_cameras.IHangarCameraSounds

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

### skeletons.gui.hangar_cameras.IHangarCameraSounds.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.hangar_cameras.IHangarCameraSounds", 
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

### skeletons.gui.hangar_cameras.IHangarCameraSounds.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.hangar_cameras.IHangarCameraSounds", 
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

### skeletons.gui.hangar_cameras.IHangarCameraSounds.playMotionToMain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.hangar_cameras.IHangarCameraSounds", 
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

### skeletons.gui.hangar_cameras.IHangarCameraSounds.playMotionToObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.hangar_cameras.IHangarCameraSounds", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.hangar_cameras.IHangarCameraSounds — DECLARES_METHOD → skeletons.gui.hangar_cameras.IHangarCameraSounds.fini (Runtime class dictionary)
- skeletons.gui.hangar_cameras.IHangarCameraSounds — DECLARES_METHOD → skeletons.gui.hangar_cameras.IHangarCameraSounds.init (Runtime class dictionary)
- skeletons.gui.hangar_cameras.IHangarCameraSounds — DECLARES_METHOD → skeletons.gui.hangar_cameras.IHangarCameraSounds.playMotionToMain (Runtime class dictionary)
- skeletons.gui.hangar_cameras.IHangarCameraSounds — DECLARES_METHOD → skeletons.gui.hangar_cameras.IHangarCameraSounds.playMotionToObject (Runtime class dictionary)
- skeletons.gui.hangar_cameras.IHangarCameraSounds — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:27Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
