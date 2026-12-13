# TriggersManager runtime API

- Module: TriggersManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:58Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### TriggersManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "ITriggerListener", 
    "LOG_CURRENT_EXCEPTION", 
    "Math", 
    "PlayerEvents", 
    "TRIGGER_TYPE", 
    "TriggersManager", 
    "absolute_import", 
    "g_manager", 
    "init", 
    "isPlayerAvatar", 
    "itervalues", 
    "math", 
    "viewitems", 
    "viewvalues"
  ]
}

### TriggersManager.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### TriggersManager.ITriggerListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onTriggerActivated", 
    "onTriggerDeactivated"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### TriggersManager.ITriggerListener.onTriggerActivated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.ITriggerListener"
}

### TriggersManager.ITriggerListener.onTriggerDeactivated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.ITriggerListener"
}

### TriggersManager.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### TriggersManager.TRIGGER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "AIM", 
    "AIM_AT_VEHICLE", 
    "AREA", 
    "AUTO_AIM_AT_VEHICLE", 
    "CTRL_MODE_CHANGE", 
    "CURRENT_VEHICLE_AREA", 
    "PLAYER_CONTINUOUS_BURST_START", 
    "PLAYER_CONTINUOUS_BURST_STOP", 
    "PLAYER_DETECT_ENEMY", 
    "PLAYER_DEVICE_CRITICAL", 
    "PLAYER_DISCRETE_SHOOT", 
    "PLAYER_ENTER_SPG_SNIPER_MODE", 
    "PLAYER_ENTER_SPG_STRATEGIC_MODE", 
    "PLAYER_LEAVE_SPG_MODE", 
    "PLAYER_MOVE", 
    "PLAYER_RECEIVE_DAMAGE", 
    "PLAYER_SHOT_HIT", 
    "PLAYER_SHOT_MISSED", 
    "PLAYER_TANKMAN_SHOOTED", 
    "PLAYER_USED_AOE_EQUIPMENT", 
    "PLAYER_VEHICLE_IN_FIRE", 
    "PLAYER_VEHICLE_OBSERVED", 
    "PLAYER_VEHICLE_ON_SOFT_TERRAIN", 
    "PLAYER_VEHICLE_TRACKS_DAMAGED", 
    "SHOW_TRACER", 
    "SIXTH_SENSE", 
    "SNIPER_MODE", 
    "STUN", 
    "VEHICLE_DESTROYED", 
    "VEHICLE_VISUAL_VISIBILITY_CHANGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### TriggersManager.TriggersManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "UPDATE_PERIOD", 
    "_TriggersManager__getAimTriggerActivationStatus", 
    "_TriggersManager__getAreaTriggerActivationStatus", 
    "_TriggersManager__onArenaPeriodChange", 
    "activateTrigger", 
    "addListener", 
    "addTrigger", 
    "clearTriggers", 
    "deactivateTrigger", 
    "delListener", 
    "delTrigger", 
    "destroy", 
    "enable", 
    "fireTrigger", 
    "fireTriggerInstantly", 
    "getDistanceToTrigger", 
    "getTriggerPosition", 
    "isActive", 
    "isAutoTriggerActive", 
    "isEnabled", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### TriggersManager.TriggersManager._TriggersManager__getAimTriggerActivationStatus

- Kind: method
- Signature: (self, vehicle, camera, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager._TriggersManager__getAreaTriggerActivationStatus

- Kind: method
- Signature: (self, vehicle, params, wasActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager._TriggersManager__onArenaPeriodChange

- Kind: method
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.activateTrigger

- Kind: method
- Signature: (self, triggerType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.addTrigger

- Kind: method
- Signature: (self, tType, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.clearTriggers

- Kind: method
- Signature: (self, keepTriggersFromMap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.deactivateTrigger

- Kind: method
- Signature: (self, triggerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.delListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.delTrigger

- Kind: method
- Signature: (self, triggerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.enable

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.fireTrigger

- Kind: method
- Signature: (self, tType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.fireTriggerInstantly

- Kind: method
- Signature: (self, tType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.getDistanceToTrigger

- Kind: method
- Signature: (self, tType, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.getTriggerPosition

- Kind: method
- Signature: (self, tType, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.isAutoTriggerActive

- Kind: method
- Signature: (self, tType, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.g_manager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    {
      "name": "_TriggersManager__isEnabled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_TriggersManager__activeManualTriggers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_TriggersManager__autoTriggers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_TriggersManager__explodePoints", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_TriggersManager__isOnArena", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_TriggersManager__previousCurrentVehicleID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_TriggersManager__cbID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_TriggersManager__listeners", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_TriggersManager__shotPoints", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_TriggersManager__activeAutoTriggers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_TriggersManager__nextTriggerId", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_TriggersManager__pendingManualTriggers", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "TriggersManager.TriggersManager"
}

### TriggersManager.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### TriggersManager.isPlayerAvatar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### TriggersManager.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### TriggersManager.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### TriggersManager.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- TriggersManager.ITriggerListener — DECLARES_METHOD → TriggersManager.ITriggerListener.onTriggerActivated (Runtime class dictionary)
- TriggersManager.ITriggerListener — DECLARES_METHOD → TriggersManager.ITriggerListener.onTriggerDeactivated (Runtime class dictionary)
- TriggersManager.ITriggerListener — INHERITS → __builtin__.object (Runtime class __bases__)
- TriggersManager.TRIGGER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager._TriggersManager__getAimTriggerActivationStatus (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager._TriggersManager__getAreaTriggerActivationStatus (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager._TriggersManager__onArenaPeriodChange (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager.activateTrigger (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager.addListener (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager.addTrigger (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager.clearTriggers (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager.deactivateTrigger (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager.delListener (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager.delTrigger (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager.destroy (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager.enable (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager.fireTrigger (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager.fireTriggerInstantly (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager.getDistanceToTrigger (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager.getTriggerPosition (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager.isAutoTriggerActive (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager.isEnabled (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_METHOD → TriggersManager.TriggersManager.update (Runtime class dictionary)
- TriggersManager.TriggersManager — DECLARES_PROPERTY → TriggersManager.TriggersManager.isActive (Runtime property descriptor)
- TriggersManager.TriggersManager — INHERITS → __builtin__.object (Runtime class __bases__)
- TriggersManager — EXPOSES_RUNTIME_INSTANCE → TriggersManager.TriggersManager (Instance found in module global namespace)
- TriggersManager — IMPORTS → BigWorld (Runtime module namespace reference)
- TriggersManager — IMPORTS → Math (Runtime module namespace reference)
- TriggersManager — IMPORTS → PlayerEvents (Runtime module namespace reference)
- TriggersManager — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:58Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 30 relationships.
