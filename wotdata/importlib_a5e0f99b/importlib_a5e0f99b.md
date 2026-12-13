# importlib runtime API

- Module: importlib
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:36Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### importlib

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_resolve_name", 
    "import_module", 
    "sys"
  ]
}

### importlib._resolve_name

- Kind: function
- Signature: (name, package, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### importlib.import_module

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- importlib — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:36Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
