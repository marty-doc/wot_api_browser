# EntitySync runtime API

- Module: EntitySync
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:30Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### EntitySync

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseEntityEventData", 
    "EntityGOSync"
  ]
}

### EntitySync.BaseEntityEventData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "entityGameObject", 
    "entityID"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### EntitySync.BaseEntityEventData.entityGameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "EntitySync.BaseEntityEventData"
}

### EntitySync.BaseEntityEventData.entityID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "EntitySync.BaseEntityEventData"
}

### EntitySync.EntityGOSync

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "entity"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### EntitySync.EntityGOSync.entity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntitySync.EntityGOSync"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- EntitySync.BaseEntityEventData — DECLARES_PROPERTY → EntitySync.BaseEntityEventData.entityGameObject (Runtime property descriptor)
- EntitySync.BaseEntityEventData — DECLARES_PROPERTY → EntitySync.BaseEntityEventData.entityID (Runtime property descriptor)
- EntitySync.BaseEntityEventData — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- EntitySync.EntityGOSync — DECLARES_PROPERTY → EntitySync.EntityGOSync.entity (Runtime property descriptor)
- EntitySync.EntityGOSync — INHERITS → CGF.IComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:30Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
