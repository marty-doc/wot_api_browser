# future.backports.misc runtime API

- Module: future.backports.misc
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:28Z
- Symbols: 135
- Resources: 0

## Runtime symbols

### future.backports.misc

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "ChainMap", 
    "Counter", 
    "Mapping", 
    "MutableMapping", 
    "OrderedDict", 
    "PY2", 
    "PY26", 
    "PY3", 
    "SOCK_STREAM", 
    "_ChainMap", 
    "_Counter", 
    "_GLOBAL_DEFAULT_TIMEOUT", 
    "_Link", 
    "_OrderedDict", 
    "_ceil", 
    "_chain", 
    "_check_output", 
    "_cmp_to_key", 
    "_count", 
    "_count_elements", 
    "_create_connection", 
    "_eq", 
    "_heapq", 
    "_itemgetter", 
    "_proxy", 
    "_recursive_repr", 
    "_repeat", 
    "_starmap", 
    "absolute_import", 
    "ceil", 
    "check_output", 
    "cmp_to_key", 
    "count", 
    "create_connection", 
    "error", 
    "get_ident", 
    "getaddrinfo", 
    "islice", 
    "itemgetter", 
    "iteritems", 
    "itervalues", 
    "nlargest", 
    "oldceil", 
    "recursive_repr", 
    "socket", 
    "subprocess", 
    "sys"
  ]
}

### future.backports.misc.ChainMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "get", 
    "new_child", 
    "parents", 
    "pop", 
    "popitem"
  ], 
  "bases": [
    "_abcoll.MutableMapping"
  ]
}

### future.backports.misc.ChainMap.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.ChainMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.ChainMap.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.ChainMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.ChainMap.fromkeys

- Kind: method
- Signature: (cls, iterable, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.ChainMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "iterable"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 806, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### future.backports.misc.ChainMap.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.ChainMap", 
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
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.ChainMap.new_child

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.ChainMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "m"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.ChainMap.parents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.backports.misc.ChainMap"
}

### future.backports.misc.ChainMap.pop

- Kind: method
- Signature: (self, key, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.ChainMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 847, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### future.backports.misc.ChainMap.popitem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.ChainMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.Counter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "copy", 
    "elements", 
    "fromkeys", 
    "most_common", 
    "subtract", 
    "update"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### future.backports.misc.Counter.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.Counter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.Counter.elements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.Counter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.Counter.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.Counter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "v"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.Counter.most_common

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.Counter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "n"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.Counter.subtract

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.Counter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.backports.misc.Counter.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.Counter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.backports.misc.Mapping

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

### future.backports.misc.Mapping.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.Mapping", 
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

### future.backports.misc.Mapping.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.Mapping", 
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

### future.backports.misc.Mapping.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.Mapping", 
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

### future.backports.misc.Mapping.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.Mapping", 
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

### future.backports.misc.Mapping.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.Mapping", 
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

### future.backports.misc.Mapping.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.Mapping", 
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

### future.backports.misc.Mapping.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.Mapping", 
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

### future.backports.misc.MutableMapping

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_MutableMapping__marker", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update"
  ], 
  "bases": [
    "_abcoll.Mapping"
  ]
}

### future.backports.misc.MutableMapping.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.MutableMapping", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.MutableMapping.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.MutableMapping", 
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

### future.backports.misc.MutableMapping.popitem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.MutableMapping", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.MutableMapping.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.MutableMapping", 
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

### future.backports.misc.MutableMapping.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.MutableMapping", 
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

### future.backports.misc.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_OrderedDict__marker", 
    "_OrderedDict__update", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values", 
    "viewitems", 
    "viewkeys", 
    "viewvalues"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### future.backports.misc.OrderedDict._OrderedDict__update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.OrderedDict", 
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

### future.backports.misc.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.OrderedDict", 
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
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.OrderedDict", 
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
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.OrderedDict", 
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

### future.backports.misc.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.OrderedDict.viewitems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.OrderedDict.viewkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.OrderedDict.viewvalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.PY2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.backports.misc.PY26

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.backports.misc.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.backports.misc.SOCK_STREAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### future.backports.misc._ChainMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "get", 
    "new_child", 
    "parents", 
    "pop", 
    "popitem"
  ], 
  "bases": [
    "_abcoll.MutableMapping"
  ]
}

### future.backports.misc._ChainMap.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._ChainMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._ChainMap.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._ChainMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._ChainMap.fromkeys

- Kind: method
- Signature: (cls, iterable, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._ChainMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "iterable"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 806, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### future.backports.misc._ChainMap.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._ChainMap", 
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
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._ChainMap.new_child

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._ChainMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "m"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._ChainMap.parents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.backports.misc._ChainMap"
}

### future.backports.misc._ChainMap.pop

- Kind: method
- Signature: (self, key, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._ChainMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 847, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### future.backports.misc._ChainMap.popitem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._ChainMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._Counter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_keep_positive", 
    "copy", 
    "elements", 
    "fromkeys", 
    "most_common", 
    "subtract", 
    "update"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### future.backports.misc._Counter._keep_positive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._Counter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._Counter.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._Counter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._Counter.elements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._Counter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._Counter.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._Counter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "v"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._Counter.most_common

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._Counter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "n"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._Counter.subtract

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._Counter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.backports.misc._Counter.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._Counter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.backports.misc._Link

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "key", 
    "next", 
    "prev"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.backports.misc._OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_OrderedDict__marker", 
    "_OrderedDict__update", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### future.backports.misc._OrderedDict._OrderedDict__update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._OrderedDict", 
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

### future.backports.misc._OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._OrderedDict", 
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

### future.backports.misc._OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._OrderedDict", 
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

### future.backports.misc._OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._OrderedDict", 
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
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._OrderedDict", 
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

### future.backports.misc._OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc._OrderedDict", 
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

### future.backports.misc._ceil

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.backports.misc._check_output

- Kind: function
- Signature: (*popenargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 716, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.backports.misc._cmp_to_key

- Kind: function
- Signature: (mycmp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mycmp"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._count

- Kind: function
- Signature: (start=0, step=1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "start", 
      "step"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._count_elements

- Kind: function
- Signature: (mapping, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "mapping", 
      "iterable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._create_connection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "address", 
      "timeout", 
      "source_address"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.object>", 
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._eq

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

eq(a, b) -- Same as a==b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "eq(a, b) -- Same as a==b.", 
    "kind": "native_callable"
  }
}

### future.backports.misc._itemgetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.backports.misc._proxy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

proxy(object[, callback]) -- create a proxy object that weakly
references 'object'.  'callback', if given, is called with a
reference to the proxy when 'object' is about to be finalized.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "proxy(object[, callback]) -- create a proxy object that weakly\nreferences 'object'.  'callback', if given, is called with a\nreference to the proxy when 'object' is about to be finalized.", 
    "kind": "native_callable"
  }
}

### future.backports.misc._recursive_repr

- Kind: function
- Signature: (fillvalue=...)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fillvalue"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "..."
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc._repeat

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

repeat(object [,times]) -> create an iterator which returns the object
for the specified number of times.  If not specified, returns the object
endlessly.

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

### future.backports.misc._starmap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

starmap(function, sequence) --> starmap object

Return an iterator whose values are returned from the function evaluated
with an argument tuple taken from the given sequence.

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

### future.backports.misc.ceil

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.check_output

- Kind: function
- Signature: (*popenargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.backports.misc.cmp_to_key

- Kind: function
- Signature: (mycmp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mycmp"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.count

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

count(start=0, step=1) --> count object

Return a count object whose .next() method returns consecutive values.
Equivalent to:

    def count(firstval=0, step=1):
        x = firstval
        while 1:
            yield x
            x += step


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

### future.backports.misc.create_connection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "address", 
      "timeout", 
      "source_address"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>", 
      ""
    ], 
    "filename": "scripts/common/Lib/socket.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.IOError"
  ]
}

### future.backports.misc.get_ident

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

get_ident() -> integer

Return a non-zero integer that uniquely identifies the current thread
amongst other threads that exist simultaneously.
This may be used to identify per-thread resources.
Even though on some platforms threads identities may appear to be
allocated consecutive numbers starting at 1, this behavior should not
be relied upon, and the number should be seen purely as a magic cookie.
A thread's identity may be reused for another thread after it exits.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "get_ident() -> integer\n\nReturn a non-zero integer that uniquely identifies the current thread\namongst other threads that exist simultaneously.\nThis may be used to identify per-thread resources.\nEven though on some platforms threads identities may appear to be\nallocated consecutive numbers starting at 1, this behavior should not\nbe relied upon, and the number should be seen purely as a magic cookie.\nA thread's identity may be reused for another thread after it exits.", 
    "kind": "native_callable"
  }
}

### future.backports.misc.getaddrinfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getaddrinfo(host, port [, family, socktype, proto, flags])
    -> list of (family, socktype, proto, canonname, sockaddr)

Resolve host and port into addrinfo struct.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getaddrinfo(host, port [, family, socktype, proto, flags])\n    -> list of (family, socktype, proto, canonname, sockaddr)\n\nResolve host and port into addrinfo struct.", 
    "kind": "native_callable"
  }
}

### future.backports.misc.islice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

islice(iterable, [start,] stop [, step]) --> islice object

Return an iterator whose next() method returns selected values from an
iterable.  If start is specified, will skip all preceding elements;
otherwise, start defaults to zero.  Step defaults to one.  If
specified as another value, step determines how many values are 
skipped between successive calls.  Works like a slice() on a list
but returns an iterator.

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

### future.backports.misc.itemgetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.backports.misc.iteritems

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

### future.backports.misc.itervalues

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
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### future.backports.misc.nlargest

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "n", 
      "iterable", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/heapq.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.oldceil

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ceil(x)\n\nReturn the ceiling of x as a float.\nThis is the smallest integral value >= x.", 
    "kind": "native_callable"
  }
}

### future.backports.misc.recursive_repr

- Kind: function
- Signature: (fillvalue=...)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fillvalue"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "..."
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/backports/misc.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.socket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

socket([family[, type[, proto]]]) -> socket object

Open a socket of the given type.  The family argument specifies the
address family; it defaults to AF_INET.  The type argument specifies
whether this is a stream (SOCK_STREAM, this is the default)
or datagram (SOCK_DGRAM) socket.  The protocol argument defaults to 0,
specifying the default protocol.  Keyword arguments are accepted.

A socket object represents one endpoint of a network connection.

Methods of socket objects (keyword arguments not allowed):

accept() -- accept a connection, returning new socket and client address
bind(addr) -- bind the socket to a local address
close() -- close the socket
connect(addr) -- connect the socket to a remote address
connect_ex(addr) -- connect, return an error code instead of an exception
dup() -- return a new socket object identical to the current one [*]
fileno() -- return underlying file descriptor
getpeername() -- return remote address [*]
getsockname() -- return local address
getsockopt(level, optname[, buflen]) -- get socket options
gettimeout() -- return timeout or None
listen(n) -- start listening for incoming connections
makefile([mode, [bufsize]]) -- return a file object for the socket [*]
recv(buflen[, flags]) -- receive data
recv_into(buffer[, nbytes[, flags]]) -- receive data (into a buffer)
recvfrom(buflen[, flags]) -- receive data and sender's address
recvfrom_into(buffer[, nbytes, [, flags])
  -- receive data and sender's address (into a buffer)
sendall(data[, flags]) -- send all data
send(data[, flags]) -- send data, may not send all of it
sendto(data[, flags], addr) -- send data to a given address
setblocking(0 | 1) -- set or clear the blocking I/O flag
setsockopt(level, optname, value) -- set socket options
settimeout(None | float) -- set or clear the timeout
shutdown(how) -- shut down traffic in one or both directions

 [*] not available on all platforms!

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_sock", 
    "accept", 
    "bind", 
    "close", 
    "connect", 
    "connect_ex", 
    "dup", 
    "family", 
    "fileno", 
    "getpeername", 
    "getsockname", 
    "getsockopt", 
    "gettimeout", 
    "ioctl", 
    "listen", 
    "makefile", 
    "proto", 
    "recv", 
    "recv_into", 
    "recvfrom", 
    "recvfrom_into", 
    "send", 
    "sendall", 
    "sendto", 
    "setblocking", 
    "setsockopt", 
    "settimeout", 
    "shutdown", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.backports.misc.socket.accept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

accept() -> (socket object, address info)

Wait for an incoming connection.  Return a new socket representing the
connection, and the address of the client.  For IP sockets, the address
info is a pair (hostaddr, port).

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/socket.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.socket.bind

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

bind(address)

Bind the socket to a local address.  For IP sockets, the address is a
pair (host, port); the host must refer to the local host. For raw packet
sockets the address is a tuple (ifname, proto [,pkttype [,hatype]])

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "bind(address)\n\nBind the socket to a local address.  For IP sockets, the address is a\npair (host, port); the host must refer to the local host. For raw packet\nsockets the address is a tuple (ifname, proto [,pkttype [,hatype]])", 
    "kind": "native_callable"
  }
}

### future.backports.misc.socket.close

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

close()

Close the socket.  It cannot be used after this call.

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_closedsocket", 
      "_delegate_methods", 
      "setattr"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.type>", 
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/Lib/socket.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.socket.connect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

connect(address)

Connect the socket to a remote address.  For IP sockets, the address
is a pair (host, port).

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "connect(address)\n\nConnect the socket to a remote address.  For IP sockets, the address\nis a pair (host, port).", 
    "kind": "native_callable"
  }
}

### future.backports.misc.socket.connect_ex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

connect_ex(address) -> errno

This is like connect(address), but returns an error code (the errno value)
instead of raising an exception when an error occurs.

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "connect_ex(address) -> errno\n\nThis is like connect(address), but returns an error code (the errno value)\ninstead of raising an exception when an error occurs.", 
    "kind": "native_callable"
  }
}

### future.backports.misc.socket.dup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/socket.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.socket.family

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

the socket family

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.backports.misc.socket"
}

### future.backports.misc.socket.fileno

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

fileno() -> integer

Return the integer file descriptor of the socket.

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "fileno() -> integer\n\nReturn the integer file descriptor of the socket.", 
    "kind": "native_callable"
  }
}

### future.backports.misc.socket.getpeername

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getpeername() -> address info

Return the address of the remote endpoint.  For IP sockets, the address
info is a pair (hostaddr, port).

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getpeername() -> address info\n\nReturn the address of the remote endpoint.  For IP sockets, the address\ninfo is a pair (hostaddr, port).", 
    "kind": "native_callable"
  }
}

### future.backports.misc.socket.getsockname

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getsockname() -> address info

Return the address of the local endpoint.  For IP sockets, the address
info is a pair (hostaddr, port).

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getsockname() -> address info\n\nReturn the address of the local endpoint.  For IP sockets, the address\ninfo is a pair (hostaddr, port).", 
    "kind": "native_callable"
  }
}

### future.backports.misc.socket.getsockopt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getsockopt(level, option[, buffersize]) -> value

Get a socket option.  See the Unix manual for level and option.
If a nonzero buffersize argument is given, the return value is a
string of that length; otherwise it is an integer.

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getsockopt(level, option[, buffersize]) -> value\n\nGet a socket option.  See the Unix manual for level and option.\nIf a nonzero buffersize argument is given, the return value is a\nstring of that length; otherwise it is an integer.", 
    "kind": "native_callable"
  }
}

### future.backports.misc.socket.gettimeout

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

gettimeout() -> timeout

Returns the timeout in seconds (float) associated with socket 
operations. A timeout of None indicates that timeouts on socket 
operations are disabled.

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "gettimeout() -> timeout\n\nReturns the timeout in seconds (float) associated with socket \noperations. A timeout of None indicates that timeouts on socket \noperations are disabled.", 
    "kind": "native_callable"
  }
}

### future.backports.misc.socket.ioctl

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

ioctl(cmd, option) -> long

Control the socket with WSAIoctl syscall. Currently supported 'cmd' values are
SIO_RCVALL:  'option' must be one of the socket.RCVALL_* constants.
SIO_KEEPALIVE_VALS:  'option' is a tuple of (onoff, timeout, interval).

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "ioctl(cmd, option) -> long\n\nControl the socket with WSAIoctl syscall. Currently supported 'cmd' values are\nSIO_RCVALL:  'option' must be one of the socket.RCVALL_* constants.\nSIO_KEEPALIVE_VALS:  'option' is a tuple of (onoff, timeout, interval).", 
    "kind": "native_callable"
  }
}

### future.backports.misc.socket.listen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

listen(backlog)

Enable a server to accept connections.  The backlog argument must be at
least 0 (if it is lower, it is set to 0); it specifies the number of
unaccepted connections that the system will allow before refusing new
connections.

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "listen(backlog)\n\nEnable a server to accept connections.  The backlog argument must be at\nleast 0 (if it is lower, it is set to 0); it specifies the number of\nunaccepted connections that the system will allow before refusing new\nconnections.", 
    "kind": "native_callable"
  }
}

### future.backports.misc.socket.makefile

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "bufsize"
    ], 
    "code_flags": 67, 
    "defaults": [
      "r", 
      "-1"
    ], 
    "filename": "scripts/common/Lib/socket.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.backports.misc.socket.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

the socket protocol

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.backports.misc.socket"
}

### future.backports.misc.socket.sendall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

sendall(data[, flags])

Send a data string to the socket.  For the optional flags
argument, see the Unix manual.  This calls send() repeatedly
until all data is sent.  If an error occurs, it's impossible
to tell how much data has been sent.

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "sendall(data[, flags])\n\nSend a data string to the socket.  For the optional flags\nargument, see the Unix manual.  This calls send() repeatedly\nuntil all data is sent.  If an error occurs, it's impossible\nto tell how much data has been sent.", 
    "kind": "native_callable"
  }
}

### future.backports.misc.socket.setblocking

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setblocking(flag)

Set the socket to blocking (flag is true) or non-blocking (false).
setblocking(True) is equivalent to settimeout(None);
setblocking(False) is equivalent to settimeout(0.0).

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setblocking(flag)\n\nSet the socket to blocking (flag is true) or non-blocking (false).\nsetblocking(True) is equivalent to settimeout(None);\nsetblocking(False) is equivalent to settimeout(0.0).", 
    "kind": "native_callable"
  }
}

### future.backports.misc.socket.setsockopt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setsockopt(level, option, value)

Set a socket option.  See the Unix manual for level and option.
The value argument can either be an integer or a string.

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setsockopt(level, option, value)\n\nSet a socket option.  See the Unix manual for level and option.\nThe value argument can either be an integer or a string.", 
    "kind": "native_callable"
  }
}

### future.backports.misc.socket.settimeout

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

settimeout(timeout)

Set a timeout on socket operations.  'timeout' can be a float,
giving in seconds, or None.  Setting a timeout of None disables
the timeout feature and is equivalent to setblocking(1).
Setting a timeout of zero is the same as setblocking(0).

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "settimeout(timeout)\n\nSet a timeout on socket operations.  'timeout' can be a float,\ngiving in seconds, or None.  Setting a timeout of None disables\nthe timeout feature and is equivalent to setblocking(1).\nSetting a timeout of zero is the same as setblocking(0).", 
    "kind": "native_callable"
  }
}

### future.backports.misc.socket.shutdown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

shutdown(flag)

Shut down the reading side of the socket (flag == SHUT_RD), the writing side
of the socket (flag == SHUT_WR), or both ends (flag == SHUT_RDWR).

Attributes JSON:
{
  "owner_class": "future.backports.misc.socket", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "shutdown(flag)\n\nShut down the reading side of the socket (flag == SHUT_RD), the writing side\nof the socket (flag == SHUT_WR), or both ends (flag == SHUT_RDWR).", 
    "kind": "native_callable"
  }
}

### future.backports.misc.socket.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

the socket type

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.backports.misc.socket"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- future.backports.misc.ChainMap — DECLARES_METHOD → future.backports.misc.ChainMap.clear (Runtime class dictionary)
- future.backports.misc.ChainMap — DECLARES_METHOD → future.backports.misc.ChainMap.copy (Runtime class dictionary)
- future.backports.misc.ChainMap — DECLARES_METHOD → future.backports.misc.ChainMap.fromkeys (Runtime class dictionary)
- future.backports.misc.ChainMap — DECLARES_METHOD → future.backports.misc.ChainMap.get (Runtime class dictionary)
- future.backports.misc.ChainMap — DECLARES_METHOD → future.backports.misc.ChainMap.new_child (Runtime class dictionary)
- future.backports.misc.ChainMap — DECLARES_METHOD → future.backports.misc.ChainMap.pop (Runtime class dictionary)
- future.backports.misc.ChainMap — DECLARES_METHOD → future.backports.misc.ChainMap.popitem (Runtime class dictionary)
- future.backports.misc.ChainMap — DECLARES_PROPERTY → future.backports.misc.ChainMap.parents (Runtime property descriptor)
- future.backports.misc.ChainMap — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- future.backports.misc.Counter — DECLARES_METHOD → future.backports.misc.Counter.copy (Runtime class dictionary)
- future.backports.misc.Counter — DECLARES_METHOD → future.backports.misc.Counter.elements (Runtime class dictionary)
- future.backports.misc.Counter — DECLARES_METHOD → future.backports.misc.Counter.fromkeys (Runtime class dictionary)
- future.backports.misc.Counter — DECLARES_METHOD → future.backports.misc.Counter.most_common (Runtime class dictionary)
- future.backports.misc.Counter — DECLARES_METHOD → future.backports.misc.Counter.subtract (Runtime class dictionary)
- future.backports.misc.Counter — DECLARES_METHOD → future.backports.misc.Counter.update (Runtime class dictionary)
- future.backports.misc.Counter — INHERITS → __builtin__.dict (Runtime class __bases__)
- future.backports.misc.Mapping — DECLARES_METHOD → future.backports.misc.Mapping.get (Runtime class dictionary)
- future.backports.misc.Mapping — DECLARES_METHOD → future.backports.misc.Mapping.items (Runtime class dictionary)
- future.backports.misc.Mapping — DECLARES_METHOD → future.backports.misc.Mapping.iteritems (Runtime class dictionary)
- future.backports.misc.Mapping — DECLARES_METHOD → future.backports.misc.Mapping.iterkeys (Runtime class dictionary)
- future.backports.misc.Mapping — DECLARES_METHOD → future.backports.misc.Mapping.itervalues (Runtime class dictionary)
- future.backports.misc.Mapping — DECLARES_METHOD → future.backports.misc.Mapping.keys (Runtime class dictionary)
- future.backports.misc.Mapping — DECLARES_METHOD → future.backports.misc.Mapping.values (Runtime class dictionary)
- future.backports.misc.Mapping — INHERITS → _abcoll.Container (Runtime class __bases__)
- future.backports.misc.Mapping — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- future.backports.misc.Mapping — INHERITS → _abcoll.Sized (Runtime class __bases__)
- future.backports.misc.MutableMapping — DECLARES_METHOD → future.backports.misc.MutableMapping.clear (Runtime class dictionary)
- future.backports.misc.MutableMapping — DECLARES_METHOD → future.backports.misc.MutableMapping.pop (Runtime class dictionary)
- future.backports.misc.MutableMapping — DECLARES_METHOD → future.backports.misc.MutableMapping.popitem (Runtime class dictionary)
- future.backports.misc.MutableMapping — DECLARES_METHOD → future.backports.misc.MutableMapping.setdefault (Runtime class dictionary)
- future.backports.misc.MutableMapping — DECLARES_METHOD → future.backports.misc.MutableMapping.update (Runtime class dictionary)
- future.backports.misc.MutableMapping — INHERITS → _abcoll.Mapping (Runtime class __bases__)
- future.backports.misc.OrderedDict — DECLARES_METHOD → future.backports.misc.OrderedDict._OrderedDict__update (Runtime class dictionary)
- future.backports.misc.OrderedDict — DECLARES_METHOD → future.backports.misc.OrderedDict.clear (Runtime class dictionary)
- future.backports.misc.OrderedDict — DECLARES_METHOD → future.backports.misc.OrderedDict.copy (Runtime class dictionary)
- future.backports.misc.OrderedDict — DECLARES_METHOD → future.backports.misc.OrderedDict.fromkeys (Runtime class dictionary)
- future.backports.misc.OrderedDict — DECLARES_METHOD → future.backports.misc.OrderedDict.items (Runtime class dictionary)
- future.backports.misc.OrderedDict — DECLARES_METHOD → future.backports.misc.OrderedDict.iteritems (Runtime class dictionary)
- future.backports.misc.OrderedDict — DECLARES_METHOD → future.backports.misc.OrderedDict.iterkeys (Runtime class dictionary)
- future.backports.misc.OrderedDict — DECLARES_METHOD → future.backports.misc.OrderedDict.itervalues (Runtime class dictionary)
- future.backports.misc.OrderedDict — DECLARES_METHOD → future.backports.misc.OrderedDict.keys (Runtime class dictionary)
- future.backports.misc.OrderedDict — DECLARES_METHOD → future.backports.misc.OrderedDict.pop (Runtime class dictionary)
- future.backports.misc.OrderedDict — DECLARES_METHOD → future.backports.misc.OrderedDict.popitem (Runtime class dictionary)
- future.backports.misc.OrderedDict — DECLARES_METHOD → future.backports.misc.OrderedDict.setdefault (Runtime class dictionary)
- future.backports.misc.OrderedDict — DECLARES_METHOD → future.backports.misc.OrderedDict.update (Runtime class dictionary)
- future.backports.misc.OrderedDict — DECLARES_METHOD → future.backports.misc.OrderedDict.values (Runtime class dictionary)
- future.backports.misc.OrderedDict — DECLARES_METHOD → future.backports.misc.OrderedDict.viewitems (Runtime class dictionary)
- future.backports.misc.OrderedDict — DECLARES_METHOD → future.backports.misc.OrderedDict.viewkeys (Runtime class dictionary)
- future.backports.misc.OrderedDict — DECLARES_METHOD → future.backports.misc.OrderedDict.viewvalues (Runtime class dictionary)
- future.backports.misc.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- future.backports.misc._ChainMap — DECLARES_METHOD → future.backports.misc._ChainMap.clear (Runtime class dictionary)
- future.backports.misc._ChainMap — DECLARES_METHOD → future.backports.misc._ChainMap.copy (Runtime class dictionary)
- future.backports.misc._ChainMap — DECLARES_METHOD → future.backports.misc._ChainMap.fromkeys (Runtime class dictionary)
- future.backports.misc._ChainMap — DECLARES_METHOD → future.backports.misc._ChainMap.get (Runtime class dictionary)
- future.backports.misc._ChainMap — DECLARES_METHOD → future.backports.misc._ChainMap.new_child (Runtime class dictionary)
- future.backports.misc._ChainMap — DECLARES_METHOD → future.backports.misc._ChainMap.pop (Runtime class dictionary)
- future.backports.misc._ChainMap — DECLARES_METHOD → future.backports.misc._ChainMap.popitem (Runtime class dictionary)
- future.backports.misc._ChainMap — DECLARES_PROPERTY → future.backports.misc._ChainMap.parents (Runtime property descriptor)
- future.backports.misc._ChainMap — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- future.backports.misc._Counter — DECLARES_METHOD → future.backports.misc._Counter._keep_positive (Runtime class dictionary)
- future.backports.misc._Counter — DECLARES_METHOD → future.backports.misc._Counter.copy (Runtime class dictionary)
- future.backports.misc._Counter — DECLARES_METHOD → future.backports.misc._Counter.elements (Runtime class dictionary)
- future.backports.misc._Counter — DECLARES_METHOD → future.backports.misc._Counter.fromkeys (Runtime class dictionary)
- future.backports.misc._Counter — DECLARES_METHOD → future.backports.misc._Counter.most_common (Runtime class dictionary)
- future.backports.misc._Counter — DECLARES_METHOD → future.backports.misc._Counter.subtract (Runtime class dictionary)
- future.backports.misc._Counter — DECLARES_METHOD → future.backports.misc._Counter.update (Runtime class dictionary)
- future.backports.misc._Counter — INHERITS → __builtin__.dict (Runtime class __bases__)
- future.backports.misc._Link — INHERITS → __builtin__.object (Runtime class __bases__)
- future.backports.misc._OrderedDict — DECLARES_METHOD → future.backports.misc._OrderedDict._OrderedDict__update (Runtime class dictionary)
- future.backports.misc._OrderedDict — DECLARES_METHOD → future.backports.misc._OrderedDict.clear (Runtime class dictionary)
- future.backports.misc._OrderedDict — DECLARES_METHOD → future.backports.misc._OrderedDict.copy (Runtime class dictionary)
- future.backports.misc._OrderedDict — DECLARES_METHOD → future.backports.misc._OrderedDict.fromkeys (Runtime class dictionary)
- future.backports.misc._OrderedDict — DECLARES_METHOD → future.backports.misc._OrderedDict.items (Runtime class dictionary)
- future.backports.misc._OrderedDict — DECLARES_METHOD → future.backports.misc._OrderedDict.keys (Runtime class dictionary)
- future.backports.misc._OrderedDict — DECLARES_METHOD → future.backports.misc._OrderedDict.move_to_end (Runtime class dictionary)
- future.backports.misc._OrderedDict — DECLARES_METHOD → future.backports.misc._OrderedDict.pop (Runtime class dictionary)
- future.backports.misc._OrderedDict — DECLARES_METHOD → future.backports.misc._OrderedDict.popitem (Runtime class dictionary)
- future.backports.misc._OrderedDict — DECLARES_METHOD → future.backports.misc._OrderedDict.setdefault (Runtime class dictionary)
- future.backports.misc._OrderedDict — DECLARES_METHOD → future.backports.misc._OrderedDict.update (Runtime class dictionary)
- future.backports.misc._OrderedDict — DECLARES_METHOD → future.backports.misc._OrderedDict.values (Runtime class dictionary)
- future.backports.misc._OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- future.backports.misc._chain — INHERITS → __builtin__.object (Runtime class __bases__)
- future.backports.misc._itemgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- future.backports.misc._repeat — INHERITS → __builtin__.object (Runtime class __bases__)
- future.backports.misc._starmap — INHERITS → __builtin__.object (Runtime class __bases__)
- future.backports.misc.count — INHERITS → __builtin__.object (Runtime class __bases__)
- future.backports.misc.error — INHERITS → exceptions.IOError (Runtime class __bases__)
- future.backports.misc.islice — INHERITS → __builtin__.object (Runtime class __bases__)
- future.backports.misc.itemgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.accept (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.bind (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.close (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.connect (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.connect_ex (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.dup (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.fileno (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.getpeername (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.getsockname (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.getsockopt (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.gettimeout (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.ioctl (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.listen (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.makefile (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.sendall (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.setblocking (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.setsockopt (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.settimeout (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_METHOD → future.backports.misc.socket.shutdown (Runtime class dictionary)
- future.backports.misc.socket — DECLARES_PROPERTY → future.backports.misc.socket.family (Runtime property descriptor)
- future.backports.misc.socket — DECLARES_PROPERTY → future.backports.misc.socket.proto (Runtime property descriptor)
- future.backports.misc.socket — DECLARES_PROPERTY → future.backports.misc.socket.type (Runtime property descriptor)
- future.backports.misc.socket — INHERITS → __builtin__.object (Runtime class __bases__)
- future.backports.misc — IMPORTS → heapq (Runtime module namespace reference)
- future.backports.misc — IMPORTS → subprocess (Runtime module namespace reference)
- future.backports.misc — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:28Z | runtime_introspection | Read-only REPL inventory: 135 symbols and 115 relationships.
