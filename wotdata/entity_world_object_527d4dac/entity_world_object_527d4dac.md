# entity_world_object runtime API

- Module: entity_world_object
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:08Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### entity_world_object

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "EntityWorldObject", 
    "absolute_import"
  ]
}

### entity_world_object.EntityWorldObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_loadWorldObject", 
    "_registerWorldObject", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### entity_world_object.EntityWorldObject._loadWorldObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "entity_world_object.EntityWorldObject"
}

### entity_world_object.EntityWorldObject._registerWorldObject

- Kind: method
- Signature: (self, worldObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "entity_world_object.EntityWorldObject"
}

### entity_world_object.EntityWorldObject.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "entity_world_object.EntityWorldObject"
}

### entity_world_object.EntityWorldObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "entity_world_object.EntityWorldObject"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- entity_world_object.EntityWorldObject — DECLARES_METHOD → entity_world_object.EntityWorldObject._loadWorldObject (Runtime class dictionary)
- entity_world_object.EntityWorldObject — DECLARES_METHOD → entity_world_object.EntityWorldObject._registerWorldObject (Runtime class dictionary)
- entity_world_object.EntityWorldObject — DECLARES_METHOD → entity_world_object.EntityWorldObject.onEnterWorld (Runtime class dictionary)
- entity_world_object.EntityWorldObject — DECLARES_METHOD → entity_world_object.EntityWorldObject.onLeaveWorld (Runtime class dictionary)
- entity_world_object.EntityWorldObject — INHERITS → BigWorld.Entity (Runtime class __bases__)
- entity_world_object — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:22Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.
