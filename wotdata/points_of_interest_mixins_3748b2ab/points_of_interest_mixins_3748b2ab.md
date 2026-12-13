# points_of_interest.mixins runtime API

- Module: points_of_interest.mixins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:21Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### points_of_interest.mixins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "attribute_count": 15, 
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
  "owner_class": "points_of_interest.mixins.PoiStateComponent"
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
  "attribute_count": 12, 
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
  "owner_class": "points_of_interest.mixins.PoiStateCreateSystem"
}

### points_of_interest.mixins.PoiStateUIListenerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "attribute_count": 15, 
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
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

### points_of_interest.mixins.PointsOfInterestListener._unregisterPoiListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

### points_of_interest.mixins.PointsOfInterestListener.onPoiAdded

- Kind: method
- Signature: (self, poiState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

### points_of_interest.mixins.PointsOfInterestListener.onPoiEntered

- Kind: method
- Signature: (self, poiID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

### points_of_interest.mixins.PointsOfInterestListener.onPoiLeft

- Kind: method
- Signature: (self, poiID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

### points_of_interest.mixins.PointsOfInterestListener.onPoiRemoved

- Kind: method
- Signature: (self, poiState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

### points_of_interest.mixins.PointsOfInterestListener.onProcessPoi

- Kind: method
- Signature: (self, poiState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

### points_of_interest.mixins.first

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

- 2026-12-13T12:35:21Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 23 relationships.
