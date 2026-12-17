# persistent_data_cache_common.cached_data runtime API

- Module: persistent_data_cache_common.cached_data
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:13Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### persistent_data_cache_common.cached_data

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CreatedData", 
    "LoadedData", 
    "MeasureExecutionTime", 
    "OrderedDict", 
    "absolute_import", 
    "dumps", 
    "getLogger", 
    "iteritems", 
    "listitems", 
    "loads", 
    "typing", 
    "wg_pickle"
  ]
}

### persistent_data_cache_common.cached_data.CreatedData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_data", 
    "_logger", 
    "_version", 
    "add", 
    "isEmpty", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.cached_data.CreatedData.add

- Kind: method
- Signature: (self, provider, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.CreatedData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "provider", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/cached_data.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.cached_data.CreatedData.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.CreatedData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/cached_data.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.cached_data.CreatedData.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.CreatedData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/cached_data.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.cached_data.LoadedData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_data", 
    "_logger", 
    "_version", 
    "deserialize", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.cached_data.LoadedData.deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.LoadedData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onDataDeserialized"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/persistent_data_cache_common/cached_data.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.cached_data.LoadedData.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "persistent_data_cache_common.cached_data.LoadedData"
}

### persistent_data_cache_common.cached_data.MeasureExecutionTime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_createMetricName", 
    "_logger", 
    "_metricName", 
    "_totalTime", 
    "printTotalTime", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.cached_data.MeasureExecutionTime._createMetricName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.MeasureExecutionTime", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/persistent_data_cache_common/common.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.cached_data.MeasureExecutionTime.printTotalTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.MeasureExecutionTime", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/persistent_data_cache_common/common.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.cached_data.MeasureExecutionTime.start

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.MeasureExecutionTime", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### persistent_data_cache_common.cached_data.OrderedDict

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

### persistent_data_cache_common.cached_data.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict", 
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

### persistent_data_cache_common.cached_data.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict", 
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

### persistent_data_cache_common.cached_data.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict", 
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

### persistent_data_cache_common.cached_data.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict", 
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

### persistent_data_cache_common.cached_data.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict", 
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

### persistent_data_cache_common.cached_data.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict", 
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

### persistent_data_cache_common.cached_data.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict", 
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

### persistent_data_cache_common.cached_data.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict", 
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

### persistent_data_cache_common.cached_data.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict", 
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

### persistent_data_cache_common.cached_data.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict", 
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

### persistent_data_cache_common.cached_data.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict", 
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

### persistent_data_cache_common.cached_data.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict", 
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

### persistent_data_cache_common.cached_data.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict", 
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

### persistent_data_cache_common.cached_data.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.cached_data.OrderedDict", 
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

### persistent_data_cache_common.cached_data.dumps

- Kind: function
- Signature: (cachedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cachedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/cached_data.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.cached_data.getLogger

- Kind: function
- Signature: (*names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/common.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### persistent_data_cache_common.cached_data.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### persistent_data_cache_common.cached_data.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.cached_data.loads

- Kind: function
- Signature: (string)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "string"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/cached_data.py", 
    "first_line": 91, 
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

- persistent_data_cache_common.cached_data.CreatedData — DECLARES_METHOD → persistent_data_cache_common.cached_data.CreatedData.add (Runtime class dictionary)
- persistent_data_cache_common.cached_data.CreatedData — DECLARES_METHOD → persistent_data_cache_common.cached_data.CreatedData.isEmpty (Runtime class dictionary)
- persistent_data_cache_common.cached_data.CreatedData — DECLARES_METHOD → persistent_data_cache_common.cached_data.CreatedData.toDict (Runtime class dictionary)
- persistent_data_cache_common.cached_data.CreatedData — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.cached_data.LoadedData — DECLARES_METHOD → persistent_data_cache_common.cached_data.LoadedData.deserialize (Runtime class dictionary)
- persistent_data_cache_common.cached_data.LoadedData — DECLARES_PROPERTY → persistent_data_cache_common.cached_data.LoadedData.version (Runtime property descriptor)
- persistent_data_cache_common.cached_data.LoadedData — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.cached_data.MeasureExecutionTime — DECLARES_METHOD → persistent_data_cache_common.cached_data.MeasureExecutionTime._createMetricName (Runtime class dictionary)
- persistent_data_cache_common.cached_data.MeasureExecutionTime — DECLARES_METHOD → persistent_data_cache_common.cached_data.MeasureExecutionTime.printTotalTime (Runtime class dictionary)
- persistent_data_cache_common.cached_data.MeasureExecutionTime — DECLARES_METHOD → persistent_data_cache_common.cached_data.MeasureExecutionTime.start (Runtime class dictionary)
- persistent_data_cache_common.cached_data.MeasureExecutionTime — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.cached_data.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.cached_data.OrderedDict.clear (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.cached_data.OrderedDict.copy (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.cached_data.OrderedDict.fromkeys (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.cached_data.OrderedDict.items (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.cached_data.OrderedDict.iteritems (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.cached_data.OrderedDict.iterkeys (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.cached_data.OrderedDict.itervalues (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.cached_data.OrderedDict.keys (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.cached_data.OrderedDict.move_to_end (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.cached_data.OrderedDict.pop (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.cached_data.OrderedDict.popitem (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.cached_data.OrderedDict.setdefault (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.cached_data.OrderedDict.update (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict — DECLARES_METHOD → persistent_data_cache_common.cached_data.OrderedDict.values (Runtime class dictionary)
- persistent_data_cache_common.cached_data.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- persistent_data_cache_common.cached_data.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- persistent_data_cache_common.cached_data — IMPORTS → typing (Runtime module namespace reference)
- persistent_data_cache_common.cached_data — IMPORTS → wg_pickle (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:13Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 29 relationships.
