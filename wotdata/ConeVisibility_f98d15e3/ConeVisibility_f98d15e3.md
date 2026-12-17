# ConeVisibility runtime API

- Module: ConeVisibility
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:41Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### ConeVisibility

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BigWorld", 
    "ConeVisibility", 
    "absolute_import"
  ]
}

### ConeVisibility.ConeVisibility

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

### ConeVisibility.ConeVisibility.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConeVisibility.ConeVisibility", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/ConeVisibility.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### ConeVisibility.ConeVisibility.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ConeVisibility.ConeVisibility", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/ConeVisibility.py", 
    "first_line": 11, 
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

- ConeVisibility.ConeVisibility — DECLARES_METHOD → ConeVisibility.ConeVisibility.onEnterWorld (Runtime class dictionary)
- ConeVisibility.ConeVisibility — DECLARES_METHOD → ConeVisibility.ConeVisibility.onLeaveWorld (Runtime class dictionary)
- ConeVisibility.ConeVisibility — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ConeVisibility — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:41Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 4 relationships.
