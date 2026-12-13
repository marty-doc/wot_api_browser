# persistent_data_cache_common.data_providers runtime API

- Module: persistent_data_cache_common.data_providers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:14Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### persistent_data_cache_common.data_providers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "PDProvider", 
    "SoftException", 
    "absolute_import", 
    "getLogger", 
    "typing"
  ]
}

### persistent_data_cache_common.data_providers.PDProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_data", 
    "_factory", 
    "_logger", 
    "_name", 
    "_serializer", 
    "create", 
    "deserialize", 
    "destroy", 
    "get", 
    "getSerializerClass", 
    "isDataCreated", 
    "name", 
    "serialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.data_providers.PDProvider.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.data_providers.PDProvider"
}

### persistent_data_cache_common.data_providers.PDProvider.deserialize

- Kind: method
- Signature: (self, serializedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.data_providers.PDProvider"
}

### persistent_data_cache_common.data_providers.PDProvider.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.data_providers.PDProvider"
}

### persistent_data_cache_common.data_providers.PDProvider.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.data_providers.PDProvider"
}

### persistent_data_cache_common.data_providers.PDProvider.getSerializerClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.data_providers.PDProvider"
}

### persistent_data_cache_common.data_providers.PDProvider.isDataCreated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "persistent_data_cache_common.data_providers.PDProvider"
}

### persistent_data_cache_common.data_providers.PDProvider.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "persistent_data_cache_common.data_providers.PDProvider"
}

### persistent_data_cache_common.data_providers.PDProvider.serialize

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.data_providers.PDProvider"
}

### persistent_data_cache_common.data_providers.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### persistent_data_cache_common.data_providers.getLogger

- Kind: function
- Signature: (*names)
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

- persistent_data_cache_common.data_providers.PDProvider — DECLARES_METHOD → persistent_data_cache_common.data_providers.PDProvider.create (Runtime class dictionary)
- persistent_data_cache_common.data_providers.PDProvider — DECLARES_METHOD → persistent_data_cache_common.data_providers.PDProvider.deserialize (Runtime class dictionary)
- persistent_data_cache_common.data_providers.PDProvider — DECLARES_METHOD → persistent_data_cache_common.data_providers.PDProvider.destroy (Runtime class dictionary)
- persistent_data_cache_common.data_providers.PDProvider — DECLARES_METHOD → persistent_data_cache_common.data_providers.PDProvider.get (Runtime class dictionary)
- persistent_data_cache_common.data_providers.PDProvider — DECLARES_METHOD → persistent_data_cache_common.data_providers.PDProvider.getSerializerClass (Runtime class dictionary)
- persistent_data_cache_common.data_providers.PDProvider — DECLARES_METHOD → persistent_data_cache_common.data_providers.PDProvider.serialize (Runtime class dictionary)
- persistent_data_cache_common.data_providers.PDProvider — DECLARES_PROPERTY → persistent_data_cache_common.data_providers.PDProvider.isDataCreated (Runtime property descriptor)
- persistent_data_cache_common.data_providers.PDProvider — DECLARES_PROPERTY → persistent_data_cache_common.data_providers.PDProvider.name (Runtime property descriptor)
- persistent_data_cache_common.data_providers.PDProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.data_providers.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- persistent_data_cache_common.data_providers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:14Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
