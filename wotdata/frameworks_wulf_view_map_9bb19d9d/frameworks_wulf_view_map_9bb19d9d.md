# frameworks.wulf.view.map runtime API

- Module: frameworks.wulf.view.map
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:53Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### frameworks.wulf.view.map

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "KT", 
    "Map", 
    "Mapping", 
    "PyObjectMap", 
    "VT", 
    "ValueType", 
    "absolute_import", 
    "basestring", 
    "t", 
    "toValueType"
  ]
}

### frameworks.wulf.view.map.Map

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "clear", 
    "get", 
    "items", 
    "keyType", 
    "keys", 
    "remove", 
    "set", 
    "slots", 
    "update", 
    "valueType", 
    "values"
  ], 
  "bases": [
    "typing.MutableMapping"
  ]
}

### frameworks.wulf.view.map.Map.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.Map", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/map.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.map.Map.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.Map", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/map.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.map.Map.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.Map", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/map.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.map.Map.keyType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.map.Map"
}

### frameworks.wulf.view.map.Map.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.Map", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/map.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.map.Map.remove

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.Map", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/map.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.map.Map.set

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.Map", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/map.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.map.Map.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.Map", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/map.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frameworks.wulf.view.map.Map.valueType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.map.Map"
}

### frameworks.wulf.view.map.Map.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.Map", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/map.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.map.Mapping

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "values"
  ], 
  "bases": [
    "_abcoll.Sized", 
    "_abcoll.Iterable", 
    "_abcoll.Container"
  ]
}

### frameworks.wulf.view.map.Mapping.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.Mapping", 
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
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.map.Mapping.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.Mapping", 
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

### frameworks.wulf.view.map.Mapping.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.Mapping", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.map.Mapping.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.Mapping", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.map.Mapping.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.Mapping", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.map.Mapping.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.Mapping", 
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

### frameworks.wulf.view.map.Mapping.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.Mapping", 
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

### frameworks.wulf.view.map.PyObjectMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "commit", 
    "create", 
    "getSize", 
    "hold", 
    "rollback", 
    "toString"
  ], 
  "bases": [
    "_wulf.PyObjectPresentation"
  ]
}

### frameworks.wulf.view.map.PyObjectMap.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: _wulf.PyObjectMap) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.PyObjectMap", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: _wulf.PyObjectMap) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.map.PyObjectMap.commit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

commit(self: _wulf.PyObjectMap) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.PyObjectMap", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "commit(self: _wulf.PyObjectMap) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.map.PyObjectMap.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

create(arg0: BW::WULF::ValueType, arg1: BW::WULF::ValueType, arg2: BW::ScriptObject) -> _wulf.PyObjectMap


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.PyObjectMap", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "create(arg0: BW::WULF::ValueType, arg1: BW::WULF::ValueType, arg2: BW::ScriptObject) -> _wulf.PyObjectMap\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.map.PyObjectMap.getSize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getSize(self: _wulf.PyObjectMap) -> int


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.PyObjectMap", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getSize(self: _wulf.PyObjectMap) -> int\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.map.PyObjectMap.hold

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hold(self: _wulf.PyObjectMap) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.PyObjectMap", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "hold(self: _wulf.PyObjectMap) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.map.PyObjectMap.rollback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rollback(self: _wulf.PyObjectMap) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.PyObjectMap", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "rollback(self: _wulf.PyObjectMap) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.map.PyObjectMap.toString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

toString(self: _wulf.PyObjectMap) -> unicode


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.map.PyObjectMap", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "toString(self: _wulf.PyObjectMap) -> unicode\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.map.ValueType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  REAL

  MAP

  NONE

  RESOURCE

  STRING

  VIEW_MODEL

  BOOL

  ARRAY

  NUMBER

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ARRAY", 
    "BOOL", 
    "MAP", 
    "NONE", 
    "NUMBER", 
    "REAL", 
    "RESOURCE", 
    "STRING", 
    "VIEW_MODEL", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### frameworks.wulf.view.map.ValueType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.map.ValueType"
}

### frameworks.wulf.view.map.basestring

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

### frameworks.wulf.view.map.toValueType

- Kind: function
- Signature: (pyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pyType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/map.py", 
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

- frameworks.wulf.view.map.Mapping — DECLARES_METHOD → frameworks.wulf.view.map.Mapping.get (Runtime class dictionary)
- frameworks.wulf.view.map.Mapping — DECLARES_METHOD → frameworks.wulf.view.map.Mapping.items (Runtime class dictionary)
- frameworks.wulf.view.map.Mapping — DECLARES_METHOD → frameworks.wulf.view.map.Mapping.iteritems (Runtime class dictionary)
- frameworks.wulf.view.map.Mapping — DECLARES_METHOD → frameworks.wulf.view.map.Mapping.iterkeys (Runtime class dictionary)
- frameworks.wulf.view.map.Mapping — DECLARES_METHOD → frameworks.wulf.view.map.Mapping.itervalues (Runtime class dictionary)
- frameworks.wulf.view.map.Mapping — DECLARES_METHOD → frameworks.wulf.view.map.Mapping.keys (Runtime class dictionary)
- frameworks.wulf.view.map.Mapping — DECLARES_METHOD → frameworks.wulf.view.map.Mapping.values (Runtime class dictionary)
- frameworks.wulf.view.map.Mapping — INHERITS → _abcoll.Container (Runtime class __bases__)
- frameworks.wulf.view.map.Mapping — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- frameworks.wulf.view.map.Mapping — INHERITS → _abcoll.Sized (Runtime class __bases__)
- frameworks.wulf.view.map.Map — DECLARES_METHOD → frameworks.wulf.view.map.Map.clear (Runtime class dictionary)
- frameworks.wulf.view.map.Map — DECLARES_METHOD → frameworks.wulf.view.map.Map.get (Runtime class dictionary)
- frameworks.wulf.view.map.Map — DECLARES_METHOD → frameworks.wulf.view.map.Map.items (Runtime class dictionary)
- frameworks.wulf.view.map.Map — DECLARES_METHOD → frameworks.wulf.view.map.Map.keys (Runtime class dictionary)
- frameworks.wulf.view.map.Map — DECLARES_METHOD → frameworks.wulf.view.map.Map.remove (Runtime class dictionary)
- frameworks.wulf.view.map.Map — DECLARES_METHOD → frameworks.wulf.view.map.Map.set (Runtime class dictionary)
- frameworks.wulf.view.map.Map — DECLARES_METHOD → frameworks.wulf.view.map.Map.update (Runtime class dictionary)
- frameworks.wulf.view.map.Map — DECLARES_METHOD → frameworks.wulf.view.map.Map.values (Runtime class dictionary)
- frameworks.wulf.view.map.Map — DECLARES_PROPERTY → frameworks.wulf.view.map.Map.keyType (Runtime property descriptor)
- frameworks.wulf.view.map.Map — DECLARES_PROPERTY → frameworks.wulf.view.map.Map.valueType (Runtime property descriptor)
- frameworks.wulf.view.map.Map — INHERITS → typing.MutableMapping (Runtime class __bases__)
- frameworks.wulf.view.map.PyObjectMap — DECLARES_METHOD → frameworks.wulf.view.map.PyObjectMap.clear (Runtime class dictionary)
- frameworks.wulf.view.map.PyObjectMap — DECLARES_METHOD → frameworks.wulf.view.map.PyObjectMap.commit (Runtime class dictionary)
- frameworks.wulf.view.map.PyObjectMap — DECLARES_METHOD → frameworks.wulf.view.map.PyObjectMap.create (Runtime class dictionary)
- frameworks.wulf.view.map.PyObjectMap — DECLARES_METHOD → frameworks.wulf.view.map.PyObjectMap.getSize (Runtime class dictionary)
- frameworks.wulf.view.map.PyObjectMap — DECLARES_METHOD → frameworks.wulf.view.map.PyObjectMap.hold (Runtime class dictionary)
- frameworks.wulf.view.map.PyObjectMap — DECLARES_METHOD → frameworks.wulf.view.map.PyObjectMap.rollback (Runtime class dictionary)
- frameworks.wulf.view.map.PyObjectMap — DECLARES_METHOD → frameworks.wulf.view.map.PyObjectMap.toString (Runtime class dictionary)
- frameworks.wulf.view.map.PyObjectMap — INHERITS → _wulf.PyObjectPresentation (Runtime class __bases__)
- frameworks.wulf.view.map.ValueType — DECLARES_PROPERTY → frameworks.wulf.view.map.ValueType.name (Runtime property descriptor)
- frameworks.wulf.view.map.ValueType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.view.map.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.view.map — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:53Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 33 relationships.
