# Singleton runtime API

- Module: Singleton
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:57Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### Singleton

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Singleton", 
    "absolute_import", 
    "print_function"
  ]
}

### Singleton.Singleton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_singleton_init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Singleton.Singleton._singleton_init

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Singleton.Singleton"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Singleton.Singleton — DECLARES_METHOD → Singleton.Singleton._singleton_init (Runtime class dictionary)
- Singleton.Singleton — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:57Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
