# gui.wgnc.errors runtime API

- Module: gui.wgnc.errors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:09Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.wgnc.errors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ParseError", 
    "SoftException", 
    "ValidationError"
  ]
}

### gui.wgnc.errors.ParseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.wgnc.errors.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.wgnc.errors.ValidationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.wgnc.errors.ParseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.wgnc.errors.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.wgnc.errors.ValidationError — INHERITS → soft_exception.SoftException (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:09Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
