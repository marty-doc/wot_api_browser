# serialization.exceptions runtime API

- Module: serialization.exceptions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:12Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### serialization.exceptions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FoundItemException", 
    "SerializationException", 
    "SoftException", 
    "absolute_import"
  ]
}

### serialization.exceptions.FoundItemException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### serialization.exceptions.SerializationException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### serialization.exceptions.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- serialization.exceptions.FoundItemException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- serialization.exceptions.SerializationException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- serialization.exceptions.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:12Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
