# future.types.newstr runtime API

- Module: future.types.newstr
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:38Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### future.types.newstr

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseNewStr", 
    "Iterable", 
    "Number", 
    "PY3", 
    "isnewbytes", 
    "issubset", 
    "istext", 
    "newobject", 
    "newstr", 
    "no", 
    "with_metaclass"
  ]
}

### future.types.newstr.BaseNewStr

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

### future.types.newstr.Iterable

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

### future.types.newstr.Number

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

### future.types.newstr.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.types.newstr.isnewbytes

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
    "first_line": 583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newstr.issubset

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

### future.types.newstr.istext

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

### future.types.newstr.newobject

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

### future.types.newstr.newobject.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newobject", 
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

### future.types.newstr.newstr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "format_map", 
    "index", 
    "isidentifier", 
    "isprintable", 
    "join", 
    "maketrans", 
    "no_convert_msg", 
    "partition", 
    "replace", 
    "rfind", 
    "rpartition", 
    "rsplit", 
    "split", 
    "splitlines", 
    "startswith", 
    "translate", 
    "unorderable_err"
  ], 
  "bases": [
    "__builtin__.unicode"
  ]
}

### future.types.newstr.newstr.decode

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### future.types.newstr.newstr.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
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
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newstr.newstr.endswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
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

### future.types.newstr.newstr.find

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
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

### future.types.newstr.newstr.format_map

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newstr.newstr.index

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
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

### future.types.newstr.newstr.isidentifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newstr.newstr.isprintable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newstr.newstr.join

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newstr.newstr.maketrans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "y", 
      "z"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newstr.newstr.partition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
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

### future.types.newstr.newstr.replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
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

### future.types.newstr.newstr.rfind

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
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

### future.types.newstr.newstr.rpartition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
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

### future.types.newstr.newstr.rsplit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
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

### future.types.newstr.newstr.split

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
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

### future.types.newstr.newstr.splitlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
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
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newstr.newstr.startswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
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

### future.types.newstr.newstr.translate

- Kind: method
- Signature: (self, table)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "table"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.types.newstr.no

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

### future.types.newstr.with_metaclass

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

- future.types.newstr.BaseNewStr — INHERITS → __builtin__.type (Runtime class __bases__)
- future.types.newstr.Iterable — INHERITS → __builtin__.object (Runtime class __bases__)
- future.types.newstr.Number — INHERITS → __builtin__.object (Runtime class __bases__)
- future.types.newstr.newobject — DECLARES_METHOD → future.types.newstr.newobject.next (Runtime class dictionary)
- future.types.newstr.newobject — INHERITS → __builtin__.object (Runtime class __bases__)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.decode (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.encode (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.endswith (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.find (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.format_map (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.index (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.isidentifier (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.isprintable (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.join (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.maketrans (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.partition (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.replace (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.rfind (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.rpartition (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.rsplit (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.split (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.splitlines (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.startswith (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.translate (Runtime class dictionary)
- future.types.newstr.newstr — INHERITS → __builtin__.unicode (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:38Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 25 relationships.
