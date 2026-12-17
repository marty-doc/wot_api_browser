# points_of_interest.components runtime API

- Module: points_of_interest.components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:23Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### points_of_interest.components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "PoiCaptureBlockerStateComponent", 
    "PoiStateComponent", 
    "PoiStateUIListenerComponent", 
    "PoiStateUpdateMask", 
    "PoiVehicleStateComponent", 
    "absolute_import", 
    "enum", 
    "typing"
  ]
}

### points_of_interest.components.PoiCaptureBlockerStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "blockReasons", 
    "id", 
    "poiState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### points_of_interest.components.PoiStateComponent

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

### points_of_interest.components.PoiStateComponent.invader

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "points_of_interest.components.PoiStateComponent"
}

### points_of_interest.components.PoiStateComponent.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "points_of_interest.components.PoiStateComponent"
}

### points_of_interest.components.PoiStateComponent.resetUpdatedFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.components.PoiStateComponent", 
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

### points_of_interest.components.PoiStateComponent.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "points_of_interest.components.PoiStateComponent"
}

### points_of_interest.components.PoiStateComponent.updatedFields

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.components.PoiStateComponent"
}

### points_of_interest.components.PoiStateUIListenerComponent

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

### points_of_interest.components.PoiStateUpdateMask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "INVADER", 
    "NONE", 
    "PROGRESS", 
    "STATUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### points_of_interest.components.PoiVehicleStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "id"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- points_of_interest.components.PoiCaptureBlockerStateComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- points_of_interest.components.PoiStateComponent — DECLARES_METHOD → points_of_interest.components.PoiStateComponent.resetUpdatedFields (Runtime class dictionary)
- points_of_interest.components.PoiStateComponent — DECLARES_PROPERTY → points_of_interest.components.PoiStateComponent.invader (Runtime property descriptor)
- points_of_interest.components.PoiStateComponent — DECLARES_PROPERTY → points_of_interest.components.PoiStateComponent.progress (Runtime property descriptor)
- points_of_interest.components.PoiStateComponent — DECLARES_PROPERTY → points_of_interest.components.PoiStateComponent.status (Runtime property descriptor)
- points_of_interest.components.PoiStateComponent — DECLARES_PROPERTY → points_of_interest.components.PoiStateComponent.updatedFields (Runtime property descriptor)
- points_of_interest.components.PoiStateComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- points_of_interest.components.PoiStateUIListenerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- points_of_interest.components.PoiStateUpdateMask — INHERITS → enum.IntEnum (Runtime class __bases__)
- points_of_interest.components.PoiVehicleStateComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- points_of_interest.components — IMPORTS → enum (Runtime module namespace reference)
- points_of_interest.components — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:23Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 12 relationships.
