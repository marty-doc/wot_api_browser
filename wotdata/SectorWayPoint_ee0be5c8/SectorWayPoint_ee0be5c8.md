# SectorWayPoint runtime API

- Module: SectorWayPoint
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:07Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### SectorWayPoint

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BigWorld", 
    "SectorWayPoint", 
    "absolute_import"
  ]
}

### SectorWayPoint.SectorWayPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "destroy"
  ], 
  "bases": [
    "BigWorld.UserDataObject"
  ]
}

### SectorWayPoint.SectorWayPoint.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorWayPoint.SectorWayPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SectorWayPoint.py", 
    "first_line": 14, 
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

- SectorWayPoint.SectorWayPoint — DECLARES_METHOD → SectorWayPoint.SectorWayPoint.destroy (Runtime class dictionary)
- SectorWayPoint.SectorWayPoint — INHERITS → BigWorld.UserDataObject (Runtime class __bases__)
- SectorWayPoint — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:07Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
