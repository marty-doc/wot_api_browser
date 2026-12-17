# GunMarkerComponent runtime API

- Module: GunMarkerComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:58Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### GunMarkerComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BigWorld", 
    "GunMarkerComponent", 
    "absolute_import"
  ]
}

### GunMarkerComponent.GunMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "set_gunMarker"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### GunMarkerComponent.GunMarkerComponent.set_gunMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunMarkerComponent.GunMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/GunMarkerComponent.py", 
    "first_line": 9, 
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

- GunMarkerComponent.GunMarkerComponent — DECLARES_METHOD → GunMarkerComponent.GunMarkerComponent.set_gunMarker (Runtime class dictionary)
- GunMarkerComponent.GunMarkerComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GunMarkerComponent — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:58Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
