# py2to3.compat.ioCompat runtime API

- Module: py2to3.compat.ioCompat
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:32Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### py2to3.compat.ioCompat

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "UnicodeFileAdapter", 
    "_toUnicode", 
    "absolute_import", 
    "typing", 
    "unicode"
  ]
}

### py2to3.compat.ioCompat.UnicodeFileAdapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "write", 
    "writelines"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### py2to3.compat.ioCompat.UnicodeFileAdapter.write

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.compat.ioCompat.UnicodeFileAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/compat/ioCompat.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### py2to3.compat.ioCompat.UnicodeFileAdapter.writelines

- Kind: method
- Signature: (self, lines)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.compat.ioCompat.UnicodeFileAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lines"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/compat/ioCompat.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### py2to3.compat.ioCompat._toUnicode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "value", 
      "errors"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "replace"
    ], 
    "filename": "scripts/common/py2to3/compat/ioCompat.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### py2to3.compat.ioCompat.unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 42, 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- py2to3.compat.ioCompat.UnicodeFileAdapter — DECLARES_METHOD → py2to3.compat.ioCompat.UnicodeFileAdapter.write (Runtime class dictionary)
- py2to3.compat.ioCompat.UnicodeFileAdapter — DECLARES_METHOD → py2to3.compat.ioCompat.UnicodeFileAdapter.writelines (Runtime class dictionary)
- py2to3.compat.ioCompat.UnicodeFileAdapter — INHERITS → __builtin__.object (Runtime class __bases__)
- py2to3.compat.ioCompat.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- py2to3.compat.ioCompat — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:32Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
