# uuid_utils runtime API

- Module: uuid_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:10Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### uuid_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/uuid_utils.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/uuid_utils.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uuid_utils.uuid1

- Kind: function
- Signature: (node=, clock_seq=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "node", 
      "clock_seq"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/uuid.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T13:14:10Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 2 relationships.
