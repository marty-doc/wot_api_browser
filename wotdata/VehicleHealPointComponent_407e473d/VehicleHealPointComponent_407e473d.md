# VehicleHealPointComponent runtime API

- Module: VehicleHealPointComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:31Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### VehicleHealPointComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 20, 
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
  "attribute_count": 4, 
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
  "owner_class": "VehicleHealPointComponent.EventsSubscriber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleHealPointComponent.EventsSubscriber.subscribeToContextEvent

- Kind: method
- Signature: (self, event, delegate, *contextIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.EventsSubscriber", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "delegate"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### VehicleHealPointComponent.EventsSubscriber.subscribeToEvent

- Kind: method
- Signature: (self, event, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.EventsSubscriber", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "delegate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleHealPointComponent.EventsSubscriber.unsubscribeFromAllEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.EventsSubscriber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleHealPointComponent.HealPointInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

HealPointInfo(endTime,)

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "VehicleHealPointComponent.HealPointInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleHealPointComponent.HealPointInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new HealPointInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.HealPointInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleHealPointComponent.HealPointInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new HealPointInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.HealPointInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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
  "attribute_count": 4, 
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
  "owner_class": "VehicleHealPointComponent.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 3, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleHealPointComponent.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleHealPointComponent.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleHealPointComponent.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleHealPointComponent.VehicleHealPointComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "VehicleHealPointComponent.VehicleHealPointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleHealPointComponent.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleHealPointComponent.VehicleHealPointComponent._VehicleHealPointComponent__onUpdateObservedVehicleData

- Kind: method
- Signature: (self, vehicleID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.VehicleHealPointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleHealPointComponent.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### VehicleHealPointComponent.VehicleHealPointComponent._VehicleHealPointComponent__onUpdated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.VehicleHealPointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/VehicleHealPointComponent.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleHealPointComponent.VehicleHealPointComponent._VehicleHealPointComponent__onVehicleUpgradeFinished

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.VehicleHealPointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleHealPointComponent.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleHealPointComponent.VehicleHealPointComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.VehicleHealPointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleHealPointComponent.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleHealPointComponent.VehicleHealPointComponent.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.VehicleHealPointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleHealPointComponent.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### VehicleHealPointComponent.VehicleHealPointComponent.set_endTime

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealPointComponent.VehicleHealPointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleHealPointComponent.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleHealPointComponent.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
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

- 2026-12-17T13:14:31Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 26 relationships.
