# VehicleDeathZoneEffect runtime API

- Module: VehicleDeathZoneEffect
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:32Z
- Symbols: 62
- Resources: 0

## Runtime symbols

### VehicleDeathZoneEffect

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "BrTimerViewState", 
    "DEATH_ZONES", 
    "DeathZoneTimerViewState", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "VEHICLE_VIEW_STATE", 
    "VehicleDeathZoneEffect", 
    "ZONE_STATE", 
    "absolute_import", 
    "dependency"
  ]
}

### VehicleDeathZoneEffect.BrTimerViewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DAMAGING", 
    "fromZone"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.TIMER_VIEW_STATE"
  ]
}

### VehicleDeathZoneEffect.BrTimerViewState.fromZone

- Kind: method
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.BrTimerViewState"
}

### VehicleDeathZoneEffect.DEATH_ZONES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "SECTOR_AIRSTRIKE", 
    "SECTOR_AIRSUPPORT", 
    "SECTOR_BOMBING", 
    "STATIC"
  ], 
  "bases": []
}

### VehicleDeathZoneEffect.DeathZoneTimerViewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "entered", 
    "finishTime", 
    "isCausingDamage", 
    "level", 
    "makeCloseAllState", 
    "makeCloseTimerState", 
    "needToCloseAll", 
    "needToCloseTimer", 
    "needToShow", 
    "totalTime", 
    "zoneID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleDeathZoneEffect.DeathZoneTimerViewState.makeCloseAllState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.DeathZoneTimerViewState"
}

### VehicleDeathZoneEffect.DeathZoneTimerViewState.makeCloseTimerState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.DeathZoneTimerViewState"
}

### VehicleDeathZoneEffect.DeathZoneTimerViewState.needToCloseAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.DeathZoneTimerViewState"
}

### VehicleDeathZoneEffect.DeathZoneTimerViewState.needToCloseTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.DeathZoneTimerViewState"
}

### VehicleDeathZoneEffect.DeathZoneTimerViewState.needToShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.DeathZoneTimerViewState"
}

### VehicleDeathZoneEffect.DynamicScriptComponent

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

### VehicleDeathZoneEffect.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

### VehicleDeathZoneEffect.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

### VehicleDeathZoneEffect.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

### VehicleDeathZoneEffect.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

### VehicleDeathZoneEffect.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

### VehicleDeathZoneEffect.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

### VehicleDeathZoneEffect.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

### VehicleDeathZoneEffect.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

### VehicleDeathZoneEffect.IBattleSessionProvider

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

### VehicleDeathZoneEffect.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.VEHICLE_VIEW_STATE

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

### VehicleDeathZoneEffect.VehicleDeathZoneEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_onAvatarReady", 
    "getTotalTime", 
    "guiSessionProvider", 
    "onDamaged", 
    "set_state"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### VehicleDeathZoneEffect.VehicleDeathZoneEffect._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.VehicleDeathZoneEffect"
}

### VehicleDeathZoneEffect.VehicleDeathZoneEffect.getTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.VehicleDeathZoneEffect"
}

### VehicleDeathZoneEffect.VehicleDeathZoneEffect.onDamaged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.VehicleDeathZoneEffect"
}

### VehicleDeathZoneEffect.VehicleDeathZoneEffect.set_state

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.VehicleDeathZoneEffect"
}

### VehicleDeathZoneEffect.ZONE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CRITICAL", 
    "SAVE", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VehicleDeathZoneEffect.BrTimerViewState — DECLARES_METHOD → VehicleDeathZoneEffect.BrTimerViewState.fromZone (Runtime class dictionary)
- VehicleDeathZoneEffect.BrTimerViewState — INHERITS → gui.battle_control.battle_constants.TIMER_VIEW_STATE (Runtime class __bases__)
- VehicleDeathZoneEffect.DeathZoneTimerViewState — DECLARES_METHOD → VehicleDeathZoneEffect.DeathZoneTimerViewState.makeCloseAllState (Runtime class dictionary)
- VehicleDeathZoneEffect.DeathZoneTimerViewState — DECLARES_METHOD → VehicleDeathZoneEffect.DeathZoneTimerViewState.makeCloseTimerState (Runtime class dictionary)
- VehicleDeathZoneEffect.DeathZoneTimerViewState — DECLARES_METHOD → VehicleDeathZoneEffect.DeathZoneTimerViewState.needToCloseAll (Runtime class dictionary)
- VehicleDeathZoneEffect.DeathZoneTimerViewState — DECLARES_METHOD → VehicleDeathZoneEffect.DeathZoneTimerViewState.needToCloseTimer (Runtime class dictionary)
- VehicleDeathZoneEffect.DeathZoneTimerViewState — DECLARES_METHOD → VehicleDeathZoneEffect.DeathZoneTimerViewState.needToShow (Runtime class dictionary)
- VehicleDeathZoneEffect.DeathZoneTimerViewState — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleDeathZoneEffect.DynamicScriptComponent — DECLARES_METHOD → VehicleDeathZoneEffect.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleDeathZoneEffect.DynamicScriptComponent — DECLARES_METHOD → VehicleDeathZoneEffect.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleDeathZoneEffect.DynamicScriptComponent — DECLARES_METHOD → VehicleDeathZoneEffect.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleDeathZoneEffect.DynamicScriptComponent — DECLARES_METHOD → VehicleDeathZoneEffect.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleDeathZoneEffect.DynamicScriptComponent — DECLARES_PROPERTY → VehicleDeathZoneEffect.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleDeathZoneEffect.DynamicScriptComponent — DECLARES_PROPERTY → VehicleDeathZoneEffect.DynamicScriptComponent._isValid (Runtime property descriptor)
- VehicleDeathZoneEffect.DynamicScriptComponent — DECLARES_PROPERTY → VehicleDeathZoneEffect.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleDeathZoneEffect.DynamicScriptComponent — DECLARES_PROPERTY → VehicleDeathZoneEffect.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleDeathZoneEffect.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.exit (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.getCtx (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.start (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.stop (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_PROPERTY → VehicleDeathZoneEffect.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_PROPERTY → VehicleDeathZoneEffect.IBattleSessionProvider.battleCache (Runtime property descriptor)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_PROPERTY → VehicleDeathZoneEffect.IBattleSessionProvider.dynamic (Runtime property descriptor)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_PROPERTY → VehicleDeathZoneEffect.IBattleSessionProvider.invitations (Runtime property descriptor)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_PROPERTY → VehicleDeathZoneEffect.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_PROPERTY → VehicleDeathZoneEffect.IBattleSessionProvider.shared (Runtime property descriptor)
- VehicleDeathZoneEffect.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleDeathZoneEffect.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleDeathZoneEffect.VehicleDeathZoneEffect — DECLARES_METHOD → VehicleDeathZoneEffect.VehicleDeathZoneEffect._onAvatarReady (Runtime class dictionary)
- VehicleDeathZoneEffect.VehicleDeathZoneEffect — DECLARES_METHOD → VehicleDeathZoneEffect.VehicleDeathZoneEffect.getTotalTime (Runtime class dictionary)
- VehicleDeathZoneEffect.VehicleDeathZoneEffect — DECLARES_METHOD → VehicleDeathZoneEffect.VehicleDeathZoneEffect.onDamaged (Runtime class dictionary)
- VehicleDeathZoneEffect.VehicleDeathZoneEffect — DECLARES_METHOD → VehicleDeathZoneEffect.VehicleDeathZoneEffect.set_state (Runtime class dictionary)
- VehicleDeathZoneEffect.VehicleDeathZoneEffect — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VehicleDeathZoneEffect.ZONE_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleDeathZoneEffect — IMPORTS → BigWorld (Runtime module namespace reference)
- VehicleDeathZoneEffect — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:32Z | runtime_introspection | Read-only REPL inventory: 62 symbols and 62 relationships.
