# destructible_entities runtime API

- Module: destructible_entities
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:10Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### destructible_entities

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "DESTRUCTIBLE_ENTITY_TYPES", 
    "DestructibleEntitiesCache", 
    "DestructibleEntityState", 
    "DestructibleEntityStateComponent", 
    "DestructibleEntityType", 
    "DestructibleMaterialInfo", 
    "EFFECT_MATERIAL_INDEXES_BY_NAMES", 
    "IS_BASEAPP", 
    "IS_BOT", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "IS_WEB", 
    "LOG_DEBUG_DEV", 
    "OrderedDict", 
    "ResMgr", 
    "_readDestructibleEntitiesEffects", 
    "_readMaterials", 
    "_readPointList", 
    "_readState", 
    "_readStateComponent", 
    "_readType", 
    "_xml", 
    "absolute_import", 
    "determineDestructibleEntityTypeID", 
    "g_destructibleEntitiesCache", 
    "init", 
    "material_kinds", 
    "namedtuple"
  ]
}

### destructible_entities.DESTRUCTIBLE_ENTITY_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "EPIC_HEADQUARTER", 
    "EPIC_HEADQUARTER89", 
    "EPIC_HEADQUARTERS"
  ], 
  "bases": []
}

### destructible_entities.DestructibleEntitiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addDestructibleEntityType", 
    "getDestroyEffectList", 
    "getDestructibleEntityType", 
    "getMapActivityList"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### destructible_entities.DestructibleEntitiesCache.addDestructibleEntityType

- Kind: method
- Signature: (self, destructibleEntityType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.DestructibleEntitiesCache"
}

### destructible_entities.DestructibleEntitiesCache.getDestroyEffectList

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.DestructibleEntitiesCache"
}

### destructible_entities.DestructibleEntitiesCache.getDestructibleEntityType

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.DestructibleEntitiesCache"
}

### destructible_entities.DestructibleEntitiesCache.getMapActivityList

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.DestructibleEntitiesCache"
}

### destructible_entities.DestructibleEntityState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addComponent", 
    "setClientProperties"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### destructible_entities.DestructibleEntityState.addComponent

- Kind: method
- Signature: (self, id, stateComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.DestructibleEntityState"
}

### destructible_entities.DestructibleEntityState.setClientProperties

- Kind: method
- Signature: (self, effect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.DestructibleEntityState"
}

### destructible_entities.DestructibleEntityStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "setClientProperties"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### destructible_entities.DestructibleEntityStateComponent.setClientProperties

- Kind: method
- Signature: (self, guiNode, visualModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.DestructibleEntityStateComponent"
}

### destructible_entities.DestructibleEntityType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addState", 
    "maxNumStateComponents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### destructible_entities.DestructibleEntityType.addState

- Kind: method
- Signature: (self, name, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.DestructibleEntityType"
}

### destructible_entities.DestructibleEntityType.maxNumStateComponents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleEntityType"
}

### destructible_entities.DestructibleMaterialInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DestructibleMaterialInfo(kind, armor, effectMaterialIdx, extra, vehicleDamageFactor, useHitAngle, mayRicochet, collideOnceOnly, checkCaliberForRicochet, checkCaliberForHitAngleNorm)

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "armor", 
    "checkCaliberForHitAngleNorm", 
    "checkCaliberForRicochet", 
    "collideOnceOnly", 
    "effectMaterialIdx", 
    "extra", 
    "kind", 
    "mayRicochet", 
    "useHitAngle", 
    "vehicleDamageFactor"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### destructible_entities.DestructibleMaterialInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

### destructible_entities.DestructibleMaterialInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DestructibleMaterialInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

### destructible_entities.DestructibleMaterialInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DestructibleMaterialInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

### destructible_entities.DestructibleMaterialInfo.armor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

### destructible_entities.DestructibleMaterialInfo.checkCaliberForHitAngleNorm

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

### destructible_entities.DestructibleMaterialInfo.checkCaliberForRicochet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

### destructible_entities.DestructibleMaterialInfo.collideOnceOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

### destructible_entities.DestructibleMaterialInfo.effectMaterialIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

### destructible_entities.DestructibleMaterialInfo.extra

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

### destructible_entities.DestructibleMaterialInfo.kind

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

### destructible_entities.DestructibleMaterialInfo.mayRicochet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

### destructible_entities.DestructibleMaterialInfo.useHitAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

### destructible_entities.DestructibleMaterialInfo.vehicleDamageFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

### destructible_entities.IS_BASEAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### destructible_entities.IS_BOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### destructible_entities.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### destructible_entities.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### destructible_entities.IS_WEB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### destructible_entities.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### destructible_entities.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### destructible_entities.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities._readDestructibleEntitiesEffects

- Kind: function
- Signature: (filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### destructible_entities._readMaterials

- Kind: function
- Signature: (parentXmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### destructible_entities._readPointList

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### destructible_entities._readState

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### destructible_entities._readStateComponent

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### destructible_entities._readType

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### destructible_entities.determineDestructibleEntityTypeID

- Kind: function
- Signature: (validVehicleLevels, defaultTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### destructible_entities.g_destructibleEntitiesCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "mapActivityLists", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "destructibleEntityTypes", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "materials", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "destroyEffectLists", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "destructible_entities.DestructibleEntitiesCache"
}

### destructible_entities.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### destructible_entities.namedtuple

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

- destructible_entities.DestructibleEntitiesCache — DECLARES_METHOD → destructible_entities.DestructibleEntitiesCache.addDestructibleEntityType (Runtime class dictionary)
- destructible_entities.DestructibleEntitiesCache — DECLARES_METHOD → destructible_entities.DestructibleEntitiesCache.getDestroyEffectList (Runtime class dictionary)
- destructible_entities.DestructibleEntitiesCache — DECLARES_METHOD → destructible_entities.DestructibleEntitiesCache.getDestructibleEntityType (Runtime class dictionary)
- destructible_entities.DestructibleEntitiesCache — DECLARES_METHOD → destructible_entities.DestructibleEntitiesCache.getMapActivityList (Runtime class dictionary)
- destructible_entities.DestructibleEntitiesCache — INHERITS → __builtin__.object (Runtime class __bases__)
- destructible_entities.DestructibleEntityStateComponent — DECLARES_METHOD → destructible_entities.DestructibleEntityStateComponent.setClientProperties (Runtime class dictionary)
- destructible_entities.DestructibleEntityStateComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- destructible_entities.DestructibleEntityState — DECLARES_METHOD → destructible_entities.DestructibleEntityState.addComponent (Runtime class dictionary)
- destructible_entities.DestructibleEntityState — DECLARES_METHOD → destructible_entities.DestructibleEntityState.setClientProperties (Runtime class dictionary)
- destructible_entities.DestructibleEntityState — INHERITS → __builtin__.object (Runtime class __bases__)
- destructible_entities.DestructibleEntityType — DECLARES_METHOD → destructible_entities.DestructibleEntityType.addState (Runtime class dictionary)
- destructible_entities.DestructibleEntityType — DECLARES_PROPERTY → destructible_entities.DestructibleEntityType.maxNumStateComponents (Runtime property descriptor)
- destructible_entities.DestructibleEntityType — INHERITS → __builtin__.object (Runtime class __bases__)
- destructible_entities.DestructibleMaterialInfo — DECLARES_METHOD → destructible_entities.DestructibleMaterialInfo._asdict (Runtime class dictionary)
- destructible_entities.DestructibleMaterialInfo — DECLARES_METHOD → destructible_entities.DestructibleMaterialInfo._make (Runtime class dictionary)
- destructible_entities.DestructibleMaterialInfo — DECLARES_METHOD → destructible_entities.DestructibleMaterialInfo._replace (Runtime class dictionary)
- destructible_entities.DestructibleMaterialInfo — DECLARES_PROPERTY → destructible_entities.DestructibleMaterialInfo.armor (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo — DECLARES_PROPERTY → destructible_entities.DestructibleMaterialInfo.checkCaliberForHitAngleNorm (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo — DECLARES_PROPERTY → destructible_entities.DestructibleMaterialInfo.checkCaliberForRicochet (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo — DECLARES_PROPERTY → destructible_entities.DestructibleMaterialInfo.collideOnceOnly (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo — DECLARES_PROPERTY → destructible_entities.DestructibleMaterialInfo.effectMaterialIdx (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo — DECLARES_PROPERTY → destructible_entities.DestructibleMaterialInfo.extra (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo — DECLARES_PROPERTY → destructible_entities.DestructibleMaterialInfo.kind (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo — DECLARES_PROPERTY → destructible_entities.DestructibleMaterialInfo.mayRicochet (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo — DECLARES_PROPERTY → destructible_entities.DestructibleMaterialInfo.useHitAngle (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo — DECLARES_PROPERTY → destructible_entities.DestructibleMaterialInfo.vehicleDamageFactor (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- destructible_entities.OrderedDict — DECLARES_METHOD → destructible_entities.OrderedDict.clear (Runtime class dictionary)
- destructible_entities.OrderedDict — DECLARES_METHOD → destructible_entities.OrderedDict.copy (Runtime class dictionary)
- destructible_entities.OrderedDict — DECLARES_METHOD → destructible_entities.OrderedDict.fromkeys (Runtime class dictionary)
- destructible_entities.OrderedDict — DECLARES_METHOD → destructible_entities.OrderedDict.items (Runtime class dictionary)
- destructible_entities.OrderedDict — DECLARES_METHOD → destructible_entities.OrderedDict.iteritems (Runtime class dictionary)
- destructible_entities.OrderedDict — DECLARES_METHOD → destructible_entities.OrderedDict.iterkeys (Runtime class dictionary)
- destructible_entities.OrderedDict — DECLARES_METHOD → destructible_entities.OrderedDict.itervalues (Runtime class dictionary)
- destructible_entities.OrderedDict — DECLARES_METHOD → destructible_entities.OrderedDict.keys (Runtime class dictionary)
- destructible_entities.OrderedDict — DECLARES_METHOD → destructible_entities.OrderedDict.move_to_end (Runtime class dictionary)
- destructible_entities.OrderedDict — DECLARES_METHOD → destructible_entities.OrderedDict.pop (Runtime class dictionary)
- destructible_entities.OrderedDict — DECLARES_METHOD → destructible_entities.OrderedDict.popitem (Runtime class dictionary)
- destructible_entities.OrderedDict — DECLARES_METHOD → destructible_entities.OrderedDict.setdefault (Runtime class dictionary)
- destructible_entities.OrderedDict — DECLARES_METHOD → destructible_entities.OrderedDict.update (Runtime class dictionary)
- destructible_entities.OrderedDict — DECLARES_METHOD → destructible_entities.OrderedDict.values (Runtime class dictionary)
- destructible_entities.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- destructible_entities.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- destructible_entities — EXPOSES_RUNTIME_INSTANCE → destructible_entities.DestructibleEntitiesCache (Instance found in module global namespace)
- destructible_entities — IMPORTS → ResMgr (Runtime module namespace reference)
- destructible_entities — IMPORTS → items._xml (Runtime module namespace reference)
- destructible_entities — IMPORTS → material_kinds (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:10Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 47 relationships.
