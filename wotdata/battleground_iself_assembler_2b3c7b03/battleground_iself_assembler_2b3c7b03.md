# battleground.iself_assembler runtime API

- Module: battleground.iself_assembler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:39Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### battleground.iself_assembler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "ISelfAssembler"
  ]
}

### battleground.iself_assembler.ISelfAssembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "assembleOnLoad"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.iself_assembler.ISelfAssembler.assembleOnLoad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.iself_assembler.ISelfAssembler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/battleground/iself_assembler.py", 
    "first_line": 2, 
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

- battleground.iself_assembler.ISelfAssembler — DECLARES_METHOD → battleground.iself_assembler.ISelfAssembler.assembleOnLoad (Runtime class dictionary)
- battleground.iself_assembler.ISelfAssembler — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:39Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
