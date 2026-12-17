# AreaTrigger runtime API

- Module: AreaTrigger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:21Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### AreaTrigger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AreaTrigger", 
    "BigWorld", 
    "TriggersManager", 
    "absolute_import"
  ]
}

### AreaTrigger.AreaTrigger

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

### AreaTrigger.AreaTrigger.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaTrigger.AreaTrigger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaTrigger.py", 
    "first_line": 26, 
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

- AreaTrigger.AreaTrigger — DECLARES_METHOD → AreaTrigger.AreaTrigger.destroy (Runtime class dictionary)
- AreaTrigger.AreaTrigger — INHERITS → BigWorld.UserDataObject (Runtime class __bases__)
- AreaTrigger — IMPORTS → BigWorld (Runtime module namespace reference)
- AreaTrigger — IMPORTS → TriggersManager (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:21Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 4 relationships.
