# WeakMethod runtime API

- Module: WeakMethod
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:08Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### WeakMethod

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "WeakMethod", 
    "WeakMethodProxy", 
    "absolute_import", 
    "ref"
  ]
}

### WeakMethod.WeakMethod

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_alive", 
    "_func_ref", 
    "_meth_type"
  ], 
  "bases": [
    "__builtin__.weakref"
  ]
}

### WeakMethod.WeakMethodProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### WeakMethod.ref

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- WeakMethod.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- WeakMethod.WeakMethod — INHERITS → __builtin__.weakref (Runtime class __bases__)
- WeakMethod.ref — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:08Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
