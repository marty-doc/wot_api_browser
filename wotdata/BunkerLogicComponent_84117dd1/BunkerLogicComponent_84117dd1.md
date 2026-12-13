# BunkerLogicComponent runtime API

- Module: BunkerLogicComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:19Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### BunkerLogicComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "BunkerLogicComponent", 
    "BunkerLogicComponentDescriptor", 
    "CGF", 
    "DynamicScriptComponent", 
    "ENTITY_IN_FOCUS_TYPE", 
    "FEEDBACK_EVENT_ID", 
    "IBattleSessionProvider", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "absolute_import", 
    "dependency", 
    "registerReplicableComponent"
  ]
}

### BunkerLogicComponent.BunkerLogicComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_activateGameObject", 
    "_onBunkerDestroyed", 
    "_onVehicleFeedbackReceived", 
    "bunkerDestroyed", 
    "destroyedChild", 
    "destructibleEntityId", 
    "highlightBunker", 
    "markerDistance", 
    "resistAttackReasons", 
    "sessionProvider", 
    "startLogic", 
    "stopLogic", 
    "transitionChild"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor"
  ]
}

### BunkerLogicComponent.BunkerLogicComponent._activateGameObject

- Kind: method
- Signature: (self, gameObjectID, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponent"
}

### BunkerLogicComponent.BunkerLogicComponent._onBunkerDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponent"
}

### BunkerLogicComponent.BunkerLogicComponent._onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, entityID, entityInFocusData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponent"
}

### BunkerLogicComponent.BunkerLogicComponent.bunkerDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponent"
}

### BunkerLogicComponent.BunkerLogicComponent.highlightBunker

- Kind: method
- Signature: (self, isInFocus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponent"
}

### BunkerLogicComponent.BunkerLogicComponent.startLogic

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponent"
}

### BunkerLogicComponent.BunkerLogicComponent.stopLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.BunkerLogicComponent"
}

### BunkerLogicComponent.BunkerLogicComponentDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "destroyedChild", 
    "destructibleEntityId", 
    "domain", 
    "editorTitle", 
    "markerDistance", 
    "resistAttackReasons", 
    "transitionChild"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BunkerLogicComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "cell", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.PyDynamicComponent"
  ]
}

### BunkerLogicComponent.ENTITY_IN_FOCUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DESTRUCTIBLE_ENTITY", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BunkerLogicComponent.FEEDBACK_EVENT_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 88, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BunkerLogicComponent.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BunkerLogicComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BunkerLogicComponent.IBattleSessionProvider"
}

### BunkerLogicComponent.IS_CGF_DUMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### BunkerLogicComponent.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### BunkerLogicComponent.registerReplicableComponent

- Kind: function
- Signature: (cls)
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

- BunkerLogicComponent.BunkerLogicComponentDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- BunkerLogicComponent.BunkerLogicComponent — DECLARES_METHOD → BunkerLogicComponent.BunkerLogicComponent._activateGameObject (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponent — DECLARES_METHOD → BunkerLogicComponent.BunkerLogicComponent._onBunkerDestroyed (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponent — DECLARES_METHOD → BunkerLogicComponent.BunkerLogicComponent._onVehicleFeedbackReceived (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponent — DECLARES_METHOD → BunkerLogicComponent.BunkerLogicComponent.bunkerDestroyed (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponent — DECLARES_METHOD → BunkerLogicComponent.BunkerLogicComponent.highlightBunker (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponent — DECLARES_METHOD → BunkerLogicComponent.BunkerLogicComponent.startLogic (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponent — DECLARES_METHOD → BunkerLogicComponent.BunkerLogicComponent.stopLogic (Runtime class dictionary)
- BunkerLogicComponent.BunkerLogicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- BunkerLogicComponent.BunkerLogicComponent — INHERITS → story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor (Runtime class __bases__)
- BunkerLogicComponent.DynamicScriptComponent — INHERITS → __builtin__.PyDynamicComponent (Runtime class __bases__)
- BunkerLogicComponent.ENTITY_IN_FOCUS_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- BunkerLogicComponent.FEEDBACK_EVENT_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.start (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_METHOD → BunkerLogicComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_PROPERTY → BunkerLogicComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_PROPERTY → BunkerLogicComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_PROPERTY → BunkerLogicComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_PROPERTY → BunkerLogicComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_PROPERTY → BunkerLogicComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- BunkerLogicComponent.IBattleSessionProvider — DECLARES_PROPERTY → BunkerLogicComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- BunkerLogicComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- BunkerLogicComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- BunkerLogicComponent — IMPORTS → CGF (Runtime module namespace reference)
- BunkerLogicComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:19Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 52 relationships.
