# future.types.newbytes runtime API

- Module: future.types.newbytes
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:37Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### future.types.newbytes

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseNewBytes", 
    "Integral", 
    "Iterable", 
    "PY2", 
    "PY3", 
    "_builtin_bytes", 
    "_newchr", 
    "copy", 
    "isbytes", 
    "issubset", 
    "istext", 
    "newbytes", 
    "newobject", 
    "no", 
    "string", 
    "with_metaclass"
  ]
}

### future.types.newbytes.BaseNewBytes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

### future.types.newbytes.Integral

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "denominator", 
    "numerator"
  ], 
  "bases": [
    "numbers.Rational"
  ]
}

### future.types.newbytes.Integral.denominator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.types.newbytes.Integral"
}

### future.types.newbytes.Integral.numerator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.types.newbytes.Integral"
}

### future.types.newbytes.Iterable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.types.newbytes.PY2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.types.newbytes.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.types.newbytes._builtin_bytes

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

### future.types.newbytes._newchr

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newbytes.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newbytes.isbytes

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newbytes.issubset

- Kind: function
- Signature: (list1, list2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "list1", 
      "list2"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newbytes.istext

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newbytes.newbytes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "fromhex", 
    "index", 
    "join", 
    "lower", 
    "maketrans", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "unorderable_err", 
    "upper"
  ], 
  "bases": [
    "__builtin__.str"
  ]
}

### future.types.newbytes.newbytes.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "encoding", 
      "errors"
    ], 
    "code_flags": 67, 
    "defaults": [
      "utf-8", 
      "strict"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newbytes.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newbytes.newbytes.encode

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newbytes.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### future.types.newbytes.newbytes.endswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.types.newbytes.newbytes.find

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.types.newbytes.newbytes.fromhex

- Kind: method
- Signature: (cls, string)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "string"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newbytes.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newbytes.newbytes.index

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.types.newbytes.newbytes.join

- Kind: method
- Signature: (self, iterable_of_bytes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterable_of_bytes"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newbytes.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newbytes.newbytes.lower

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newbytes.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newbytes.newbytes.maketrans

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.types.newbytes.newbytes.partition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.types.newbytes.newbytes.replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.types.newbytes.newbytes.rfind

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.types.newbytes.newbytes.rindex

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.types.newbytes.newbytes.rpartition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.types.newbytes.newbytes.rsplit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.types.newbytes.newbytes.rstrip

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.types.newbytes.newbytes.split

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.types.newbytes.newbytes.splitlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keepends"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newbytes.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newbytes.newbytes.startswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.types.newbytes.newbytes.strip

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.types.newbytes.newbytes.upper

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newbytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.types.newbytes.newobject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.types.newbytes.newobject.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes.newobject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newobject.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newbytes.no

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "mytype", 
      "argnums"
    ], 
    "code_flags": 90179, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newbytes.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "meta"
    ], 
    "code_flags": 7, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- future.types.newbytes.BaseNewBytes — INHERITS → __builtin__.type (Runtime class __bases__)
- future.types.newbytes.Integral — DECLARES_PROPERTY → future.types.newbytes.Integral.denominator (Runtime property descriptor)
- future.types.newbytes.Integral — DECLARES_PROPERTY → future.types.newbytes.Integral.numerator (Runtime property descriptor)
- future.types.newbytes.Integral — INHERITS → numbers.Rational (Runtime class __bases__)
- future.types.newbytes.Iterable — INHERITS → __builtin__.object (Runtime class __bases__)
- future.types.newbytes._builtin_bytes — INHERITS → __builtin__.basestring (Runtime class __bases__)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.decode (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.encode (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.endswith (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.find (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.fromhex (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.index (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.join (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.lower (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.maketrans (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.partition (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.replace (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.rfind (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.rindex (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.rpartition (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.rsplit (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.rstrip (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.split (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.splitlines (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.startswith (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.strip (Runtime class dictionary)
- future.types.newbytes.newbytes — DECLARES_METHOD → future.types.newbytes.newbytes.upper (Runtime class dictionary)
- future.types.newbytes.newbytes — INHERITS → __builtin__.str (Runtime class __bases__)
- future.types.newbytes.newobject — DECLARES_METHOD → future.types.newbytes.newobject.next (Runtime class dictionary)
- future.types.newbytes.newobject — INHERITS → __builtin__.object (Runtime class __bases__)
- future.types.newbytes — IMPORTS → copy (Runtime module namespace reference)
- future.types.newbytes — IMPORTS → string (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:37Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 32 relationships.
