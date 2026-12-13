# comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items runtime API

- Module: comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:21Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_MARKERS_CONSTS", 
    "BigWorld", 
    "Comp7FastRechargeGunTemperatureLow", 
    "Comp7RoleSkillAlreadyActivated", 
    "Comp7RoleSkillCooldown", 
    "Comp7RoleSkillUnavailable", 
    "EQUIPMENT_STAGES", 
    "EQUIPMENT_TAG_TO_ITEM", 
    "REPLAY_EQUIPMENT_TAG_TO_ITEM", 
    "ROLE_EQUIPMENT_TAG", 
    "_ActivationError", 
    "_DeferredRoleSkillVSItem", 
    "_REPLAY_ROLE_SKILL_ITEM_CLASS_BY_NAME", 
    "_ROLE_SKILL_ITEM_CLASS_BY_NAME", 
    "_ReplayItem", 
    "_ReplayRoleSkillArtyVSItem", 
    "_ReplayRoleSkillVSItem", 
    "_RoleSkillArtyVSItem", 
    "_RoleSkillReconVSItem", 
    "_RoleSkillVSItem", 
    "_VisualScriptItem", 
    "_comp7ItemFactory", 
    "_logger", 
    "_replayComp7ItemFactory", 
    "absolute_import", 
    "g_playerEvents", 
    "logging"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items.BATTLE_MARKERS_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "COLORS", 
    "COLOR_GREEN", 
    "COLOR_RED", 
    "COLOR_YELLOW", 
    "VEHICLE_TYPE_AT_SPG", 
    "VEHICLE_TYPE_HEAVY_AT_SPG", 
    "VEHICLE_TYPE_HEAVY_SPG", 
    "VEHICLE_TYPE_HEAVY_TANK", 
    "VEHICLE_TYPE_LIGHT_TANK", 
    "VEHICLE_TYPE_MEDIUM_AT_SPG", 
    "VEHICLE_TYPE_MEDIUM_SPG", 
    "VEHICLE_TYPE_MEDIUM_TANK", 
    "VEHICLE_TYPE_SPG"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items.Comp7FastRechargeGunTemperatureLow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items.Comp7RoleSkillAlreadyActivated

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items.Comp7RoleSkillCooldown

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items.Comp7RoleSkillUnavailable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items.EQUIPMENT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items.EQUIPMENT_STAGES"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items.ROLE_EQUIPMENT_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ActivationError(key, ctx)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "key"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ActivationError object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ActivationError object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._DeferredRoleSkillVSItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ACTIVATION_COOLDOWN", 
    "_DeferredRoleSkillVSItem__onRoundFinished", 
    "_lastActivationTime", 
    "canActivate", 
    "clear"
  ], 
  "bases": [
    "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._DeferredRoleSkillVSItem._DeferredRoleSkillVSItem__onRoundFinished

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._DeferredRoleSkillVSItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._DeferredRoleSkillVSItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._DeferredRoleSkillVSItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._DeferredRoleSkillVSItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._DeferredRoleSkillVSItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ReplayItem__cooldownTime", 
    "canActivate", 
    "getCooldownPercents", 
    "getEntitiesIterator", 
    "getReplayTimeRemaining", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem.getCooldownPercents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem.getReplayTimeRemaining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillArtyVSItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getMarker"
  ], 
  "bases": [
    "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillArtyVSItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillArtyVSItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getErrorMsg", 
    "canActivate", 
    "getAnimationType", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem", 
    "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem.getAnimationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillArtyVSItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAimingControlMode", 
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._DeferredRoleSkillVSItem"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillArtyVSItem._getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillArtyVSItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillArtyVSItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillArtyVSItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillArtyVSItem.getMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillArtyVSItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillReconVSItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getAimingControlMode"
  ], 
  "bases": [
    "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._DeferredRoleSkillVSItem"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillReconVSItem._getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillReconVSItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_RoleSkillVSItem__FORBIDDEN_STAGES_TO_ACTIVATE", 
    "_getErrorMsg", 
    "canActivate", 
    "getQuantity", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem.getQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_getAimingControlMode", 
    "_getComponent", 
    "_getErrorMsg", 
    "canActivate", 
    "canDeactivate", 
    "deactivate", 
    "getAnimationType", 
    "getEntitiesIterator", 
    "update", 
    "updateMapCase"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem._getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem._getComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem.canDeactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem.getAnimationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem.updateMapCase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._comp7ItemFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._replayComp7ItemFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items.BATTLE_MARKERS_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items.Comp7FastRechargeGunTemperatureLow — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items.Comp7RoleSkillAlreadyActivated — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items.Comp7RoleSkillCooldown — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items.Comp7RoleSkillUnavailable — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items.EQUIPMENT_STAGES — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError._asdict (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError._make (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError._replace (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError.ctx (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError.key (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ActivationError — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._DeferredRoleSkillVSItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._DeferredRoleSkillVSItem._DeferredRoleSkillVSItem__onRoundFinished (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._DeferredRoleSkillVSItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._DeferredRoleSkillVSItem.canActivate (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._DeferredRoleSkillVSItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._DeferredRoleSkillVSItem.clear (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._DeferredRoleSkillVSItem — INHERITS → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem.canActivate (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem.getCooldownPercents (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem.getEntitiesIterator (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem.getReplayTimeRemaining (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem.update (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillArtyVSItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillArtyVSItem.getMarker (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillArtyVSItem — INHERITS → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem._getErrorMsg (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem.canActivate (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem.getAnimationType (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem.update (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem — INHERITS → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._ReplayRoleSkillVSItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillArtyVSItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillArtyVSItem._getAimingControlMode (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillArtyVSItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillArtyVSItem.getMarker (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillArtyVSItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillArtyVSItem.getMarkerColor (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillArtyVSItem — INHERITS → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._DeferredRoleSkillVSItem (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillReconVSItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillReconVSItem._getAimingControlMode (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillReconVSItem — INHERITS → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._DeferredRoleSkillVSItem (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem._getErrorMsg (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem.canActivate (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem.getQuantity (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem.update (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._RoleSkillVSItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem._getAimingControlMode (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem._getComponent (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem._getErrorMsg (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem.canActivate (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem.canDeactivate (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem.deactivate (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem.getAnimationType (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem.getEntitiesIterator (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem.update (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem.updateMapCase (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items._VisualScriptItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items — IMPORTS → BigWorld (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_items — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:21Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 56 relationships.
