# points_of_interest.mixins runtime API

- Module: points_of_interest.mixins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:24Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### points_of_interest.mixins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CGF", 
    "PoiStateComponent", 
    "PoiStateCreateSystem", 
    "PoiStateUIListenerComponent", 
    "PointsOfInterestListener", 
    "absolute_import", 
    "avatar_getter", 
    "first", 
    "typing"
  ]
}

### points_of_interest.mixins.PoiStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_invader", 
    "_progress", 
    "_status", 
    "_updatedFields", 
    "id", 
    "invader", 
    "progress", 
    "resetUpdatedFields", 
    "status", 
    "type", 
    "updatedFields"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### points_of_interest.mixins.PoiStateComponent.invader

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "points_of_interest.mixins.PoiStateComponent"
}

### points_of_interest.mixins.PoiStateComponent.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "points_of_interest.mixins.PoiStateComponent"
}

### points_of_interest.mixins.PoiStateComponent.resetUpdatedFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.mixins.PoiStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/components.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.mixins.PoiStateComponent.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "points_of_interest.mixins.PoiStateComponent"
}

### points_of_interest.mixins.PoiStateComponent.updatedFields

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.mixins.PoiStateComponent"
}

### points_of_interest.mixins.PoiStateCreateSystem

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

### points_of_interest.mixins.PoiStateCreateSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.mixins.PoiStateCreateSystem", 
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

### points_of_interest.mixins.PoiStateUIListenerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "listener"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### points_of_interest.mixins.PointsOfInterestListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_poiStateQuery", 
    "_poiStateSystem", 
    "_poiVehicleState", 
    "_registerPoiListener", 
    "_unregisterPoiListener", 
    "onPoiAdded", 
    "onPoiEntered", 
    "onPoiLeft", 
    "onPoiRemoved", 
    "onProcessPoi"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### points_of_interest.mixins.PointsOfInterestListener._poiStateQuery

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

### points_of_interest.mixins.PointsOfInterestListener._poiStateSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

### points_of_interest.mixins.PointsOfInterestListener._poiVehicleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

### points_of_interest.mixins.PointsOfInterestListener._registerPoiListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/points_of_interest/mixins.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.mixins.PointsOfInterestListener._unregisterPoiListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/points_of_interest/mixins.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.mixins.PointsOfInterestListener.onPoiAdded

- Kind: method
- Signature: (self, poiState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/mixins.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.mixins.PointsOfInterestListener.onPoiEntered

- Kind: method
- Signature: (self, poiID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/mixins.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.mixins.PointsOfInterestListener.onPoiLeft

- Kind: method
- Signature: (self, poiID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/mixins.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.mixins.PointsOfInterestListener.onPoiRemoved

- Kind: method
- Signature: (self, poiState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/mixins.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.mixins.PointsOfInterestListener.onProcessPoi

- Kind: method
- Signature: (self, poiState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/mixins.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.mixins.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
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

- points_of_interest.mixins.PoiStateComponent — DECLARES_METHOD → points_of_interest.mixins.PoiStateComponent.resetUpdatedFields (Runtime class dictionary)
- points_of_interest.mixins.PoiStateComponent — DECLARES_PROPERTY → points_of_interest.mixins.PoiStateComponent.invader (Runtime property descriptor)
- points_of_interest.mixins.PoiStateComponent — DECLARES_PROPERTY → points_of_interest.mixins.PoiStateComponent.progress (Runtime property descriptor)
- points_of_interest.mixins.PoiStateComponent — DECLARES_PROPERTY → points_of_interest.mixins.PoiStateComponent.status (Runtime property descriptor)
- points_of_interest.mixins.PoiStateComponent — DECLARES_PROPERTY → points_of_interest.mixins.PoiStateComponent.updatedFields (Runtime property descriptor)
- points_of_interest.mixins.PoiStateComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- points_of_interest.mixins.PoiStateCreateSystem — DECLARES_METHOD → points_of_interest.mixins.PoiStateCreateSystem.update (Runtime class dictionary)
- points_of_interest.mixins.PoiStateCreateSystem — INHERITS → CGF.System (Runtime class __bases__)
- points_of_interest.mixins.PoiStateUIListenerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- points_of_interest.mixins.PointsOfInterestListener — DECLARES_METHOD → points_of_interest.mixins.PointsOfInterestListener._registerPoiListener (Runtime class dictionary)
- points_of_interest.mixins.PointsOfInterestListener — DECLARES_METHOD → points_of_interest.mixins.PointsOfInterestListener._unregisterPoiListener (Runtime class dictionary)
- points_of_interest.mixins.PointsOfInterestListener — DECLARES_METHOD → points_of_interest.mixins.PointsOfInterestListener.onPoiAdded (Runtime class dictionary)
- points_of_interest.mixins.PointsOfInterestListener — DECLARES_METHOD → points_of_interest.mixins.PointsOfInterestListener.onPoiEntered (Runtime class dictionary)
- points_of_interest.mixins.PointsOfInterestListener — DECLARES_METHOD → points_of_interest.mixins.PointsOfInterestListener.onPoiLeft (Runtime class dictionary)
- points_of_interest.mixins.PointsOfInterestListener — DECLARES_METHOD → points_of_interest.mixins.PointsOfInterestListener.onPoiRemoved (Runtime class dictionary)
- points_of_interest.mixins.PointsOfInterestListener — DECLARES_METHOD → points_of_interest.mixins.PointsOfInterestListener.onProcessPoi (Runtime class dictionary)
- points_of_interest.mixins.PointsOfInterestListener — DECLARES_PROPERTY → points_of_interest.mixins.PointsOfInterestListener._poiStateQuery (Runtime property descriptor)
- points_of_interest.mixins.PointsOfInterestListener — DECLARES_PROPERTY → points_of_interest.mixins.PointsOfInterestListener._poiStateSystem (Runtime property descriptor)
- points_of_interest.mixins.PointsOfInterestListener — DECLARES_PROPERTY → points_of_interest.mixins.PointsOfInterestListener._poiVehicleState (Runtime property descriptor)
- points_of_interest.mixins.PointsOfInterestListener — INHERITS → __builtin__.object (Runtime class __bases__)
- points_of_interest.mixins — IMPORTS → CGF (Runtime module namespace reference)
- points_of_interest.mixins — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- points_of_interest.mixins — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:24Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 23 relationships.
