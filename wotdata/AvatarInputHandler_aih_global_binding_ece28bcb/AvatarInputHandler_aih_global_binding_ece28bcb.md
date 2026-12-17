# AvatarInputHandler.aih_global_binding runtime API

- Module: AvatarInputHandler.aih_global_binding
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:51Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### AvatarInputHandler.aih_global_binding

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BINDING_ID", 
    "CTRL_MODE_NAME", 
    "DEFAULT_GUN_MARKER_STATE", 
    "GUN_MARKER_FLAG", 
    "Math", 
    "STRATEGIC_CAMERA", 
    "SoftException", 
    "_DEFAULT_VALUES", 
    "_FLOAT_EPSILON", 
    "_GlobalDataDescriptor", 
    "_Observable", 
    "_ObservableVector2", 
    "_logger", 
    "absolute_import", 
    "bindRO", 
    "bindRW", 
    "clear", 
    "logging", 
    "subscribe", 
    "unsubscribe", 
    "viewitems"
  ]
}

### AvatarInputHandler.aih_global_binding.BINDING_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AIM_OFFSET", 
    "CLIENT_GUN_MARKER_DATA_PROVIDER", 
    "CLIENT_GUN_MARKER_STATE", 
    "CLIENT_SPG_GUN_MARKER_DATA_PROVIDER", 
    "CTRL_MODE_NAME", 
    "DUAL_ACC_GUN_MARKER_DATA_PROVIDER", 
    "DUAL_ACC_GUN_MARKER_STATE", 
    "GUN_MARKERS_FLAGS", 
    "MULTI_GUN_COLLISIONS", 
    "RANGE", 
    "SERVER_GUN_MARKER_DATA_PROVIDER", 
    "SERVER_GUN_MARKER_STATE", 
    "SERVER_SPG_GUN_MARKER_DATA_PROVIDER", 
    "SPG_SHOTS_INDICATOR_STATE", 
    "STRATEGIC_CAMERA", 
    "ZOOM_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.aih_global_binding.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.aih_global_binding.DEFAULT_GUN_MARKER_STATE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "aih_constants.GunMarkerState"
}

### AvatarInputHandler.aih_global_binding.GUN_MARKER_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ARTY_HIT_ENABLED", 
    "CLIENT_MODE_ENABLED", 
    "CONTROL_ENABLED", 
    "SERVER_MODE_ENABLED", 
    "UNDEFINED", 
    "VIDEO_MODE_ENABLED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### AvatarInputHandler.aih_global_binding.STRATEGIC_CAMERA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AERIAL", 
    "DEFAULT", 
    "TRAJECTORY"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### AvatarInputHandler.aih_global_binding.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### AvatarInputHandler.aih_global_binding._FLOAT_EPSILON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.aih_global_binding._GlobalDataDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_GlobalDataDescriptor__bindingID", 
    "_GlobalDataDescriptor__reader", 
    "_GlobalDataDescriptor__storage", 
    "_GlobalDataDescriptor__writer", 
    "clear", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.aih_global_binding._GlobalDataDescriptor.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.aih_global_binding._GlobalDataDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/aih_global_binding.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.aih_global_binding._GlobalDataDescriptor.subscribe

- Kind: method
- Signature: (cls, bindingID, subscriber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.aih_global_binding._GlobalDataDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bindingID", 
      "subscriber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/aih_global_binding.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.aih_global_binding._GlobalDataDescriptor.unsubscribe

- Kind: method
- Signature: (cls, bindingID, subscriber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.aih_global_binding._GlobalDataDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bindingID", 
      "subscriber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/aih_global_binding.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.aih_global_binding._Observable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_isChanged", 
    "change", 
    "clear", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.aih_global_binding._Observable._isChanged

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.aih_global_binding._Observable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/aih_global_binding.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.aih_global_binding._Observable.change

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.aih_global_binding._Observable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/aih_global_binding.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.aih_global_binding._Observable.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.aih_global_binding._Observable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/aih_global_binding.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.aih_global_binding._Observable.subscribe

- Kind: method
- Signature: (self, subscriber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.aih_global_binding._Observable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscriber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/aih_global_binding.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.aih_global_binding._Observable.unsubscribe

- Kind: method
- Signature: (self, subscriber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.aih_global_binding._Observable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscriber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/aih_global_binding.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.aih_global_binding._ObservableVector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_isChanged"
  ], 
  "bases": [
    "AvatarInputHandler.aih_global_binding._Observable"
  ]
}

### AvatarInputHandler.aih_global_binding._ObservableVector2._isChanged

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.aih_global_binding._ObservableVector2", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/aih_global_binding.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.aih_global_binding._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### AvatarInputHandler.aih_global_binding.bindRO

- Kind: function
- Signature: (bindingID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bindingID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/aih_global_binding.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.aih_global_binding.bindRW

- Kind: function
- Signature: (bindingID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bindingID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/aih_global_binding.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.aih_global_binding.clear

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/aih_global_binding.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.aih_global_binding.subscribe

- Kind: function
- Signature: (bindingID, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bindingID", 
      "observer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/aih_global_binding.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.aih_global_binding.unsubscribe

- Kind: function
- Signature: (bindingID, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bindingID", 
      "observer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/aih_global_binding.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.aih_global_binding.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarInputHandler.aih_global_binding.BINDING_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.aih_global_binding.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.aih_global_binding.GUN_MARKER_FLAG — INHERITS → __builtin__.int (Runtime class __bases__)
- AvatarInputHandler.aih_global_binding.STRATEGIC_CAMERA — INHERITS → __builtin__.int (Runtime class __bases__)
- AvatarInputHandler.aih_global_binding.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- AvatarInputHandler.aih_global_binding._GlobalDataDescriptor — DECLARES_METHOD → AvatarInputHandler.aih_global_binding._GlobalDataDescriptor.clear (Runtime class dictionary)
- AvatarInputHandler.aih_global_binding._GlobalDataDescriptor — DECLARES_METHOD → AvatarInputHandler.aih_global_binding._GlobalDataDescriptor.subscribe (Runtime class dictionary)
- AvatarInputHandler.aih_global_binding._GlobalDataDescriptor — DECLARES_METHOD → AvatarInputHandler.aih_global_binding._GlobalDataDescriptor.unsubscribe (Runtime class dictionary)
- AvatarInputHandler.aih_global_binding._GlobalDataDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.aih_global_binding._ObservableVector2 — DECLARES_METHOD → AvatarInputHandler.aih_global_binding._ObservableVector2._isChanged (Runtime class dictionary)
- AvatarInputHandler.aih_global_binding._ObservableVector2 — INHERITS → AvatarInputHandler.aih_global_binding._Observable (Runtime class __bases__)
- AvatarInputHandler.aih_global_binding._Observable — DECLARES_METHOD → AvatarInputHandler.aih_global_binding._Observable._isChanged (Runtime class dictionary)
- AvatarInputHandler.aih_global_binding._Observable — DECLARES_METHOD → AvatarInputHandler.aih_global_binding._Observable.change (Runtime class dictionary)
- AvatarInputHandler.aih_global_binding._Observable — DECLARES_METHOD → AvatarInputHandler.aih_global_binding._Observable.clear (Runtime class dictionary)
- AvatarInputHandler.aih_global_binding._Observable — DECLARES_METHOD → AvatarInputHandler.aih_global_binding._Observable.subscribe (Runtime class dictionary)
- AvatarInputHandler.aih_global_binding._Observable — DECLARES_METHOD → AvatarInputHandler.aih_global_binding._Observable.unsubscribe (Runtime class dictionary)
- AvatarInputHandler.aih_global_binding._Observable — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.aih_global_binding — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.aih_global_binding — EXPOSES_RUNTIME_INSTANCE → aih_constants.GunMarkerState (Instance found in module global namespace)
- AvatarInputHandler.aih_global_binding — IMPORTS → Math (Runtime module namespace reference)
- AvatarInputHandler.aih_global_binding — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:51Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 21 relationships.
