# weakref runtime API

- Module: weakref
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:16Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### weakref

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CallableProxyType", 
    "KeyedRef", 
    "ProxyType", 
    "ProxyTypes", 
    "ReferenceError", 
    "ReferenceType", 
    "UserDict", 
    "WeakKeyDictionary", 
    "WeakSet", 
    "WeakValueDictionary", 
    "_IterationGuard", 
    "_remove_dead_weakref", 
    "getweakrefcount", 
    "getweakrefs", 
    "proxy", 
    "ref"
  ]
}

### weakref.CallableProxyType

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

### weakref.KeyedRef

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "key"
  ], 
  "bases": [
    "__builtin__.weakref"
  ]
}

### weakref.ProxyType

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

### weakref.ReferenceError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Weak ref proxy used after referent went away.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### weakref.ReferenceType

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

### weakref.WeakKeyDictionary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_commit_removals", 
    "copy", 
    "get", 
    "has_key", 
    "items", 
    "iteritems", 
    "iterkeyrefs", 
    "iterkeys", 
    "itervalues", 
    "keyrefs", 
    "keys", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update"
  ], 
  "bases": [
    "UserDict.UserDict"
  ]
}

### weakref.WeakKeyDictionary._commit_removals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakKeyDictionary.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakKeyDictionary.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary", 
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
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakKeyDictionary.has_key

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakKeyDictionary.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakKeyDictionary.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakKeyDictionary.iterkeyrefs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakKeyDictionary.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakKeyDictionary.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakKeyDictionary.keyrefs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakKeyDictionary.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakKeyDictionary.pop

- Kind: method
- Signature: (self, key, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### weakref.WeakKeyDictionary.popitem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakKeyDictionary.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary", 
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
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakKeyDictionary.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dict"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### weakref.WeakSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_commit_removals", 
    "add", 
    "clear", 
    "copy", 
    "difference", 
    "difference_update", 
    "discard", 
    "intersection", 
    "intersection_update", 
    "isdisjoint", 
    "issubset", 
    "issuperset", 
    "pop", 
    "remove", 
    "symmetric_difference", 
    "symmetric_difference_update", 
    "union", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### weakref.WeakSet._commit_removals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakSet.add

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakSet.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakSet.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakSet.difference

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakSet.difference_update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakSet.discard

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakSet.intersection

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakSet.intersection_update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakSet.isdisjoint

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakSet.issubset

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakSet.issuperset

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakSet.pop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakSet.remove

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakSet.symmetric_difference

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakSet.symmetric_difference_update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakSet.union

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakSet.update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_weakrefset.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakValueDictionary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_commit_removals", 
    "clear", 
    "copy", 
    "get", 
    "has_key", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervaluerefs", 
    "itervalues", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "valuerefs", 
    "values"
  ], 
  "bases": [
    "UserDict.UserDict"
  ]
}

### weakref.WeakValueDictionary._commit_removals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakValueDictionary.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakValueDictionary.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakValueDictionary.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary", 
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
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakValueDictionary.has_key

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakValueDictionary.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakValueDictionary.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakValueDictionary.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakValueDictionary.itervaluerefs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakValueDictionary.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakValueDictionary.pop

- Kind: method
- Signature: (self, key, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### weakref.WeakValueDictionary.popitem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakValueDictionary.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary", 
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
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakValueDictionary.update

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### weakref.WeakValueDictionary.valuerefs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref.WeakValueDictionary.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/weakref.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### weakref._IterationGuard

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

### weakref._remove_dead_weakref

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

_remove_dead_weakref(dict, key) -- atomically remove key from dict
if it points to a dead weakref.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "_remove_dead_weakref(dict, key) -- atomically remove key from dict\nif it points to a dead weakref.", 
    "kind": "native_callable"
  }
}

### weakref.getweakrefcount

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getweakrefcount(object) -- return the number of weak references
to 'object'.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getweakrefcount(object) -- return the number of weak references\nto 'object'.", 
    "kind": "native_callable"
  }
}

### weakref.getweakrefs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getweakrefs(object) -- return a list of all weak reference objects
that point to 'object'.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getweakrefs(object) -- return a list of all weak reference objects\nthat point to 'object'.", 
    "kind": "native_callable"
  }
}

### weakref.proxy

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

### weakref.ref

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- weakref.CallableProxyType — INHERITS → __builtin__.object (Runtime class __bases__)
- weakref.KeyedRef — INHERITS → __builtin__.weakref (Runtime class __bases__)
- weakref.ProxyType — INHERITS → __builtin__.object (Runtime class __bases__)
- weakref.ReferenceError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- weakref.ReferenceType — INHERITS → __builtin__.object (Runtime class __bases__)
- weakref.WeakKeyDictionary — DECLARES_METHOD → weakref.WeakKeyDictionary._commit_removals (Runtime class dictionary)
- weakref.WeakKeyDictionary — DECLARES_METHOD → weakref.WeakKeyDictionary.copy (Runtime class dictionary)
- weakref.WeakKeyDictionary — DECLARES_METHOD → weakref.WeakKeyDictionary.get (Runtime class dictionary)
- weakref.WeakKeyDictionary — DECLARES_METHOD → weakref.WeakKeyDictionary.has_key (Runtime class dictionary)
- weakref.WeakKeyDictionary — DECLARES_METHOD → weakref.WeakKeyDictionary.items (Runtime class dictionary)
- weakref.WeakKeyDictionary — DECLARES_METHOD → weakref.WeakKeyDictionary.iteritems (Runtime class dictionary)
- weakref.WeakKeyDictionary — DECLARES_METHOD → weakref.WeakKeyDictionary.iterkeyrefs (Runtime class dictionary)
- weakref.WeakKeyDictionary — DECLARES_METHOD → weakref.WeakKeyDictionary.iterkeys (Runtime class dictionary)
- weakref.WeakKeyDictionary — DECLARES_METHOD → weakref.WeakKeyDictionary.itervalues (Runtime class dictionary)
- weakref.WeakKeyDictionary — DECLARES_METHOD → weakref.WeakKeyDictionary.keyrefs (Runtime class dictionary)
- weakref.WeakKeyDictionary — DECLARES_METHOD → weakref.WeakKeyDictionary.keys (Runtime class dictionary)
- weakref.WeakKeyDictionary — DECLARES_METHOD → weakref.WeakKeyDictionary.pop (Runtime class dictionary)
- weakref.WeakKeyDictionary — DECLARES_METHOD → weakref.WeakKeyDictionary.popitem (Runtime class dictionary)
- weakref.WeakKeyDictionary — DECLARES_METHOD → weakref.WeakKeyDictionary.setdefault (Runtime class dictionary)
- weakref.WeakKeyDictionary — DECLARES_METHOD → weakref.WeakKeyDictionary.update (Runtime class dictionary)
- weakref.WeakKeyDictionary — INHERITS → UserDict.UserDict (Runtime class __bases__)
- weakref.WeakSet — DECLARES_METHOD → weakref.WeakSet._commit_removals (Runtime class dictionary)
- weakref.WeakSet — DECLARES_METHOD → weakref.WeakSet.add (Runtime class dictionary)
- weakref.WeakSet — DECLARES_METHOD → weakref.WeakSet.clear (Runtime class dictionary)
- weakref.WeakSet — DECLARES_METHOD → weakref.WeakSet.copy (Runtime class dictionary)
- weakref.WeakSet — DECLARES_METHOD → weakref.WeakSet.difference (Runtime class dictionary)
- weakref.WeakSet — DECLARES_METHOD → weakref.WeakSet.difference_update (Runtime class dictionary)
- weakref.WeakSet — DECLARES_METHOD → weakref.WeakSet.discard (Runtime class dictionary)
- weakref.WeakSet — DECLARES_METHOD → weakref.WeakSet.intersection (Runtime class dictionary)
- weakref.WeakSet — DECLARES_METHOD → weakref.WeakSet.intersection_update (Runtime class dictionary)
- weakref.WeakSet — DECLARES_METHOD → weakref.WeakSet.isdisjoint (Runtime class dictionary)
- weakref.WeakSet — DECLARES_METHOD → weakref.WeakSet.issubset (Runtime class dictionary)
- weakref.WeakSet — DECLARES_METHOD → weakref.WeakSet.issuperset (Runtime class dictionary)
- weakref.WeakSet — DECLARES_METHOD → weakref.WeakSet.pop (Runtime class dictionary)
- weakref.WeakSet — DECLARES_METHOD → weakref.WeakSet.remove (Runtime class dictionary)
- weakref.WeakSet — DECLARES_METHOD → weakref.WeakSet.symmetric_difference (Runtime class dictionary)
- weakref.WeakSet — DECLARES_METHOD → weakref.WeakSet.symmetric_difference_update (Runtime class dictionary)
- weakref.WeakSet — DECLARES_METHOD → weakref.WeakSet.union (Runtime class dictionary)
- weakref.WeakSet — DECLARES_METHOD → weakref.WeakSet.update (Runtime class dictionary)
- weakref.WeakSet — INHERITS → __builtin__.object (Runtime class __bases__)
- weakref.WeakValueDictionary — DECLARES_METHOD → weakref.WeakValueDictionary._commit_removals (Runtime class dictionary)
- weakref.WeakValueDictionary — DECLARES_METHOD → weakref.WeakValueDictionary.clear (Runtime class dictionary)
- weakref.WeakValueDictionary — DECLARES_METHOD → weakref.WeakValueDictionary.copy (Runtime class dictionary)
- weakref.WeakValueDictionary — DECLARES_METHOD → weakref.WeakValueDictionary.get (Runtime class dictionary)
- weakref.WeakValueDictionary — DECLARES_METHOD → weakref.WeakValueDictionary.has_key (Runtime class dictionary)
- weakref.WeakValueDictionary — DECLARES_METHOD → weakref.WeakValueDictionary.items (Runtime class dictionary)
- weakref.WeakValueDictionary — DECLARES_METHOD → weakref.WeakValueDictionary.iteritems (Runtime class dictionary)
- weakref.WeakValueDictionary — DECLARES_METHOD → weakref.WeakValueDictionary.iterkeys (Runtime class dictionary)
- weakref.WeakValueDictionary — DECLARES_METHOD → weakref.WeakValueDictionary.itervaluerefs (Runtime class dictionary)
- weakref.WeakValueDictionary — DECLARES_METHOD → weakref.WeakValueDictionary.itervalues (Runtime class dictionary)
- weakref.WeakValueDictionary — DECLARES_METHOD → weakref.WeakValueDictionary.pop (Runtime class dictionary)
- weakref.WeakValueDictionary — DECLARES_METHOD → weakref.WeakValueDictionary.popitem (Runtime class dictionary)
- weakref.WeakValueDictionary — DECLARES_METHOD → weakref.WeakValueDictionary.setdefault (Runtime class dictionary)
- weakref.WeakValueDictionary — DECLARES_METHOD → weakref.WeakValueDictionary.update (Runtime class dictionary)
- weakref.WeakValueDictionary — DECLARES_METHOD → weakref.WeakValueDictionary.valuerefs (Runtime class dictionary)
- weakref.WeakValueDictionary — DECLARES_METHOD → weakref.WeakValueDictionary.values (Runtime class dictionary)
- weakref.WeakValueDictionary — INHERITS → UserDict.UserDict (Runtime class __bases__)
- weakref._IterationGuard — INHERITS → __builtin__.object (Runtime class __bases__)
- weakref.ref — INHERITS → __builtin__.object (Runtime class __bases__)
- weakref — IMPORTS → UserDict (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:16Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 60 relationships.
