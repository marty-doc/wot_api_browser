# soft_exception runtime API

- Module: soft_exception
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:41Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### soft_exception

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DisabledServiceSoftException", 
    "SoftException"
  ]
}

### soft_exception.DisabledServiceSoftException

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

### soft_exception.SoftException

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

- soft_exception.DisabledServiceSoftException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- soft_exception.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:41Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
