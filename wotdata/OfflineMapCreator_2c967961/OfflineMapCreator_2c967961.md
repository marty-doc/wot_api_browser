# OfflineMapCreator runtime API

- Module: OfflineMapCreator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:55Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### OfflineMapCreator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "BigWorld", 
    "IMapActivities", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "Math", 
    "OfflineMapCreator", 
    "_CAM_DIST_CONSTR", 
    "_CAM_FLUENCY", 
    "_CAM_PITCH_CONSTR", 
    "_CAM_PIVOT_POS", 
    "_CAM_SENS", 
    "_CAM_START_ANGLES", 
    "_CAM_START_DIST", 
    "_CAM_START_TARGET_POS", 
    "_CAM_YAW_CONSTR", 
    "_CFG", 
    "_EMBLEMS_ALPHA_DAMAGED", 
    "_EMBLEMS_ALPHA_UNDAMAGED", 
    "_SHADOW_LIGHT_DIR", 
    "_SPACE_NAME", 
    "_V_START_ANGLES", 
    "_V_START_POS", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "g_cache", 
    "g_offlineMapCreator", 
    "math", 
    "viewitems", 
    "viewvalues"
  ]
}

### OfflineMapCreator.IMapActivities

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "generateOfflineActivities", 
    "setPauseVisuals", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### OfflineMapCreator.IMapActivities.generateOfflineActivities

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineMapCreator.IMapActivities", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "spacePath", 
      "usePossibility"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/map_activities.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineMapCreator.IMapActivities.setPauseVisuals

- Kind: method
- Signature: (self, isPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineMapCreator.IMapActivities", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPause"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/map_activities.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineMapCreator.IMapActivities.start

- Kind: method
- Signature: (self, name, targetTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineMapCreator.IMapActivities", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "targetTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/map_activities.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineMapCreator.IMapActivities.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineMapCreator.IMapActivities", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/map_activities.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineMapCreator.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineMapCreator.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OfflineMapCreator.OfflineMapCreator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Active", 
    "SetActive", 
    "_OfflineMapCreator__getArenaTypeId", 
    "_OfflineMapCreator__loadCfg", 
    "_OfflineMapCreator__setupCamera", 
    "_clamp", 
    "arenaId", 
    "cancel", 
    "create", 
    "destroy", 
    "mapActivities", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### OfflineMapCreator.OfflineMapCreator.Active

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineMapCreator.OfflineMapCreator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/OfflineMapCreator.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineMapCreator.OfflineMapCreator.SetActive

- Kind: method
- Signature: (self, _active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineMapCreator.OfflineMapCreator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_active"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/OfflineMapCreator.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineMapCreator.OfflineMapCreator._OfflineMapCreator__getArenaTypeId

- Kind: method
- Signature: (mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineMapCreator.OfflineMapCreator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mapName"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/OfflineMapCreator.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineMapCreator.OfflineMapCreator._OfflineMapCreator__loadCfg

- Kind: method
- Signature: (self, t, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineMapCreator.OfflineMapCreator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "t", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/OfflineMapCreator.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineMapCreator.OfflineMapCreator._OfflineMapCreator__setupCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineMapCreator.OfflineMapCreator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/OfflineMapCreator.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineMapCreator.OfflineMapCreator._clamp

- Kind: method
- Signature: (self, minVal, maxVal, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineMapCreator.OfflineMapCreator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "minVal", 
      "maxVal", 
      "val"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/OfflineMapCreator.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineMapCreator.OfflineMapCreator.arenaId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineMapCreator.OfflineMapCreator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/OfflineMapCreator.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineMapCreator.OfflineMapCreator.cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineMapCreator.OfflineMapCreator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/OfflineMapCreator.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineMapCreator.OfflineMapCreator.create

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineMapCreator.OfflineMapCreator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/OfflineMapCreator.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineMapCreator.OfflineMapCreator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineMapCreator.OfflineMapCreator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/OfflineMapCreator.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineMapCreator.OfflineMapCreator.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineMapCreator.OfflineMapCreator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/OfflineMapCreator.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineMapCreator._CAM_DIST_CONSTR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._CAM_FLUENCY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._CAM_PITCH_CONSTR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._CAM_PIVOT_POS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._CAM_SENS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._CAM_START_ANGLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._CAM_START_DIST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._CAM_START_TARGET_POS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._CAM_YAW_CONSTR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._EMBLEMS_ALPHA_DAMAGED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._EMBLEMS_ALPHA_UNDAMAGED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._SHADOW_LIGHT_DIR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._SPACE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._V_START_ANGLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator._V_START_POS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### OfflineMapCreator.g_offlineMapCreator

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "_OfflineMapCreator__isActive", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_OfflineMapCreator__destroyFunc", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__arenaTypeID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_OfflineMapCreator__space", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__vEntityId", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__cam", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__loadingStatus", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_OfflineMapCreator__spaceMappingId", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__waitCallback", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "OfflineMapCreator.OfflineMapCreator"
}

### OfflineMapCreator.viewitems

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

### OfflineMapCreator.viewvalues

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
    "first_line": 296, 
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

- OfflineMapCreator.IMapActivities — DECLARES_METHOD → OfflineMapCreator.IMapActivities.generateOfflineActivities (Runtime class dictionary)
- OfflineMapCreator.IMapActivities — DECLARES_METHOD → OfflineMapCreator.IMapActivities.setPauseVisuals (Runtime class dictionary)
- OfflineMapCreator.IMapActivities — DECLARES_METHOD → OfflineMapCreator.IMapActivities.start (Runtime class dictionary)
- OfflineMapCreator.IMapActivities — DECLARES_METHOD → OfflineMapCreator.IMapActivities.stop (Runtime class dictionary)
- OfflineMapCreator.IMapActivities — INHERITS → __builtin__.object (Runtime class __bases__)
- OfflineMapCreator.OfflineMapCreator — DECLARES_METHOD → OfflineMapCreator.OfflineMapCreator.Active (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator — DECLARES_METHOD → OfflineMapCreator.OfflineMapCreator.SetActive (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator — DECLARES_METHOD → OfflineMapCreator.OfflineMapCreator._OfflineMapCreator__getArenaTypeId (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator — DECLARES_METHOD → OfflineMapCreator.OfflineMapCreator._OfflineMapCreator__loadCfg (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator — DECLARES_METHOD → OfflineMapCreator.OfflineMapCreator._OfflineMapCreator__setupCamera (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator — DECLARES_METHOD → OfflineMapCreator.OfflineMapCreator._clamp (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator — DECLARES_METHOD → OfflineMapCreator.OfflineMapCreator.arenaId (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator — DECLARES_METHOD → OfflineMapCreator.OfflineMapCreator.cancel (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator — DECLARES_METHOD → OfflineMapCreator.OfflineMapCreator.create (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator — DECLARES_METHOD → OfflineMapCreator.OfflineMapCreator.destroy (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator — DECLARES_METHOD → OfflineMapCreator.OfflineMapCreator.reset (Runtime class dictionary)
- OfflineMapCreator.OfflineMapCreator — INHERITS → __builtin__.object (Runtime class __bases__)
- OfflineMapCreator — EXPOSES_RUNTIME_INSTANCE → OfflineMapCreator.OfflineMapCreator (Instance found in module global namespace)
- OfflineMapCreator — IMPORTS → BigWorld (Runtime module namespace reference)
- OfflineMapCreator — IMPORTS → Math (Runtime module namespace reference)
- OfflineMapCreator — IMPORTS → constants (Runtime module namespace reference)
- OfflineMapCreator — IMPORTS → helpers.dependency (Runtime module namespace reference)
- OfflineMapCreator — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:55Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 23 relationships.
