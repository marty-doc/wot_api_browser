# frameworks.wulf.py_object_binder runtime API

- Module: frameworks.wulf.py_object_binder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:18Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### frameworks.wulf.py_object_binder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "PyObjectEntity", 
    "getObject", 
    "getProxy"
  ]
}

### frameworks.wulf.py_object_binder.PyObjectEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_PyObjectEntity__cppObject", 
    "_bind", 
    "_unbind", 
    "bind", 
    "isBound", 
    "proxy", 
    "unbind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks.wulf.py_object_binder.PyObjectEntity._bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_binder.PyObjectEntity"
}

### frameworks.wulf.py_object_binder.PyObjectEntity._unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_binder.PyObjectEntity"
}

### frameworks.wulf.py_object_binder.PyObjectEntity.bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_binder.PyObjectEntity"
}

### frameworks.wulf.py_object_binder.PyObjectEntity.isBound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_binder.PyObjectEntity"
}

### frameworks.wulf.py_object_binder.PyObjectEntity.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_binder.PyObjectEntity"
}

### frameworks.wulf.py_object_binder.PyObjectEntity.unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.py_object_binder.PyObjectEntity"
}

### frameworks.wulf.py_object_binder.getObject

- Kind: function
- Signature: (proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frameworks.wulf.py_object_binder.getProxy

- Kind: function
- Signature: (object_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frameworks.wulf.py_object_binder.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.py_object_binder.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.py_object_binder.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.py_object_binder.PyObjectEntity._unbind (Runtime class dictionary)
- frameworks.wulf.py_object_binder.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.py_object_binder.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.py_object_binder.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.py_object_binder.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.py_object_binder.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.py_object_binder.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.py_object_binder.PyObjectEntity — DECLARES_PROPERTY → frameworks.wulf.py_object_binder.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.py_object_binder.PyObjectEntity — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:31Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 7 relationships.
