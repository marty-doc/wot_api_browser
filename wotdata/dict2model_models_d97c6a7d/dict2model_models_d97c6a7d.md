# dict2model.models runtime API

- Module: dict2model.models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:11Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### dict2model.models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Model", 
    "absolute_import", 
    "chain", 
    "typing"
  ]
}

### dict2model.models.Model

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_reprArgs", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dict2model.models.Model._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.models.Model"
}

### dict2model.models.Model.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.models.Model"
}

### dict2model.models.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- dict2model.models.Model — DECLARES_METHOD → dict2model.models.Model._reprArgs (Runtime class dictionary)
- dict2model.models.Model — DECLARES_METHOD → dict2model.models.Model.toDict (Runtime class dictionary)
- dict2model.models.Model — INHERITS → __builtin__.object (Runtime class __bases__)
- dict2model.models.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- dict2model.models — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:11Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 5 relationships.
