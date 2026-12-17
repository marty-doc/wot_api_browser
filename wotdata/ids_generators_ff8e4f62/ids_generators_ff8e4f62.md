# ids_generators runtime API

- Module: ids_generators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:26Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### ids_generators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Int32IDGenerator", 
    "SequenceIDGenerator", 
    "absolute_import", 
    "time"
  ]
}

### ids_generators.Int32IDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "currSequenceID", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ids_generators.Int32IDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ids_generators.Int32IDGenerator"
}

### ids_generators.Int32IDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ids_generators.Int32IDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ids_generators.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ids_generators.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ids_generators.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ids_generators.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ids_generators.SequenceIDGenerator"
}

### ids_generators.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ids_generators.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ids_generators.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ids_generators.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ids_generators.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ids_generators.SequenceIDGenerator"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ids_generators.Int32IDGenerator — DECLARES_METHOD → ids_generators.Int32IDGenerator.next (Runtime class dictionary)
- ids_generators.Int32IDGenerator — DECLARES_PROPERTY → ids_generators.Int32IDGenerator.currSequenceID (Runtime property descriptor)
- ids_generators.Int32IDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- ids_generators.SequenceIDGenerator — DECLARES_METHOD → ids_generators.SequenceIDGenerator.clear (Runtime class dictionary)
- ids_generators.SequenceIDGenerator — DECLARES_METHOD → ids_generators.SequenceIDGenerator.max (Runtime class dictionary)
- ids_generators.SequenceIDGenerator — DECLARES_METHOD → ids_generators.SequenceIDGenerator.next (Runtime class dictionary)
- ids_generators.SequenceIDGenerator — DECLARES_PROPERTY → ids_generators.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- ids_generators.SequenceIDGenerator — DECLARES_PROPERTY → ids_generators.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- ids_generators.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- ids_generators — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:26Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 10 relationships.
