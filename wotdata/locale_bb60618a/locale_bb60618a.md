# _locale runtime API

- Module: _locale
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:49Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### _locale

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Support for POSIX locales.

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CHAR_MAX", 
    "Error", 
    "LC_ALL", 
    "LC_COLLATE", 
    "LC_CTYPE", 
    "LC_MONETARY", 
    "LC_NUMERIC", 
    "LC_TIME", 
    "_getdefaultlocale", 
    "localeconv", 
    "setlocale", 
    "strcoll", 
    "strxfrm"
  ]
}

### _locale.CHAR_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _locale.Error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### _locale.LC_ALL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _locale.LC_COLLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _locale.LC_CTYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _locale.LC_MONETARY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _locale.LC_NUMERIC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _locale.LC_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _locale._getdefaultlocale

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "", 
    "kind": "native_callable"
  }
}

### _locale.localeconv

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

() -> dict. Returns numeric and monetary locale-specific parameters.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "() -> dict. Returns numeric and monetary locale-specific parameters.", 
    "kind": "native_callable"
  }
}

### _locale.setlocale

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

(integer,string=None) -> string. Activates/queries locale processing.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "(integer,string=None) -> string. Activates/queries locale processing.", 
    "kind": "native_callable"
  }
}

### _locale.strcoll

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

string,string -> int. Compares two strings according to the locale.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "string,string -> int. Compares two strings according to the locale.", 
    "kind": "native_callable"
  }
}

### _locale.strxfrm

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

string -> string. Returns a string that behaves for cmp locale-aware.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "string -> string. Returns a string that behaves for cmp locale-aware.", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- _locale.Error — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:49Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 1 relationships.
