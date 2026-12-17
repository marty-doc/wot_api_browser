# pprint runtime API

- Module: pprint
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:27Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### pprint

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "PrettyPrinter", 
    "_StringIO", 
    "_commajoin", 
    "_id", 
    "_len", 
    "_perfcheck", 
    "_recursion", 
    "_safe_repr", 
    "_sorted", 
    "_sys", 
    "_type", 
    "isreadable", 
    "isrecursive", 
    "pformat", 
    "pprint", 
    "saferepr", 
    "warnings"
  ]
}

### pprint.PrettyPrinter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_format", 
    "_repr", 
    "format", 
    "isreadable", 
    "isrecursive", 
    "pformat", 
    "pprint"
  ], 
  "bases": []
}

### pprint.PrettyPrinter._format

- Kind: method
- Signature: (self, object, stream, indent, allowance, context, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pprint.PrettyPrinter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "object", 
      "stream", 
      "indent", 
      "allowance", 
      "context", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pprint.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pprint.PrettyPrinter._repr

- Kind: method
- Signature: (self, object, context, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pprint.PrettyPrinter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "object", 
      "context", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pprint.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pprint.PrettyPrinter.format

- Kind: method
- Signature: (self, object, context, maxlevels, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pprint.PrettyPrinter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "object", 
      "context", 
      "maxlevels", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pprint.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pprint.PrettyPrinter.isreadable

- Kind: method
- Signature: (self, object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pprint.PrettyPrinter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pprint.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pprint.PrettyPrinter.isrecursive

- Kind: method
- Signature: (self, object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pprint.PrettyPrinter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pprint.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pprint.PrettyPrinter.pformat

- Kind: method
- Signature: (self, object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pprint.PrettyPrinter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pprint.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pprint.PrettyPrinter.pprint

- Kind: method
- Signature: (self, object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pprint.PrettyPrinter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pprint.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pprint._StringIO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

StringIO([s]) -- Return a StringIO-like stream for reading or writing

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "StringIO([s]) -- Return a StringIO-like stream for reading or writing", 
    "kind": "native_callable"
  }
}

### pprint._commajoin

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

S.join(iterable) -> string

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "S.join(iterable) -> string\n\nReturn a string which is the concatenation of the strings in the\niterable.  The separator between elements is S.", 
    "kind": "native_callable"
  }
}

### pprint._id

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

id(object) -> integer

Return the identity of an object.  This is guaranteed to be unique among
simultaneously existing objects.  (Hint: it's the object's memory address.)

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "id(object) -> integer\n\nReturn the identity of an object.  This is guaranteed to be unique among\nsimultaneously existing objects.  (Hint: it's the object's memory address.)", 
    "kind": "native_callable"
  }
}

### pprint._len

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

len(object) -> integer

Return the number of items of a sequence or collection.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "len(object) -> integer\n\nReturn the number of items of a sequence or collection.", 
    "kind": "native_callable"
  }
}

### pprint._perfcheck

- Kind: function
- Signature: (object=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/pprint.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pprint._recursion

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pprint.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pprint._safe_repr

- Kind: function
- Signature: (object, context, maxlevels, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "object", 
      "context", 
      "maxlevels", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pprint.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pprint._sorted

- Kind: function
- Signature: (iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "iterable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pprint.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pprint._type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

type(object) -> the object's type
type(name, bases, dict) -> a new type

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pprint.isreadable

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pprint.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pprint.isrecursive

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pprint.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pprint.pformat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "object", 
      "indent", 
      "width", 
      "depth"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1", 
      "80", 
      ""
    ], 
    "filename": "scripts/common/Lib/pprint.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pprint.pprint

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "object", 
      "stream", 
      "indent", 
      "width", 
      "depth"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "1", 
      "80", 
      ""
    ], 
    "filename": "scripts/common/Lib/pprint.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pprint.saferepr

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pprint.py", 
    "first_line": 65, 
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

- pprint.PrettyPrinter — DECLARES_METHOD → pprint.PrettyPrinter._format (Runtime class dictionary)
- pprint.PrettyPrinter — DECLARES_METHOD → pprint.PrettyPrinter._repr (Runtime class dictionary)
- pprint.PrettyPrinter — DECLARES_METHOD → pprint.PrettyPrinter.format (Runtime class dictionary)
- pprint.PrettyPrinter — DECLARES_METHOD → pprint.PrettyPrinter.isreadable (Runtime class dictionary)
- pprint.PrettyPrinter — DECLARES_METHOD → pprint.PrettyPrinter.isrecursive (Runtime class dictionary)
- pprint.PrettyPrinter — DECLARES_METHOD → pprint.PrettyPrinter.pformat (Runtime class dictionary)
- pprint.PrettyPrinter — DECLARES_METHOD → pprint.PrettyPrinter.pprint (Runtime class dictionary)
- pprint._type — INHERITS → __builtin__.object (Runtime class __bases__)
- pprint — IMPORTS → sys (Runtime module namespace reference)
- pprint — IMPORTS → warnings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:27Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 10 relationships.
