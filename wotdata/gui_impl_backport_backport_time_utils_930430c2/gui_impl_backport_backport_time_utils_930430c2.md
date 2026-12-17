# gui.impl.backport.backport_time_utils runtime API

- Module: gui.impl.backport.backport_time_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:58Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.impl.backport.backport_time_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "absolute_import", 
    "getTillTimeStringByRClass", 
    "text", 
    "time", 
    "time_utils"
  ]
}

### gui.impl.backport.backport_time_utils.getTillTimeStringByRClass

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "timeValue", 
      "stringRClass", 
      "isRoundUp", 
      "removeLeadingZeros"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_time_utils.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.backport.backport_time_utils.text

- Kind: function
- Signature: (resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_r.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.backport.backport_time_utils — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.impl.backport.backport_time_utils — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:58Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
