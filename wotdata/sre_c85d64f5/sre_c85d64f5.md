# _sre runtime API

- Module: _sre
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:33Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### _sre

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CODESIZE", 
    "MAGIC", 
    "MAXREPEAT", 
    "compile", 
    "copyright", 
    "getcodesize", 
    "getlower"
  ]
}

### _sre.CODESIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _sre.MAGIC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _sre.compile

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _sre.copyright

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### _sre.getcodesize

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _sre.getlower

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

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:59Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 0 relationships.
