# shared_utils.account_helpers.diff_utils runtime API

- Module: shared_utils.account_helpers.diff_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:16Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### shared_utils.account_helpers.diff_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_KEY_DELIMITER", 
    "absolute_import", 
    "basestring", 
    "synchronizeDicts"
  ]
}

### shared_utils.account_helpers.diff_utils._KEY_DELIMITER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### shared_utils.account_helpers.diff_utils.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.account_helpers.diff_utils.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "diff", 
      "cache", 
      "parentKey", 
      "changeList", 
      "defaultCacheType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client_common/shared_utils/account_helpers/diff_utils.py", 
    "first_line": 18, 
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

- shared_utils.account_helpers.diff_utils.basestring — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:16Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 1 relationships.
