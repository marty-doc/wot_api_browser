# uuid_utils runtime API

- Module: uuid_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:18Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### uuid_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_getNode", 
    "_node", 
    "absolute_import", 
    "genUUID", 
    "os", 
    "random", 
    "uuid1"
  ]
}

### uuid_utils._getNode

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### uuid_utils._node

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### uuid_utils.genUUID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### uuid_utils.uuid1

- Kind: function
- Signature: (node=, clock_seq=)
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

- uuid_utils — IMPORTS → os (Runtime module namespace reference)
- uuid_utils — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:18Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 2 relationships.
