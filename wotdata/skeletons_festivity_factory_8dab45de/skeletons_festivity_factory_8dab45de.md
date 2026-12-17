# skeletons.festivity_factory runtime API

- Module: skeletons.festivity_factory
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:21Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### skeletons.festivity_factory

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "IFestivityFactory"
  ]
}

### skeletons.festivity_factory.IFestivityFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getController", 
    "getProcessor", 
    "getRequester"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.festivity_factory.IFestivityFactory.getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.festivity_factory.IFestivityFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/festivity_factory.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.festivity_factory.IFestivityFactory.getProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.festivity_factory.IFestivityFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/festivity_factory.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.festivity_factory.IFestivityFactory.getRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.festivity_factory.IFestivityFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/festivity_factory.py", 
    "first_line": 2, 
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

- skeletons.festivity_factory.IFestivityFactory — DECLARES_METHOD → skeletons.festivity_factory.IFestivityFactory.getController (Runtime class dictionary)
- skeletons.festivity_factory.IFestivityFactory — DECLARES_METHOD → skeletons.festivity_factory.IFestivityFactory.getProcessor (Runtime class dictionary)
- skeletons.festivity_factory.IFestivityFactory — DECLARES_METHOD → skeletons.festivity_factory.IFestivityFactory.getRequester (Runtime class dictionary)
- skeletons.festivity_factory.IFestivityFactory — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:21Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
