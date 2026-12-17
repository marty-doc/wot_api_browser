# dossiers2.custom.records runtime API

- Module: dossiers2.custom.records
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:20Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### dossiers2.custom.records

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_HERO_MEDAL_SET", 
    "BIT_STORAGES", 
    "DB_ID_TO_RECORD", 
    "EPIC_MEDAL_SET", 
    "PLATFORM_ACHIEVEMENTS", 
    "RECORDS", 
    "RECORD_DB_IDS", 
    "RECORD_INDICES", 
    "RECORD_MAX_VALUES", 
    "absolute_import", 
    "lmap", 
    "viewitems"
  ]
}

### dossiers2.custom.records.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

### dossiers2.custom.records.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:20Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 0 relationships.
