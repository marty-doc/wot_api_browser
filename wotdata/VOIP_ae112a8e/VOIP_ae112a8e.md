# VOIP runtime API

- Module: VOIP
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:17Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### VOIP

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BigWorld", 
    "VOIPCommon", 
    "VOIPFsm", 
    "VOIPHandler", 
    "VOIPManager", 
    "absolute_import", 
    "getVOIPManager", 
    "voip_constants"
  ]
}

### VOIP.getVOIPManager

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
    "filename": "scripts/client/VOIP/__init__.py", 
    "first_line": 9, 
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

- VOIP — IMPORTS → BigWorld (Runtime module namespace reference)
- VOIP — IMPORTS → VOIP.VOIPCommon (Runtime module namespace reference)
- VOIP — IMPORTS → VOIP.VOIPFsm (Runtime module namespace reference)
- VOIP — IMPORTS → VOIP.VOIPHandler (Runtime module namespace reference)
- VOIP — IMPORTS → VOIP.VOIPManager (Runtime module namespace reference)
- VOIP — IMPORTS → VOIP.voip_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:17Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 6 relationships.
