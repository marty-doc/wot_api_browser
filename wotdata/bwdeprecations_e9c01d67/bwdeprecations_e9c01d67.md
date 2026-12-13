# bwdeprecations runtime API

- Module: bwdeprecations
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:08Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### bwdeprecations

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "absolute_import", 
    "addDeprecatedAliasOf", 
    "deprecatedAlias", 
    "functools", 
    "warnings"
  ]
}

### bwdeprecations.addDeprecatedAliasOf

- Kind: function
- Signature: (module, newname, oldname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bwdeprecations.deprecatedAlias

- Kind: function
- Signature: (method, oldname)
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

- bwdeprecations — IMPORTS → BigWorld (Runtime module namespace reference)
- bwdeprecations — IMPORTS → functools (Runtime module namespace reference)
- bwdeprecations — IMPORTS → warnings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:20Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
