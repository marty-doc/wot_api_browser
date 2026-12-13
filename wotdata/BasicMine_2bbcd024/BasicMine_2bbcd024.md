# BasicMine runtime API

- Module: BasicMine
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:42Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### BasicMine

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BasicMine", 
    "EntityWorldObject", 
    "absolute_import", 
    "loadMines"
  ]
}

### BasicMine.BasicMine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_loadWorldObject", 
    "_registerWorldObject", 
    "set_isActivated", 
    "set_isDetonated", 
    "set_isMarkerEnabled"
  ], 
  "bases": [
    "entity_world_object.EntityWorldObject"
  ]
}

### BasicMine.BasicMine._loadWorldObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BasicMine.BasicMine"
}

### BasicMine.BasicMine._registerWorldObject

- Kind: method
- Signature: (self, worldObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BasicMine.BasicMine"
}

### BasicMine.BasicMine.set_isActivated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BasicMine.BasicMine"
}

### BasicMine.BasicMine.set_isDetonated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BasicMine.BasicMine"
}

### BasicMine.BasicMine.set_isMarkerEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BasicMine.BasicMine"
}

### BasicMine.EntityWorldObject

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

### BasicMine.EntityWorldObject._loadWorldObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BasicMine.EntityWorldObject"
}

### BasicMine.EntityWorldObject._registerWorldObject

- Kind: method
- Signature: (self, worldObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BasicMine.EntityWorldObject"
}

### BasicMine.EntityWorldObject.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BasicMine.EntityWorldObject"
}

### BasicMine.EntityWorldObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BasicMine.EntityWorldObject"
}

### BasicMine.loadMines

- Kind: function
- Signature: (*args, **kwargs)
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

- BasicMine.BasicMine — DECLARES_METHOD → BasicMine.BasicMine._loadWorldObject (Runtime class dictionary)
- BasicMine.BasicMine — DECLARES_METHOD → BasicMine.BasicMine._registerWorldObject (Runtime class dictionary)
- BasicMine.BasicMine — DECLARES_METHOD → BasicMine.BasicMine.set_isActivated (Runtime class dictionary)
- BasicMine.BasicMine — DECLARES_METHOD → BasicMine.BasicMine.set_isDetonated (Runtime class dictionary)
- BasicMine.BasicMine — DECLARES_METHOD → BasicMine.BasicMine.set_isMarkerEnabled (Runtime class dictionary)
- BasicMine.BasicMine — INHERITS → entity_world_object.EntityWorldObject (Runtime class __bases__)
- BasicMine.EntityWorldObject — DECLARES_METHOD → BasicMine.EntityWorldObject._loadWorldObject (Runtime class dictionary)
- BasicMine.EntityWorldObject — DECLARES_METHOD → BasicMine.EntityWorldObject._registerWorldObject (Runtime class dictionary)
- BasicMine.EntityWorldObject — DECLARES_METHOD → BasicMine.EntityWorldObject.onEnterWorld (Runtime class dictionary)
- BasicMine.EntityWorldObject — DECLARES_METHOD → BasicMine.EntityWorldObject.onLeaveWorld (Runtime class dictionary)
- BasicMine.EntityWorldObject — INHERITS → BigWorld.Entity (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:42Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 11 relationships.
