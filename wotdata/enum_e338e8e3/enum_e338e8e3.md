# enum runtime API

- Module: enum
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:31Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### enum

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "Enum", 
    "EnumMeta", 
    "IntEnum", 
    "OrderedDict", 
    "_EnumDict", 
    "_RouteClassAttributeToGetattr", 
    "_is_descriptor", 
    "_is_dunder", 
    "_is_sunder", 
    "_make_class_unpicklable", 
    "_reduce_ex_by_name", 
    "_sys", 
    "pyver", 
    "unique", 
    "version"
  ]
}

### enum.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### enum.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enum.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum.EnumMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_create_", 
    "_find_new_", 
    "_get_mixins_"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

### enum.EnumMeta._create_

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enum.EnumMeta", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "class_name", 
      "names", 
      "module", 
      "type", 
      "start"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "", 
      "1"
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum.EnumMeta._find_new_

- Kind: method
- Signature: (classdict, member_type, first_enum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enum.EnumMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "classdict", 
      "member_type", 
      "first_enum"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum.EnumMeta._get_mixins_

- Kind: method
- Signature: (bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enum.EnumMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bases"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### enum.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### enum.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enum.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enum.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enum.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enum.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enum.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enum.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enum.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enum.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enum.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enum.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enum.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enum.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enum.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### enum.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enum.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum._EnumDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### enum._RouteClassAttributeToGetattr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### enum._is_descriptor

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
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum._is_dunder

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum._is_sunder

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum._make_class_unpicklable

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum._reduce_ex_by_name

- Kind: function
- Signature: (self, proto)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proto"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enum.pyver

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### enum.unique

- Kind: function
- Signature: (enumeration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enumeration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 825, 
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

- enum.EnumMeta — DECLARES_METHOD → enum.EnumMeta._create_ (Runtime class dictionary)
- enum.EnumMeta — DECLARES_METHOD → enum.EnumMeta._find_new_ (Runtime class dictionary)
- enum.EnumMeta — DECLARES_METHOD → enum.EnumMeta._get_mixins_ (Runtime class dictionary)
- enum.EnumMeta — INHERITS → __builtin__.type (Runtime class __bases__)
- enum.Enum — DECLARES_METHOD → enum.Enum._convert (Runtime class dictionary)
- enum.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- enum.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- enum.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- enum.OrderedDict — DECLARES_METHOD → enum.OrderedDict.clear (Runtime class dictionary)
- enum.OrderedDict — DECLARES_METHOD → enum.OrderedDict.copy (Runtime class dictionary)
- enum.OrderedDict — DECLARES_METHOD → enum.OrderedDict.fromkeys (Runtime class dictionary)
- enum.OrderedDict — DECLARES_METHOD → enum.OrderedDict.items (Runtime class dictionary)
- enum.OrderedDict — DECLARES_METHOD → enum.OrderedDict.iteritems (Runtime class dictionary)
- enum.OrderedDict — DECLARES_METHOD → enum.OrderedDict.iterkeys (Runtime class dictionary)
- enum.OrderedDict — DECLARES_METHOD → enum.OrderedDict.itervalues (Runtime class dictionary)
- enum.OrderedDict — DECLARES_METHOD → enum.OrderedDict.keys (Runtime class dictionary)
- enum.OrderedDict — DECLARES_METHOD → enum.OrderedDict.move_to_end (Runtime class dictionary)
- enum.OrderedDict — DECLARES_METHOD → enum.OrderedDict.pop (Runtime class dictionary)
- enum.OrderedDict — DECLARES_METHOD → enum.OrderedDict.popitem (Runtime class dictionary)
- enum.OrderedDict — DECLARES_METHOD → enum.OrderedDict.setdefault (Runtime class dictionary)
- enum.OrderedDict — DECLARES_METHOD → enum.OrderedDict.update (Runtime class dictionary)
- enum.OrderedDict — DECLARES_METHOD → enum.OrderedDict.values (Runtime class dictionary)
- enum.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- enum.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- enum._EnumDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- enum._RouteClassAttributeToGetattr — INHERITS → __builtin__.object (Runtime class __bases__)
- enum — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:31Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 27 relationships.
