# _weakref runtime API

- Module: _weakref
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:55Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### _weakref

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Weak-reference support module.

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CallableProxyType", 
    "ProxyType", 
    "ReferenceType", 
    "_remove_dead_weakref", 
    "getweakrefcount", 
    "getweakrefs", 
    "proxy", 
    "ref"
  ]
}

### _weakref.CallableProxyType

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

### _weakref.ProxyType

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

### _weakref.ReferenceType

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

### _weakref._remove_dead_weakref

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

### _weakref.getweakrefcount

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

### _weakref.getweakrefs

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

### _weakref.proxy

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

### _weakref.ref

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

- _weakref.CallableProxyType — INHERITS → __builtin__.object (Runtime class __bases__)
- _weakref.ProxyType — INHERITS → __builtin__.object (Runtime class __bases__)
- _weakref.ReferenceType — INHERITS → __builtin__.object (Runtime class __bases__)
- _weakref.ref — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:55Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 4 relationships.
