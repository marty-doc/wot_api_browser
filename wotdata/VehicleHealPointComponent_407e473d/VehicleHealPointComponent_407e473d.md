# VehicleHealPointComponent runtime API

- Module: VehicleHealPointComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:33Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### VehicleHealPointComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleRoyaleEquipments", 
    "BigWorld", 
    "EventsSubscriber", 
    "HealPointInfo", 
    "IBattleDynamicObjectsCache", 
    "VehicleHealPointComponent", 
    "absolute_import", 
    "dependency", 
    "namedtuple"
  ]
}

### VehicleHealPointComponent.BattleRoyaleEquipments

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AFTER_BURNING", 
    "ARCADE_SMOKE", 
    "BERSERKER", 
    "BOMBER", 
    "CLING_BRANDER", 
    "CORRODING_SHOT", 
    "FIRE_CIRCLE", 
    "HEAL_POINT", 
    "KAMIKAZE", 
    "LARGE_REPAIRKIT", 
    "MINE_FIELD", 
    "REGENERATION_KIT", 
    "REPAIR_POINT", 
    "SELF_BUFF", 
    "SHOT_PASSION", 
    "SMOKE", 
    "SMOKE_WITH_DAMAGE", 
    "THUNDER_STRIKE", 
    "TRAP_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleHealPointComponent.EventsSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleHealPointComponent.EventsSubscriber.addCallbackOnUnsubscribe

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.EventsSubscriber"
}

### VehicleHealPointComponent.EventsSubscriber.subscribeToContextEvent

- Kind: method
- Signature: (self, event, delegate, *contextIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.EventsSubscriber"
}

### VehicleHealPointComponent.EventsSubscriber.subscribeToEvent

- Kind: method
- Signature: (self, event, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.EventsSubscriber"
}

### VehicleHealPointComponent.EventsSubscriber.unsubscribeFromAllEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.EventsSubscriber"
}

### VehicleHealPointComponent.HealPointInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

HealPointInfo(endTime,)

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "endTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VehicleHealPointComponent.HealPointInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.HealPointInfo"
}

### VehicleHealPointComponent.HealPointInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new HealPointInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.HealPointInfo"
}

### VehicleHealPointComponent.HealPointInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new HealPointInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.HealPointInfo"
}

### VehicleHealPointComponent.HealPointInfo.endTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleHealPointComponent.HealPointInfo"
}

### VehicleHealPointComponent.IBattleDynamicObjectsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleHealPointComponent.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.IBattleDynamicObjectsCache"
}

### VehicleHealPointComponent.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.IBattleDynamicObjectsCache"
}

### VehicleHealPointComponent.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.IBattleDynamicObjectsCache"
}

### VehicleHealPointComponent.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.IBattleDynamicObjectsCache"
}

### VehicleHealPointComponent.VehicleHealPointComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_VehicleHealPointComponent__EQUIPMENT_NAME", 
    "_VehicleHealPointComponent__dynamicObjectsCache", 
    "_VehicleHealPointComponent__getEffectSettings", 
    "_VehicleHealPointComponent__onUpdateObservedVehicleData", 
    "_VehicleHealPointComponent__onUpdated", 
    "_VehicleHealPointComponent__onVehicleUpgradeFinished", 
    "onDestroy", 
    "onLeaveWorld", 
    "set_endTime"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### VehicleHealPointComponent.VehicleHealPointComponent._VehicleHealPointComponent__getEffectSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.VehicleHealPointComponent"
}

### VehicleHealPointComponent.VehicleHealPointComponent._VehicleHealPointComponent__onUpdateObservedVehicleData

- Kind: method
- Signature: (self, vehicleID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.VehicleHealPointComponent"
}

### VehicleHealPointComponent.VehicleHealPointComponent._VehicleHealPointComponent__onUpdated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.VehicleHealPointComponent"
}

### VehicleHealPointComponent.VehicleHealPointComponent._VehicleHealPointComponent__onVehicleUpgradeFinished

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.VehicleHealPointComponent"
}

### VehicleHealPointComponent.VehicleHealPointComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.VehicleHealPointComponent"
}

### VehicleHealPointComponent.VehicleHealPointComponent.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.VehicleHealPointComponent"
}

### VehicleHealPointComponent.VehicleHealPointComponent.set_endTime

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.VehicleHealPointComponent"
}

### VehicleHealPointComponent.namedtuple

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

- VehicleHealPointComponent.BattleRoyaleEquipments — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleHealPointComponent.EventsSubscriber — DECLARES_METHOD → VehicleHealPointComponent.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- VehicleHealPointComponent.EventsSubscriber — DECLARES_METHOD → VehicleHealPointComponent.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- VehicleHealPointComponent.EventsSubscriber — DECLARES_METHOD → VehicleHealPointComponent.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- VehicleHealPointComponent.EventsSubscriber — DECLARES_METHOD → VehicleHealPointComponent.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)
- VehicleHealPointComponent.EventsSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleHealPointComponent.HealPointInfo — DECLARES_METHOD → VehicleHealPointComponent.HealPointInfo._asdict (Runtime class dictionary)
- VehicleHealPointComponent.HealPointInfo — DECLARES_METHOD → VehicleHealPointComponent.HealPointInfo._make (Runtime class dictionary)
- VehicleHealPointComponent.HealPointInfo — DECLARES_METHOD → VehicleHealPointComponent.HealPointInfo._replace (Runtime class dictionary)
- VehicleHealPointComponent.HealPointInfo — DECLARES_PROPERTY → VehicleHealPointComponent.HealPointInfo.endTime (Runtime property descriptor)
- VehicleHealPointComponent.HealPointInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- VehicleHealPointComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → VehicleHealPointComponent.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- VehicleHealPointComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → VehicleHealPointComponent.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- VehicleHealPointComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → VehicleHealPointComponent.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- VehicleHealPointComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → VehicleHealPointComponent.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- VehicleHealPointComponent.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleHealPointComponent.VehicleHealPointComponent — DECLARES_METHOD → VehicleHealPointComponent.VehicleHealPointComponent._VehicleHealPointComponent__getEffectSettings (Runtime class dictionary)
- VehicleHealPointComponent.VehicleHealPointComponent — DECLARES_METHOD → VehicleHealPointComponent.VehicleHealPointComponent._VehicleHealPointComponent__onUpdateObservedVehicleData (Runtime class dictionary)
- VehicleHealPointComponent.VehicleHealPointComponent — DECLARES_METHOD → VehicleHealPointComponent.VehicleHealPointComponent._VehicleHealPointComponent__onUpdated (Runtime class dictionary)
- VehicleHealPointComponent.VehicleHealPointComponent — DECLARES_METHOD → VehicleHealPointComponent.VehicleHealPointComponent._VehicleHealPointComponent__onVehicleUpgradeFinished (Runtime class dictionary)
- VehicleHealPointComponent.VehicleHealPointComponent — DECLARES_METHOD → VehicleHealPointComponent.VehicleHealPointComponent.onDestroy (Runtime class dictionary)
- VehicleHealPointComponent.VehicleHealPointComponent — DECLARES_METHOD → VehicleHealPointComponent.VehicleHealPointComponent.onLeaveWorld (Runtime class dictionary)
- VehicleHealPointComponent.VehicleHealPointComponent — DECLARES_METHOD → VehicleHealPointComponent.VehicleHealPointComponent.set_endTime (Runtime class dictionary)
- VehicleHealPointComponent.VehicleHealPointComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleHealPointComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- VehicleHealPointComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:33Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 26 relationships.
