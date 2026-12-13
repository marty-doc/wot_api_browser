# dis runtime API

- Module: dis
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:12Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### dis

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "EXTENDED_ARG", 
    "HAVE_ARGUMENT", 
    "_have_code", 
    "_test", 
    "cmp_op", 
    "dis", 
    "disassemble", 
    "disassemble_string", 
    "disco", 
    "distb", 
    "findlabels", 
    "findlinestarts", 
    "hascompare", 
    "hasconst", 
    "hasfree", 
    "hasjabs", 
    "hasjrel", 
    "haslocal", 
    "hasname", 
    "opmap", 
    "opname", 
    "sys", 
    "types"
  ]
}

### dis.EXTENDED_ARG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dis.HAVE_ARGUMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dis._test

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dis.dis

- Kind: function
- Signature: (x=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dis.disassemble

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dis.disassemble_string

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dis.disco

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dis.distb

- Kind: function
- Signature: (tb=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dis.findlabels

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dis.findlinestarts

- Kind: function
- Signature: (code)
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

- dis — IMPORTS → sys (Runtime module namespace reference)
- dis — IMPORTS → types (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:12Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 2 relationships.
