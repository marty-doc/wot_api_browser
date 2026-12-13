# NetworkEntity runtime API

- Module: NetworkEntity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:41Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### NetworkEntity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "LOG_DEBUG_DEV", 
    "NetworkEntity", 
    "absolute_import"
  ]
}

### NetworkEntity.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### NetworkEntity.NetworkEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_NetworkEntity__processAddComponent", 
    "_NetworkEntity__processRemoveComponent", 
    "gameObject", 
    "ignoreEntityGOSync", 
    "isConnected", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### NetworkEntity.NetworkEntity._NetworkEntity__processAddComponent

- Kind: method
- Signature: (go, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkEntity.NetworkEntity"
}

### NetworkEntity.NetworkEntity._NetworkEntity__processRemoveComponent

- Kind: method
- Signature: (go, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkEntity.NetworkEntity"
}

### NetworkEntity.NetworkEntity.gameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "NetworkEntity.NetworkEntity"
}

### NetworkEntity.NetworkEntity.isConnected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "NetworkEntity.NetworkEntity"
}

### NetworkEntity.NetworkEntity.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkEntity.NetworkEntity"
}

### NetworkEntity.NetworkEntity.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkEntity.NetworkEntity"
}

### NetworkEntity.NetworkEntity.onEnterWorld

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkEntity.NetworkEntity"
}

### NetworkEntity.NetworkEntity.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkEntity.NetworkEntity"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- NetworkEntity.NetworkEntity — DECLARES_METHOD → NetworkEntity.NetworkEntity._NetworkEntity__processAddComponent (Runtime class dictionary)
- NetworkEntity.NetworkEntity — DECLARES_METHOD → NetworkEntity.NetworkEntity._NetworkEntity__processRemoveComponent (Runtime class dictionary)
- NetworkEntity.NetworkEntity — DECLARES_METHOD → NetworkEntity.NetworkEntity.onDynamicComponentCreated (Runtime class dictionary)
- NetworkEntity.NetworkEntity — DECLARES_METHOD → NetworkEntity.NetworkEntity.onDynamicComponentDestroyed (Runtime class dictionary)
- NetworkEntity.NetworkEntity — DECLARES_METHOD → NetworkEntity.NetworkEntity.onEnterWorld (Runtime class dictionary)
- NetworkEntity.NetworkEntity — DECLARES_METHOD → NetworkEntity.NetworkEntity.onLeaveWorld (Runtime class dictionary)
- NetworkEntity.NetworkEntity — DECLARES_PROPERTY → NetworkEntity.NetworkEntity.gameObject (Runtime property descriptor)
- NetworkEntity.NetworkEntity — DECLARES_PROPERTY → NetworkEntity.NetworkEntity.isConnected (Runtime property descriptor)
- NetworkEntity.NetworkEntity — INHERITS → BigWorld.Entity (Runtime class __bases__)
- NetworkEntity — IMPORTS → BigWorld (Runtime module namespace reference)
- NetworkEntity — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:41Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
