# weakref runtime API

- Module: weakref
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:36:49Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### weakref

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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
  "attribute_count": 68, 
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
  "attribute_count": 6, 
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
  "attribute_count": 68, 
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
  "attribute_count": 3, 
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
  "attribute_count": 12, 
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
  "attribute_count": 26, 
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
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.has_key

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.iterkeyrefs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.keyrefs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.pop

- Kind: method
- Signature: (self, key, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.popitem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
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
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.add

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.difference

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.difference_update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.discard

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.intersection

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.intersection_update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.isdisjoint

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.issubset

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.issuperset

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.pop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.remove

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.symmetric_difference

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.symmetric_difference_update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.union

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakValueDictionary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.has_key

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.itervaluerefs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.pop

- Kind: method
- Signature: (self, key, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.popitem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.update

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.valuerefs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref._IterationGuard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "callable": true
}

### weakref.getweakrefcount

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getweakrefcount(object) -- return the number of weak references
to 'object'.

Attributes JSON:
{
  "callable": true
}

### weakref.getweakrefs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getweakrefs(object) -- return a list of all weak reference objects
that point to 'object'.

Attributes JSON:
{
  "callable": true
}

### weakref.proxy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

proxy(object[, callback]) -- create a proxy object that weakly
references 'object'.  'callback', if given, is called with a
reference to the proxy when 'object' is about to be finalized.

Attributes JSON:
{
  "callable": true
}

### weakref.ref

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

- 2026-12-12T22:36:49Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 60 relationships.
