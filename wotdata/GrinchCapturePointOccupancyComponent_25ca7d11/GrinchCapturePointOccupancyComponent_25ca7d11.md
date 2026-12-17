# GrinchCapturePointOccupancyComponent runtime API

- Module: GrinchCapturePointOccupancyComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:27Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### GrinchCapturePointOccupancyComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "GRINCH_CAPTURABLE_POINT_COMPONENT", 
    "GrinchCapturePointOccupancyComponent", 
    "ReplicableDynamicScriptComponent", 
    "absolute_import", 
    "makeCallbackWeak", 
    "nextTick"
  ]
}

### GrinchCapturePointOccupancyComponent.GRINCH_CAPTURABLE_POINT_COMPONENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### GrinchCapturePointOccupancyComponent.GrinchCapturePointOccupancyComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "set_occupancyState"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### GrinchCapturePointOccupancyComponent.GrinchCapturePointOccupancyComponent.set_occupancyState

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturePointOccupancyComponent.GrinchCapturePointOccupancyComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturePointOccupancyComponent.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GrinchCapturePointOccupancyComponent.ReplicableDynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "cell", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.PyDynamicComponent"
  ]
}

### GrinchCapturePointOccupancyComponent.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/stricted_loading.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### GrinchCapturePointOccupancyComponent.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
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

- GrinchCapturePointOccupancyComponent.GrinchCapturePointOccupancyComponent — DECLARES_METHOD → GrinchCapturePointOccupancyComponent.GrinchCapturePointOccupancyComponent.set_occupancyState (Runtime class dictionary)
- GrinchCapturePointOccupancyComponent.GrinchCapturePointOccupancyComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchCapturePointOccupancyComponent.ReplicableDynamicScriptComponent — INHERITS → __builtin__.PyDynamicComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:27Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 3 relationships.
