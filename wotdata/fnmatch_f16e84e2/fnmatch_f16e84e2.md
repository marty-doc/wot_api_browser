# fnmatch runtime API

- Module: fnmatch
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:17Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### fnmatch

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_MAXCACHE", 
    "_cache", 
    "_purge", 
    "filter", 
    "fnmatch", 
    "fnmatchcase", 
    "re", 
    "translate"
  ]
}

### fnmatch._MAXCACHE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### fnmatch._purge

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fnmatch.filter

- Kind: function
- Signature: (names, pat)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fnmatch.fnmatch

- Kind: function
- Signature: (name, pat)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fnmatch.fnmatchcase

- Kind: function
- Signature: (name, pat)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fnmatch.translate

- Kind: function
- Signature: (pat)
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

- fnmatch — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:30Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 1 relationships.
