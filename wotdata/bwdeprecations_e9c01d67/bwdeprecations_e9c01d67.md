# bwdeprecations runtime API

- Module: bwdeprecations
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:05Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### bwdeprecations

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "module", 
      "newname", 
      "oldname"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/bwdeprecations.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### bwdeprecations.deprecatedAlias

- Kind: function
- Signature: (method, oldname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "method", 
      "oldname"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/bwdeprecations.py", 
    "first_line": 17, 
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

- bwdeprecations — IMPORTS → BigWorld (Runtime module namespace reference)
- bwdeprecations — IMPORTS → functools (Runtime module namespace reference)
- bwdeprecations — IMPORTS → warnings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:05Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
