# GrinchCapturePointOccupancyComponent runtime API

- Module: GrinchCapturePointOccupancyComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:59Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### GrinchCapturePointOccupancyComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 5, 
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
  "owner_class": "GrinchCapturePointOccupancyComponent.GrinchCapturePointOccupancyComponent"
}

### GrinchCapturePointOccupancyComponent.ReplicableDynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "callable": true
}

### GrinchCapturePointOccupancyComponent.nextTick

- Kind: function
- Signature: (func)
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

- GrinchCapturePointOccupancyComponent.GrinchCapturePointOccupancyComponent — DECLARES_METHOD → GrinchCapturePointOccupancyComponent.GrinchCapturePointOccupancyComponent.set_occupancyState (Runtime class dictionary)
- GrinchCapturePointOccupancyComponent.GrinchCapturePointOccupancyComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchCapturePointOccupancyComponent.ReplicableDynamicScriptComponent — INHERITS → __builtin__.PyDynamicComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:29Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 3 relationships.
