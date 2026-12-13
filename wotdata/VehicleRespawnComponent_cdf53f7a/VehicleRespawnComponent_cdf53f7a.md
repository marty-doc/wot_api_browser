# VehicleRespawnComponent runtime API

- Module: VehicleRespawnComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:34Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### VehicleRespawnComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "Event", 
    "IBattleSessionProvider", 
    "IS_VS_EDITOR", 
    "RespawnDestroyEffect", 
    "RespawnState", 
    "VEHICLE_SETTING", 
    "VEHICLE_VIEW_STATE", 
    "VehicleRespawnComponent", 
    "absolute_import", 
    "dependency", 
    "makeCallbackWeak", 
    "nextTick"
  ]
}

### VehicleRespawnComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### VehicleRespawnComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.DynamicScriptComponent"
}

### VehicleRespawnComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.DynamicScriptComponent"
}

### VehicleRespawnComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.DynamicScriptComponent"
}

### VehicleRespawnComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.DynamicScriptComponent"
}

### VehicleRespawnComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.DynamicScriptComponent"
}

### VehicleRespawnComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.DynamicScriptComponent"
}

### VehicleRespawnComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.DynamicScriptComponent"
}

### VehicleRespawnComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.DynamicScriptComponent"
}

### VehicleRespawnComponent.IBattleSessionProvider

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

### VehicleRespawnComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

### VehicleRespawnComponent.IS_VS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### VehicleRespawnComponent.RespawnDestroyEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_RespawnDestroyEffect__playDestroyEffect", 
    "play"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleRespawnComponent.RespawnDestroyEffect._RespawnDestroyEffect__playDestroyEffect

- Kind: method
- Signature: (cls, entity, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.RespawnDestroyEffect"
}

### VehicleRespawnComponent.RespawnDestroyEffect.play

- Kind: method
- Signature: (cls, vehicle_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.RespawnDestroyEffect"
}

### VehicleRespawnComponent.RespawnState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "RESPAWNING", 
    "VEHICLE_ALIVE", 
    "VEHICLE_DEAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleRespawnComponent.VEHICLE_SETTING

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVATE_EQUIPMENT", 
    "AUTOROTATION_ENABLED", 
    "CURRENT_SHELLS", 
    "NEXT_SHELLS", 
    "RELOAD_PARTIAL_CLIP", 
    "RESET_FULL_CLIP", 
    "SIEGE_MODE_ENABLED"
  ], 
  "bases": []
}

### VehicleRespawnComponent.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleRespawnComponent.VehicleRespawnComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_explodeVehicleBeforeRespawn", 
    "_onVehicleAppeared", 
    "_respawnVehicle", 
    "chooseSpawnGroup", 
    "guiSessionProvider", 
    "onDestroy", 
    "onSetSpawnTime", 
    "onVehicleRespawned", 
    "set_respawnState", 
    "set_spawnTime", 
    "waitForRespawnReadiness"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### VehicleRespawnComponent.VehicleRespawnComponent._explodeVehicleBeforeRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.VehicleRespawnComponent"
}

### VehicleRespawnComponent.VehicleRespawnComponent._onVehicleAppeared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.VehicleRespawnComponent"
}

### VehicleRespawnComponent.VehicleRespawnComponent._respawnVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.VehicleRespawnComponent"
}

### VehicleRespawnComponent.VehicleRespawnComponent.chooseSpawnGroup

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.VehicleRespawnComponent"
}

### VehicleRespawnComponent.VehicleRespawnComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.VehicleRespawnComponent"
}

### VehicleRespawnComponent.VehicleRespawnComponent.set_respawnState

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.VehicleRespawnComponent"
}

### VehicleRespawnComponent.VehicleRespawnComponent.set_spawnTime

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.VehicleRespawnComponent"
}

### VehicleRespawnComponent.VehicleRespawnComponent.waitForRespawnReadiness

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRespawnComponent.VehicleRespawnComponent"
}

### VehicleRespawnComponent.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleRespawnComponent.nextTick

- Kind: function
- Signature: (func)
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

- VehicleRespawnComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleRespawnComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleRespawnComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleRespawnComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleRespawnComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleRespawnComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleRespawnComponent.DynamicScriptComponent — DECLARES_METHOD → VehicleRespawnComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleRespawnComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleRespawnComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleRespawnComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleRespawnComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- VehicleRespawnComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleRespawnComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleRespawnComponent.DynamicScriptComponent — DECLARES_PROPERTY → VehicleRespawnComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleRespawnComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.start (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_METHOD → VehicleRespawnComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_PROPERTY → VehicleRespawnComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_PROPERTY → VehicleRespawnComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_PROPERTY → VehicleRespawnComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_PROPERTY → VehicleRespawnComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_PROPERTY → VehicleRespawnComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- VehicleRespawnComponent.IBattleSessionProvider — DECLARES_PROPERTY → VehicleRespawnComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- VehicleRespawnComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleRespawnComponent.RespawnDestroyEffect — DECLARES_METHOD → VehicleRespawnComponent.RespawnDestroyEffect._RespawnDestroyEffect__playDestroyEffect (Runtime class dictionary)
- VehicleRespawnComponent.RespawnDestroyEffect — DECLARES_METHOD → VehicleRespawnComponent.RespawnDestroyEffect.play (Runtime class dictionary)
- VehicleRespawnComponent.RespawnDestroyEffect — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleRespawnComponent.RespawnState — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleRespawnComponent.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → VehicleRespawnComponent.VehicleRespawnComponent._explodeVehicleBeforeRespawn (Runtime class dictionary)
- VehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → VehicleRespawnComponent.VehicleRespawnComponent._onVehicleAppeared (Runtime class dictionary)
- VehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → VehicleRespawnComponent.VehicleRespawnComponent._respawnVehicle (Runtime class dictionary)
- VehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → VehicleRespawnComponent.VehicleRespawnComponent.chooseSpawnGroup (Runtime class dictionary)
- VehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → VehicleRespawnComponent.VehicleRespawnComponent.onDestroy (Runtime class dictionary)
- VehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → VehicleRespawnComponent.VehicleRespawnComponent.set_respawnState (Runtime class dictionary)
- VehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → VehicleRespawnComponent.VehicleRespawnComponent.set_spawnTime (Runtime class dictionary)
- VehicleRespawnComponent.VehicleRespawnComponent — DECLARES_METHOD → VehicleRespawnComponent.VehicleRespawnComponent.waitForRespawnReadiness (Runtime class dictionary)
- VehicleRespawnComponent.VehicleRespawnComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VehicleRespawnComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- VehicleRespawnComponent — IMPORTS → Event (Runtime module namespace reference)
- VehicleRespawnComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:34Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 62 relationships.
