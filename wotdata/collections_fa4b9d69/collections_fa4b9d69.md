# collections runtime API

- Module: collections
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:15Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### collections

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "Callable", 
    "Container", 
    "Counter", 
    "Hashable", 
    "ItemsView", 
    "Iterable", 
    "Iterator", 
    "KeysView", 
    "Mapping", 
    "MappingView", 
    "MutableMapping", 
    "MutableSequence", 
    "MutableSet", 
    "OrderedDict", 
    "Sequence", 
    "Set", 
    "Sized", 
    "ValuesView", 
    "_abcoll", 
    "_chain", 
    "_class_template", 
    "_eq", 
    "_field_template", 
    "_get_ident", 
    "_heapq", 
    "_imap", 
    "_iskeyword", 
    "_itemgetter", 
    "_repeat", 
    "_repr_template", 
    "_starmap", 
    "_sys", 
    "defaultdict", 
    "deque", 
    "namedtuple"
  ]
}

### collections.Callable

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

### collections.Container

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

### collections.Counter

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

### collections.Counter.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Counter", 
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

### collections.Counter.elements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Counter", 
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

### collections.Counter.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Counter", 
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

### collections.Counter.most_common

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Counter", 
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

### collections.Counter.subtract

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Counter", 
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

### collections.Counter.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Counter", 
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

### collections.Hashable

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

### collections.ItemsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_from_iterable"
  ], 
  "bases": [
    "_abcoll.MappingView", 
    "_abcoll.Set"
  ]
}

### collections.ItemsView._from_iterable

- Kind: method
- Signature: (self, it)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.ItemsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "it"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.Iterable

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

### collections.Iterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "next"
  ], 
  "bases": [
    "_abcoll.Iterable"
  ]
}

### collections.Iterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Iterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.KeysView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_from_iterable"
  ], 
  "bases": [
    "_abcoll.MappingView", 
    "_abcoll.Set"
  ]
}

### collections.KeysView._from_iterable

- Kind: method
- Signature: (self, it)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.KeysView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "it"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.Mapping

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

### collections.Mapping.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Mapping", 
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

### collections.Mapping.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Mapping", 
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

### collections.Mapping.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Mapping", 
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

### collections.Mapping.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Mapping", 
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

### collections.Mapping.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Mapping", 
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

### collections.Mapping.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Mapping", 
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

### collections.Mapping.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Mapping", 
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

### collections.MappingView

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
    "_abcoll.Sized"
  ]
}

### collections.MutableMapping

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

### collections.MutableMapping.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableMapping", 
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

### collections.MutableMapping.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableMapping", 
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

### collections.MutableMapping.popitem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableMapping", 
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

### collections.MutableMapping.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableMapping", 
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

### collections.MutableMapping.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableMapping", 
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

### collections.MutableSequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "append", 
    "extend", 
    "insert", 
    "pop", 
    "remove", 
    "reverse"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### collections.MutableSequence.append

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSequence", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.MutableSequence.extend

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSequence", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "values"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.MutableSequence.insert

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSequence", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.MutableSequence.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSequence", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.MutableSequence.remove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSequence", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.MutableSequence.reverse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSequence", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.MutableSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "add", 
    "clear", 
    "discard", 
    "pop", 
    "remove"
  ], 
  "bases": [
    "_abcoll.Set"
  ]
}

### collections.MutableSet.add

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.MutableSet.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.MutableSet.discard

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.MutableSet.pop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.MutableSet.remove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.OrderedDict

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

### collections.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict", 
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

### collections.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict", 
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

### collections.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict", 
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

### collections.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict", 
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

### collections.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict", 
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

### collections.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict", 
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

### collections.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict", 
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

### collections.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict", 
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

### collections.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict", 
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

### collections.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict", 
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

### collections.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict", 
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

### collections.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict", 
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

### collections.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict", 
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

### collections.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict", 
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

### collections.Sequence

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
    "count", 
    "index"
  ], 
  "bases": [
    "_abcoll.Sized", 
    "_abcoll.Iterable", 
    "_abcoll.Container"
  ]
}

### collections.Sequence.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Sequence", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.Sequence.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Sequence", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.Set

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_from_iterable", 
    "_hash", 
    "isdisjoint"
  ], 
  "bases": [
    "_abcoll.Sized", 
    "_abcoll.Iterable", 
    "_abcoll.Container"
  ]
}

### collections.Set._from_iterable

- Kind: method
- Signature: (cls, it)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Set", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "it"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.Set._hash

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Set", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.Set.isdisjoint

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Set", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### collections.Sized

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

### collections.ValuesView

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
    "_abcoll.MappingView"
  ]
}

### collections._chain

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

### collections._class_template

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### collections._eq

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

### collections._field_template

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### collections._get_ident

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

### collections._imap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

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

### collections._iskeyword

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

x.__contains__(y) <==> y in x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "x.__contains__(y) <==> y in x.", 
    "kind": "native_callable"
  }
}

### collections._itemgetter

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

### collections._repeat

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

### collections._repr_template

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### collections._starmap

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

### collections.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### collections.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### collections.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- collections.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- collections.Container — INHERITS → __builtin__.object (Runtime class __bases__)
- collections.Counter — DECLARES_METHOD → collections.Counter.copy (Runtime class dictionary)
- collections.Counter — DECLARES_METHOD → collections.Counter.elements (Runtime class dictionary)
- collections.Counter — DECLARES_METHOD → collections.Counter.fromkeys (Runtime class dictionary)
- collections.Counter — DECLARES_METHOD → collections.Counter.most_common (Runtime class dictionary)
- collections.Counter — DECLARES_METHOD → collections.Counter.subtract (Runtime class dictionary)
- collections.Counter — DECLARES_METHOD → collections.Counter.update (Runtime class dictionary)
- collections.Counter — INHERITS → __builtin__.dict (Runtime class __bases__)
- collections.Hashable — INHERITS → __builtin__.object (Runtime class __bases__)
- collections.ItemsView — DECLARES_METHOD → collections.ItemsView._from_iterable (Runtime class dictionary)
- collections.ItemsView — INHERITS → _abcoll.MappingView (Runtime class __bases__)
- collections.ItemsView — INHERITS → _abcoll.Set (Runtime class __bases__)
- collections.Iterable — INHERITS → __builtin__.object (Runtime class __bases__)
- collections.Iterator — DECLARES_METHOD → collections.Iterator.next (Runtime class dictionary)
- collections.Iterator — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- collections.KeysView — DECLARES_METHOD → collections.KeysView._from_iterable (Runtime class dictionary)
- collections.KeysView — INHERITS → _abcoll.MappingView (Runtime class __bases__)
- collections.KeysView — INHERITS → _abcoll.Set (Runtime class __bases__)
- collections.MappingView — INHERITS → _abcoll.Sized (Runtime class __bases__)
- collections.Mapping — DECLARES_METHOD → collections.Mapping.get (Runtime class dictionary)
- collections.Mapping — DECLARES_METHOD → collections.Mapping.items (Runtime class dictionary)
- collections.Mapping — DECLARES_METHOD → collections.Mapping.iteritems (Runtime class dictionary)
- collections.Mapping — DECLARES_METHOD → collections.Mapping.iterkeys (Runtime class dictionary)
- collections.Mapping — DECLARES_METHOD → collections.Mapping.itervalues (Runtime class dictionary)
- collections.Mapping — DECLARES_METHOD → collections.Mapping.keys (Runtime class dictionary)
- collections.Mapping — DECLARES_METHOD → collections.Mapping.values (Runtime class dictionary)
- collections.Mapping — INHERITS → _abcoll.Container (Runtime class __bases__)
- collections.Mapping — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- collections.Mapping — INHERITS → _abcoll.Sized (Runtime class __bases__)
- collections.MutableMapping — DECLARES_METHOD → collections.MutableMapping.clear (Runtime class dictionary)
- collections.MutableMapping — DECLARES_METHOD → collections.MutableMapping.pop (Runtime class dictionary)
- collections.MutableMapping — DECLARES_METHOD → collections.MutableMapping.popitem (Runtime class dictionary)
- collections.MutableMapping — DECLARES_METHOD → collections.MutableMapping.setdefault (Runtime class dictionary)
- collections.MutableMapping — DECLARES_METHOD → collections.MutableMapping.update (Runtime class dictionary)
- collections.MutableMapping — INHERITS → _abcoll.Mapping (Runtime class __bases__)
- collections.MutableSequence — DECLARES_METHOD → collections.MutableSequence.append (Runtime class dictionary)
- collections.MutableSequence — DECLARES_METHOD → collections.MutableSequence.extend (Runtime class dictionary)
- collections.MutableSequence — DECLARES_METHOD → collections.MutableSequence.insert (Runtime class dictionary)
- collections.MutableSequence — DECLARES_METHOD → collections.MutableSequence.pop (Runtime class dictionary)
- collections.MutableSequence — DECLARES_METHOD → collections.MutableSequence.remove (Runtime class dictionary)
- collections.MutableSequence — DECLARES_METHOD → collections.MutableSequence.reverse (Runtime class dictionary)
- collections.MutableSequence — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- collections.MutableSet — DECLARES_METHOD → collections.MutableSet.add (Runtime class dictionary)
- collections.MutableSet — DECLARES_METHOD → collections.MutableSet.clear (Runtime class dictionary)
- collections.MutableSet — DECLARES_METHOD → collections.MutableSet.discard (Runtime class dictionary)
- collections.MutableSet — DECLARES_METHOD → collections.MutableSet.pop (Runtime class dictionary)
- collections.MutableSet — DECLARES_METHOD → collections.MutableSet.remove (Runtime class dictionary)
- collections.MutableSet — INHERITS → _abcoll.Set (Runtime class __bases__)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.clear (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.copy (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.fromkeys (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.items (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.iteritems (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.iterkeys (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.itervalues (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.keys (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.move_to_end (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.pop (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.popitem (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.setdefault (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.update (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.values (Runtime class dictionary)
- collections.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- collections.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- collections.Sequence — DECLARES_METHOD → collections.Sequence.count (Runtime class dictionary)
- collections.Sequence — DECLARES_METHOD → collections.Sequence.index (Runtime class dictionary)
- collections.Sequence — INHERITS → _abcoll.Container (Runtime class __bases__)
- collections.Sequence — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- collections.Sequence — INHERITS → _abcoll.Sized (Runtime class __bases__)
- collections.Set — DECLARES_METHOD → collections.Set._from_iterable (Runtime class dictionary)
- collections.Set — DECLARES_METHOD → collections.Set._hash (Runtime class dictionary)
- collections.Set — DECLARES_METHOD → collections.Set.isdisjoint (Runtime class dictionary)
- collections.Set — INHERITS → _abcoll.Container (Runtime class __bases__)
- collections.Set — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- collections.Set — INHERITS → _abcoll.Sized (Runtime class __bases__)
- collections.Sized — INHERITS → __builtin__.object (Runtime class __bases__)
- collections.ValuesView — INHERITS → _abcoll.MappingView (Runtime class __bases__)
- collections._chain — INHERITS → __builtin__.object (Runtime class __bases__)
- collections._imap — INHERITS → __builtin__.object (Runtime class __bases__)
- collections._itemgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- collections._repeat — INHERITS → __builtin__.object (Runtime class __bases__)
- collections._starmap — INHERITS → __builtin__.object (Runtime class __bases__)
- collections.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- collections.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- collections — IMPORTS → _abcoll (Runtime module namespace reference)
- collections — IMPORTS → heapq (Runtime module namespace reference)
- collections — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:15Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 88 relationships.
