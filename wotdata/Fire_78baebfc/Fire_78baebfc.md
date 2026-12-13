# Fire runtime API

- Module: Fire
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:28Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### Fire

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "FIRE_NOTIFICATION_CODES", 
    "Fire", 
    "IBattleSessionProvider", 
    "Statuses", 
    "TRIGGER_TYPE", 
    "TriggersManager", 
    "VEHICLE_VIEW_STATE", 
    "absolute_import", 
    "dependency", 
    "random", 
    "weakref"
  ]
}

### Fire.Fire

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_Fire__EXTENDED_NOTIFICATION_WINDOW", 
    "_Fire__FIRE_SOUNDS", 
    "_Fire__fadeEffects", 
    "_Fire__getEffectsListPlayer", 
    "_Fire__guiSessionProvider", 
    "_Fire__playEffect", 
    "_Fire__stopEffects", 
    "_Fire__tryShowFlameEffect", 
    "_cleanup", 
    "onDestroy", 
    "onLeaveWorld", 
    "onUnderWaterSwitch", 
    "set_fireInfo"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### Fire.Fire._Fire__fadeEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.Fire"
}

### Fire.Fire._Fire__getEffectsListPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.Fire"
}

### Fire.Fire._Fire__playEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.Fire"
}

### Fire.Fire._Fire__stopEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.Fire"
}

### Fire.Fire._Fire__tryShowFlameEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.Fire"
}

### Fire.Fire._cleanup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.Fire"
}

### Fire.Fire.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.Fire"
}

### Fire.Fire.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.Fire"
}

### Fire.Fire.onUnderWaterSwitch

- Kind: method
- Signature: (self, isVehicleUnderwater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.Fire"
}

### Fire.Fire.set_fireInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.Fire"
}

### Fire.IBattleSessionProvider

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

### Fire.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Fire.IBattleSessionProvider"
}

### Fire.TRIGGER_TYPE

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

### Fire.VEHICLE_VIEW_STATE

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Fire.Fire — DECLARES_METHOD → Fire.Fire._Fire__fadeEffects (Runtime class dictionary)
- Fire.Fire — DECLARES_METHOD → Fire.Fire._Fire__getEffectsListPlayer (Runtime class dictionary)
- Fire.Fire — DECLARES_METHOD → Fire.Fire._Fire__playEffect (Runtime class dictionary)
- Fire.Fire — DECLARES_METHOD → Fire.Fire._Fire__stopEffects (Runtime class dictionary)
- Fire.Fire — DECLARES_METHOD → Fire.Fire._Fire__tryShowFlameEffect (Runtime class dictionary)
- Fire.Fire — DECLARES_METHOD → Fire.Fire._cleanup (Runtime class dictionary)
- Fire.Fire — DECLARES_METHOD → Fire.Fire.onDestroy (Runtime class dictionary)
- Fire.Fire — DECLARES_METHOD → Fire.Fire.onLeaveWorld (Runtime class dictionary)
- Fire.Fire — DECLARES_METHOD → Fire.Fire.onUnderWaterSwitch (Runtime class dictionary)
- Fire.Fire — DECLARES_METHOD → Fire.Fire.set_fireInfo (Runtime class dictionary)
- Fire.Fire — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.exit (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.getCtx (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.start (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.stop (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_METHOD → Fire.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- Fire.IBattleSessionProvider — DECLARES_PROPERTY → Fire.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- Fire.IBattleSessionProvider — DECLARES_PROPERTY → Fire.IBattleSessionProvider.battleCache (Runtime property descriptor)
- Fire.IBattleSessionProvider — DECLARES_PROPERTY → Fire.IBattleSessionProvider.dynamic (Runtime property descriptor)
- Fire.IBattleSessionProvider — DECLARES_PROPERTY → Fire.IBattleSessionProvider.invitations (Runtime property descriptor)
- Fire.IBattleSessionProvider — DECLARES_PROPERTY → Fire.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- Fire.IBattleSessionProvider — DECLARES_PROPERTY → Fire.IBattleSessionProvider.shared (Runtime property descriptor)
- Fire.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- Fire.TRIGGER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- Fire.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- Fire — IMPORTS → BigWorld (Runtime module namespace reference)
- Fire — IMPORTS → CGF (Runtime module namespace reference)
- Fire — IMPORTS → Statuses (Runtime module namespace reference)
- Fire — IMPORTS → TriggersManager (Runtime module namespace reference)
- Fire — IMPORTS → helpers.dependency (Runtime module namespace reference)
- Fire — IMPORTS → random (Runtime module namespace reference)
- Fire — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:28Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 56 relationships.
