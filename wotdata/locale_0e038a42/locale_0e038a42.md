# locale runtime API

- Module: locale
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:48Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### locale

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "CHAR_MAX", 
    "Error", 
    "LC_ALL", 
    "LC_COLLATE", 
    "LC_CTYPE", 
    "LC_MONETARY", 
    "LC_NUMERIC", 
    "LC_TIME", 
    "_ascii_lower_map", 
    "_build_localename", 
    "_format", 
    "_group", 
    "_grouping_intervals", 
    "_localeconv", 
    "_override_localeconv", 
    "_parse_localename", 
    "_percent_re", 
    "_print_locale", 
    "_replace_encoding", 
    "_setlocale", 
    "_str", 
    "_strip_padding", 
    "_test", 
    "_unicode", 
    "atof", 
    "atoi", 
    "currency", 
    "encodings", 
    "format", 
    "format_string", 
    "functools", 
    "getdefaultlocale", 
    "getlocale", 
    "getpreferredencoding", 
    "locale_alias", 
    "locale_encoding_alias", 
    "localeconv", 
    "normalize", 
    "operator", 
    "re", 
    "resetlocale", 
    "setlocale", 
    "str", 
    "strcoll", 
    "strxfrm", 
    "sys", 
    "windows_locale"
  ]
}

### locale.CHAR_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### locale.Error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### locale.LC_ALL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### locale.LC_COLLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### locale.LC_CTYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### locale.LC_MONETARY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### locale.LC_NUMERIC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### locale.LC_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### locale._ascii_lower_map

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### locale._build_localename

- Kind: function
- Signature: (localetuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale._format

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale._group

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale._grouping_intervals

- Kind: function
- Signature: (grouping)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale._localeconv

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

() -> dict. Returns numeric and monetary locale-specific parameters.

Attributes JSON:
{
  "callable": true
}

### locale._parse_localename

- Kind: function
- Signature: (localename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale._print_locale

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale._replace_encoding

- Kind: function
- Signature: (code, encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale._setlocale

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

(integer,string=None) -> string. Activates/queries locale processing.

Attributes JSON:
{
  "callable": true
}

### locale._str

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdigit", 
    "islower", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

### locale._strip_padding

- Kind: function
- Signature: (s, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale._test

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale._unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

### locale.atof

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale.atoi

- Kind: function
- Signature: (str)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale.currency

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale.format

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale.format_string

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale.getdefaultlocale

- Kind: function
- Signature: (envvars=('LC_ALL', 'LC_CTYPE', 'LANG', 'LANGUAGE'))
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale.getlocale

- Kind: function
- Signature: (category=2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale.getpreferredencoding

- Kind: function
- Signature: (do_setlocale=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale.localeconv

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

() -> dict. Returns numeric and monetary locale-specific parameters.

Attributes JSON:
{
  "callable": true
}

### locale.normalize

- Kind: function
- Signature: (localename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale.resetlocale

- Kind: function
- Signature: (category=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale.setlocale

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale.str

- Kind: function
- Signature: (val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### locale.strcoll

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

string,string -> int. Compares two strings according to the locale.

Attributes JSON:
{
  "callable": true
}

### locale.strxfrm

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

string -> string. Returns a string that behaves for cmp locale-aware.

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- locale.Error — INHERITS → exceptions.Exception (Runtime class __bases__)
- locale._str — INHERITS → __builtin__.basestring (Runtime class __bases__)
- locale._unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- locale — IMPORTS → encodings (Runtime module namespace reference)
- locale — IMPORTS → functools (Runtime module namespace reference)
- locale — IMPORTS → operator (Runtime module namespace reference)
- locale — IMPORTS → re (Runtime module namespace reference)
- locale — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:48Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 8 relationships.
