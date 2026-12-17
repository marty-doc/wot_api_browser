# VehiclePrestigePoint runtime API

- Module: VehiclePrestigePoint
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:32Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### VehiclePrestigePoint

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BigWorld", 
    "VehiclePrestigePoint", 
    "absolute_import"
  ]
}

### VehiclePrestigePoint.VehiclePrestigePoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### VehiclePrestigePoint.VehiclePrestigePoint.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehiclePrestigePoint.VehiclePrestigePoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/VehiclePrestigePoint.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### VehiclePrestigePoint.VehiclePrestigePoint.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehiclePrestigePoint.VehiclePrestigePoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/VehiclePrestigePoint.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VehiclePrestigePoint.VehiclePrestigePoint — DECLARES_METHOD → VehiclePrestigePoint.VehiclePrestigePoint.onEnterWorld (Runtime class dictionary)
- VehiclePrestigePoint.VehiclePrestigePoint — DECLARES_METHOD → VehiclePrestigePoint.VehiclePrestigePoint.onLeaveWorld (Runtime class dictionary)
- VehiclePrestigePoint.VehiclePrestigePoint — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehiclePrestigePoint — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:32Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 4 relationships.
