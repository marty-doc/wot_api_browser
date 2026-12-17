# dict2model.utils runtime API

- Module: dict2model.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:05Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### dict2model.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "HOUR", 
    "SoftException", 
    "UTC", 
    "ZERO", 
    "_ISO8601_RE", 
    "_mergeDicts", 
    "absolute_import", 
    "baseStringTypes", 
    "binaryType", 
    "binary_type", 
    "castToNumber", 
    "copy", 
    "datetime", 
    "fromIso", 
    "functools", 
    "isoFormat", 
    "mergeDicts", 
    "re", 
    "string_types", 
    "typing", 
    "utc"
  ]
}

### dict2model.utils.SoftException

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

### dict2model.utils.UTC

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_dst", 
    "_tzname", 
    "_utcoffset", 
    "dst", 
    "fromutc", 
    "localize", 
    "normalize", 
    "tzname", 
    "utcoffset", 
    "zone"
  ], 
  "bases": [
    "datetime.tzinfo"
  ]
}

### dict2model.utils.UTC.dst

- Kind: method
- Signature: (self, dt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.utils.UTC", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dt"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/utils.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.utils.UTC.fromutc

- Kind: method
- Signature: (self, dt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.utils.UTC", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dt"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/utils.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.utils.UTC.localize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.utils.UTC", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dt", 
      "is_dst"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/utils.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.utils.UTC.normalize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.utils.UTC", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dt", 
      "is_dst"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/utils.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.utils.UTC.tzname

- Kind: method
- Signature: (self, dt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.utils.UTC", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dt"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/utils.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.utils.UTC.utcoffset

- Kind: method
- Signature: (self, dt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.utils.UTC", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dt"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/utils.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.utils._mergeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "destination", 
      "source", 
      "deep"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/dict2model/utils.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.utils.binaryType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

Attributes JSON:
{
  "attribute_count": 40, 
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

### dict2model.utils.binary_type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

Attributes JSON:
{
  "attribute_count": 40, 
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

### dict2model.utils.castToNumber

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "numType", 
      "value", 
      "exceptionClass"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/common/dict2model/utils.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.utils.fromIso

- Kind: function
- Signature: (dateString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dateString"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/utils.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.utils.isoFormat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "dt", 
      "localtime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/dict2model/utils.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.utils.mergeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "destination", 
      "first", 
      "second", 
      "deep"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/common/dict2model/utils.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.utils.utc

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "dict2model.utils.UTC"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- dict2model.utils.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- dict2model.utils.UTC — DECLARES_METHOD → dict2model.utils.UTC.dst (Runtime class dictionary)
- dict2model.utils.UTC — DECLARES_METHOD → dict2model.utils.UTC.fromutc (Runtime class dictionary)
- dict2model.utils.UTC — DECLARES_METHOD → dict2model.utils.UTC.localize (Runtime class dictionary)
- dict2model.utils.UTC — DECLARES_METHOD → dict2model.utils.UTC.normalize (Runtime class dictionary)
- dict2model.utils.UTC — DECLARES_METHOD → dict2model.utils.UTC.tzname (Runtime class dictionary)
- dict2model.utils.UTC — DECLARES_METHOD → dict2model.utils.UTC.utcoffset (Runtime class dictionary)
- dict2model.utils.UTC — INHERITS → datetime.tzinfo (Runtime class __bases__)
- dict2model.utils.binaryType — INHERITS → __builtin__.basestring (Runtime class __bases__)
- dict2model.utils.binary_type — INHERITS → __builtin__.basestring (Runtime class __bases__)
- dict2model.utils — EXPOSES_RUNTIME_INSTANCE → dict2model.utils.UTC (Instance found in module global namespace)
- dict2model.utils — IMPORTS → copy (Runtime module namespace reference)
- dict2model.utils — IMPORTS → datetime (Runtime module namespace reference)
- dict2model.utils — IMPORTS → functools (Runtime module namespace reference)
- dict2model.utils — IMPORTS → re (Runtime module namespace reference)
- dict2model.utils — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:05Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 16 relationships.
