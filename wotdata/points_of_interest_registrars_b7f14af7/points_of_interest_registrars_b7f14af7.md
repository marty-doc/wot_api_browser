# points_of_interest.registrars runtime API

- Module: points_of_interest.registrars
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:24Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### points_of_interest.registrars

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CGF", 
    "PoiSoundSystem", 
    "PoiStateCreateSystem", 
    "PoiStateUpdateSystem", 
    "PoiViewStateSystem", 
    "PointsOfInterestModule", 
    "_UPDATE_PERIOD", 
    "absolute_import", 
    "registerModule"
  ]
}

### points_of_interest.registrars.PoiSoundSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "Reactions", 
    "StateActivated", 
    "StateDeactivated", 
    "StateIterate", 
    "TransformAccess", 
    "_PoiSoundSystem__POI_AVAILABLE", 
    "_PoiSoundSystem__POI_CAPTURED_BY_ALLY", 
    "_PoiSoundSystem__POI_CAPTURED_BY_ENEMY", 
    "_PoiSoundSystem__POI_NOT_AVAILABLE", 
    "_PoiSoundSystem__POI_START_CAPTURE_BY_ENEMY", 
    "_PoiSoundSystem__POI_STOP_CAPTURE_BY_ENEMY", 
    "_PoiSoundSystem__get3d", 
    "_PoiSoundSystem__getSoundObjName", 
    "_PoiSoundSystem__isAllyCapture", 
    "_PoiSoundSystem__play2d", 
    "_PoiSoundSystem__play3D", 
    "_PoiSoundSystem__stop3D", 
    "_PoiSoundSystem__update", 
    "commonUpdate", 
    "onMappingUnloaded", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__get3d

- Kind: method
- Signature: (self, soundName, soundObjName, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "soundName", 
      "soundObjName", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__getSoundObjName

- Kind: method
- Signature: (self, soundName, poiID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "soundName", 
      "poiID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__isAllyCapture

- Kind: method
- Signature: (invader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "invader"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__play2d

- Kind: method
- Signature: (soundName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "soundName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__play3D

- Kind: method
- Signature: (self, soundName, poiID, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "soundName", 
      "poiID", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__stop3D

- Kind: method
- Signature: (self, soundObjName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundObjName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__update

- Kind: method
- Signature: (self, poiState, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "poiState", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.registrars.PoiSoundSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.registrars.PoiSoundSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.registrars.PoiSoundSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.registrars.PoiStateCreateSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ListenersIterate", 
    "Reactions", 
    "StateActivated", 
    "StateDeactivated", 
    "StateIterate", 
    "VehicleStateActivated", 
    "VehicleStateDeactivated", 
    "VehicleStateIterate", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### points_of_interest.registrars.PoiStateCreateSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.registrars.PoiStateCreateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.registrars.PoiStateUpdateSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ListenersIterate", 
    "Reactions", 
    "StateAccess", 
    "StateIterate", 
    "getStateAccess", 
    "getStates", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### points_of_interest.registrars.PoiStateUpdateSystem.getStateAccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.registrars.PoiStateUpdateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.registrars.PoiStateUpdateSystem.getStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.registrars.PoiStateUpdateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.registrars.PoiStateUpdateSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.registrars.PoiStateUpdateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.registrars.PoiViewStateSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BlockerVehicleStatesAccess", 
    "BlockerVehicleStatesActivated", 
    "BlockerVehicleStatesDeactivated", 
    "BlockerVehicleStatesIterate", 
    "PointStateAccess", 
    "PointStateActivated", 
    "PointStateDeactivated", 
    "PointStateIterate", 
    "Reactions", 
    "_PoiViewStateSystem__pointViewStateUpdate", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### points_of_interest.registrars.PoiViewStateSystem._PoiViewStateSystem__pointViewStateUpdate

- Kind: method
- Signature: (self, pointState, captureBlockerStateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.registrars.PoiViewStateSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pointState", 
      "captureBlockerStateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.registrars.PoiViewStateSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.registrars.PoiViewStateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.registrars.PoiViewStateSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.registrars.PoiViewStateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.registrars.PointsOfInterestModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "components", 
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### points_of_interest.registrars._UPDATE_PERIOD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### points_of_interest.registrars.registerModule

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 144, 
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

- points_of_interest.registrars.PoiSoundSystem — DECLARES_METHOD → points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__get3d (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem — DECLARES_METHOD → points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__getSoundObjName (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem — DECLARES_METHOD → points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__isAllyCapture (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem — DECLARES_METHOD → points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__play2d (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem — DECLARES_METHOD → points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__play3D (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem — DECLARES_METHOD → points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__stop3D (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem — DECLARES_METHOD → points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__update (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem — DECLARES_METHOD → points_of_interest.registrars.PoiSoundSystem.commonUpdate (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem — DECLARES_METHOD → points_of_interest.registrars.PoiSoundSystem.onMappingUnloaded (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem — DECLARES_METHOD → points_of_interest.registrars.PoiSoundSystem.periodUpdate (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem — INHERITS → CGF.System (Runtime class __bases__)
- points_of_interest.registrars.PoiStateCreateSystem — DECLARES_METHOD → points_of_interest.registrars.PoiStateCreateSystem.update (Runtime class dictionary)
- points_of_interest.registrars.PoiStateCreateSystem — INHERITS → CGF.System (Runtime class __bases__)
- points_of_interest.registrars.PoiStateUpdateSystem — DECLARES_METHOD → points_of_interest.registrars.PoiStateUpdateSystem.getStateAccess (Runtime class dictionary)
- points_of_interest.registrars.PoiStateUpdateSystem — DECLARES_METHOD → points_of_interest.registrars.PoiStateUpdateSystem.getStates (Runtime class dictionary)
- points_of_interest.registrars.PoiStateUpdateSystem — DECLARES_METHOD → points_of_interest.registrars.PoiStateUpdateSystem.periodUpdate (Runtime class dictionary)
- points_of_interest.registrars.PoiStateUpdateSystem — INHERITS → CGF.System (Runtime class __bases__)
- points_of_interest.registrars.PoiViewStateSystem — DECLARES_METHOD → points_of_interest.registrars.PoiViewStateSystem._PoiViewStateSystem__pointViewStateUpdate (Runtime class dictionary)
- points_of_interest.registrars.PoiViewStateSystem — DECLARES_METHOD → points_of_interest.registrars.PoiViewStateSystem.commonUpdate (Runtime class dictionary)
- points_of_interest.registrars.PoiViewStateSystem — DECLARES_METHOD → points_of_interest.registrars.PoiViewStateSystem.periodUpdate (Runtime class dictionary)
- points_of_interest.registrars.PoiViewStateSystem — INHERITS → CGF.System (Runtime class __bases__)
- points_of_interest.registrars.PointsOfInterestModule — INHERITS → __builtin__.object (Runtime class __bases__)
- points_of_interest.registrars — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:24Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 23 relationships.
