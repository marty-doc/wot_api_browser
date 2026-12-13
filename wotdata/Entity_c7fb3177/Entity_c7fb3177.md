# Entity runtime API

- Module: Entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:08Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### Entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "PropertyOwner", 
    "PyArrayDataInstance", 
    "PyDeferredResponse", 
    "PyFixedDictDataInstance", 
    "PyMemberDescription"
  ]
}

### Entity.PropertyOwner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Entity.PyArrayDataInstance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "append", 
    "asList", 
    "count", 
    "equals_seq", 
    "extend", 
    "index", 
    "insert", 
    "pop", 
    "remove", 
    "strictSize"
  ], 
  "bases": [
    "Entity.PropertyOwner"
  ]
}

### Entity.PyArrayDataInstance.append

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

append(self: Entity.PyArrayDataInstance, arg0: BW::ScriptObject) -> bool


Attributes JSON:
{
  "owner_class": "Entity.PyArrayDataInstance"
}

### Entity.PyArrayDataInstance.asList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

asList(self: Entity.PyArrayDataInstance) -> BW::ScriptList


Attributes JSON:
{
  "owner_class": "Entity.PyArrayDataInstance"
}

### Entity.PyArrayDataInstance.count

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

count(self: Entity.PyArrayDataInstance, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "Entity.PyArrayDataInstance"
}

### Entity.PyArrayDataInstance.equals_seq

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

equals_seq(self: Entity.PyArrayDataInstance, arg0: BW::ScriptObject) -> bool


Attributes JSON:
{
  "owner_class": "Entity.PyArrayDataInstance"
}

### Entity.PyArrayDataInstance.extend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

extend(self: Entity.PyArrayDataInstance, arg0: BW::ScriptObject) -> bool


Attributes JSON:
{
  "owner_class": "Entity.PyArrayDataInstance"
}

### Entity.PyArrayDataInstance.index

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

index(self: Entity.PyArrayDataInstance, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "Entity.PyArrayDataInstance"
}

### Entity.PyArrayDataInstance.insert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insert(self: Entity.PyArrayDataInstance, arg0: int, arg1: BW::ScriptObject) -> bool


Attributes JSON:
{
  "owner_class": "Entity.PyArrayDataInstance"
}

### Entity.PyArrayDataInstance.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pop(self: Entity.PyArrayDataInstance, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "Entity.PyArrayDataInstance"
}

### Entity.PyArrayDataInstance.remove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

remove(self: Entity.PyArrayDataInstance, arg0: BW::ScriptObject) -> bool


Attributes JSON:
{
  "owner_class": "Entity.PyArrayDataInstance"
}

### Entity.PyArrayDataInstance.strictSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Entity.PyArrayDataInstance"
}

### Entity.PyDeferredResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "callback", 
    "errback"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Entity.PyDeferredResponse.callback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

callback(self: Entity.PyDeferredResponse, arg0: BW::ScriptTuple) -> None


Attributes JSON:
{
  "owner_class": "Entity.PyDeferredResponse"
}

### Entity.PyDeferredResponse.errback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

errback(self: Entity.PyDeferredResponse, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "Entity.PyDeferredResponse"
}

### Entity.PyFixedDictDataInstance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "getFieldNameForIndex", 
    "has_key", 
    "items", 
    "keys", 
    "values"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Entity.PyFixedDictDataInstance.getFieldNameForIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getFieldNameForIndex(self: Entity.PyFixedDictDataInstance, arg0: int) -> unicode


Attributes JSON:
{
  "owner_class": "Entity.PyFixedDictDataInstance"
}

### Entity.PyFixedDictDataInstance.has_key

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

has_key(self: Entity.PyFixedDictDataInstance, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "Entity.PyFixedDictDataInstance"
}

### Entity.PyFixedDictDataInstance.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

items(self: Entity.PyFixedDictDataInstance) -> object


Attributes JSON:
{
  "owner_class": "Entity.PyFixedDictDataInstance"
}

### Entity.PyFixedDictDataInstance.keys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

keys(self: Entity.PyFixedDictDataInstance) -> object


Attributes JSON:
{
  "owner_class": "Entity.PyFixedDictDataInstance"
}

### Entity.PyFixedDictDataInstance.values

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

values(self: Entity.PyFixedDictDataInstance) -> object


Attributes JSON:
{
  "owner_class": "Entity.PyFixedDictDataInstance"
}

### Entity.PyMemberDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Entity.PyMemberDescription.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Entity.PyMemberDescription"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Entity.PropertyOwner — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Entity.PyArrayDataInstance — DECLARES_METHOD → Entity.PyArrayDataInstance.append (Runtime class dictionary)
- Entity.PyArrayDataInstance — DECLARES_METHOD → Entity.PyArrayDataInstance.asList (Runtime class dictionary)
- Entity.PyArrayDataInstance — DECLARES_METHOD → Entity.PyArrayDataInstance.count (Runtime class dictionary)
- Entity.PyArrayDataInstance — DECLARES_METHOD → Entity.PyArrayDataInstance.equals_seq (Runtime class dictionary)
- Entity.PyArrayDataInstance — DECLARES_METHOD → Entity.PyArrayDataInstance.extend (Runtime class dictionary)
- Entity.PyArrayDataInstance — DECLARES_METHOD → Entity.PyArrayDataInstance.index (Runtime class dictionary)
- Entity.PyArrayDataInstance — DECLARES_METHOD → Entity.PyArrayDataInstance.insert (Runtime class dictionary)
- Entity.PyArrayDataInstance — DECLARES_METHOD → Entity.PyArrayDataInstance.pop (Runtime class dictionary)
- Entity.PyArrayDataInstance — DECLARES_METHOD → Entity.PyArrayDataInstance.remove (Runtime class dictionary)
- Entity.PyArrayDataInstance — DECLARES_PROPERTY → Entity.PyArrayDataInstance.strictSize (Runtime property descriptor)
- Entity.PyArrayDataInstance — INHERITS → Entity.PropertyOwner (Runtime class __bases__)
- Entity.PyDeferredResponse — DECLARES_METHOD → Entity.PyDeferredResponse.callback (Runtime class dictionary)
- Entity.PyDeferredResponse — DECLARES_METHOD → Entity.PyDeferredResponse.errback (Runtime class dictionary)
- Entity.PyDeferredResponse — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Entity.PyFixedDictDataInstance — DECLARES_METHOD → Entity.PyFixedDictDataInstance.getFieldNameForIndex (Runtime class dictionary)
- Entity.PyFixedDictDataInstance — DECLARES_METHOD → Entity.PyFixedDictDataInstance.has_key (Runtime class dictionary)
- Entity.PyFixedDictDataInstance — DECLARES_METHOD → Entity.PyFixedDictDataInstance.items (Runtime class dictionary)
- Entity.PyFixedDictDataInstance — DECLARES_METHOD → Entity.PyFixedDictDataInstance.keys (Runtime class dictionary)
- Entity.PyFixedDictDataInstance — DECLARES_METHOD → Entity.PyFixedDictDataInstance.values (Runtime class dictionary)
- Entity.PyFixedDictDataInstance — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Entity.PyMemberDescription — DECLARES_PROPERTY → Entity.PyMemberDescription.name (Runtime property descriptor)
- Entity.PyMemberDescription — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:21Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 23 relationships.
