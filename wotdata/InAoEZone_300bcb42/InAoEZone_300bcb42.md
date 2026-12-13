# InAoEZone runtime API

- Module: InAoEZone
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:37Z
- Symbols: 43
- Resources: 0

## Runtime symbols

### InAoEZone

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "IBattleSessionProvider", 
    "InAoEZone", 
    "LOG_DEBUG_DEV", 
    "VEHICLE_VIEW_STATE", 
    "absolute_import", 
    "dependency", 
    "noexcept"
  ]
}

### InAoEZone.IBattleSessionProvider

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

### InAoEZone.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

### InAoEZone.InAoEZone

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_InAoEZone__guiSessionProvider", 
    "isVehicleInActiveZone", 
    "setSlice_inAoEZoneData"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### InAoEZone.InAoEZone.isVehicleInActiveZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.InAoEZone"
}

### InAoEZone.InAoEZone.setSlice_inAoEZoneData

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "InAoEZone.InAoEZone"
}

### InAoEZone.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### InAoEZone.VEHICLE_VIEW_STATE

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

### InAoEZone.noexcept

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

- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.exit (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.getCtx (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.start (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.stop (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_METHOD → InAoEZone.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider — DECLARES_PROPERTY → InAoEZone.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- InAoEZone.IBattleSessionProvider — DECLARES_PROPERTY → InAoEZone.IBattleSessionProvider.battleCache (Runtime property descriptor)
- InAoEZone.IBattleSessionProvider — DECLARES_PROPERTY → InAoEZone.IBattleSessionProvider.dynamic (Runtime property descriptor)
- InAoEZone.IBattleSessionProvider — DECLARES_PROPERTY → InAoEZone.IBattleSessionProvider.invitations (Runtime property descriptor)
- InAoEZone.IBattleSessionProvider — DECLARES_PROPERTY → InAoEZone.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- InAoEZone.IBattleSessionProvider — DECLARES_PROPERTY → InAoEZone.IBattleSessionProvider.shared (Runtime property descriptor)
- InAoEZone.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- InAoEZone.InAoEZone — DECLARES_METHOD → InAoEZone.InAoEZone.isVehicleInActiveZone (Runtime class dictionary)
- InAoEZone.InAoEZone — DECLARES_METHOD → InAoEZone.InAoEZone.setSlice_inAoEZoneData (Runtime class dictionary)
- InAoEZone.InAoEZone — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- InAoEZone.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- InAoEZone — IMPORTS → BigWorld (Runtime module namespace reference)
- InAoEZone — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:37Z | runtime_introspection | Read-only REPL inventory: 43 symbols and 42 relationships.
