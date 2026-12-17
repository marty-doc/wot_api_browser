# GeneralSpaceData runtime API

- Module: GeneralSpaceData
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:45Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### GeneralSpaceData

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BigWorld", 
    "GeneralSpaceData", 
    "absolute_import"
  ]
}

### GeneralSpaceData.GeneralSpaceData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "set_environment", 
    "set_replicableHash"
  ], 
  "bases": [
    "BigWorld.Space"
  ]
}

### GeneralSpaceData.GeneralSpaceData.set_environment

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GeneralSpaceData.GeneralSpaceData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/GeneralSpaceData.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GeneralSpaceData.GeneralSpaceData.set_replicableHash

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GeneralSpaceData.GeneralSpaceData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/GeneralSpaceData.py", 
    "first_line": 15, 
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

- GeneralSpaceData.GeneralSpaceData — DECLARES_METHOD → GeneralSpaceData.GeneralSpaceData.set_environment (Runtime class dictionary)
- GeneralSpaceData.GeneralSpaceData — DECLARES_METHOD → GeneralSpaceData.GeneralSpaceData.set_replicableHash (Runtime class dictionary)
- GeneralSpaceData.GeneralSpaceData — INHERITS → BigWorld.Space (Runtime class __bases__)
- GeneralSpaceData — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:45Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 4 relationships.
