# avatar_components.CombatEquipmentManager runtime API

- Module: avatar_components.CombatEquipmentManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:15Z
- Symbols: 127
- Resources: 0

## Runtime symbols

### avatar_components.CombatEquipmentManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "BombersWing", 
    "CallbackDelayer", 
    "CombatEquipmentManager", 
    "CombatSelectedArea", 
    "Flock", 
    "IBattleSessionProvider", 
    "IS_DEVELOPMENT", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "SmokeScreen", 
    "SoundGroups", 
    "VEHICLE_VIEW_STATE", 
    "Vector2", 
    "Vector3", 
    "_DebugFrontLine", 
    "_ENABLE_DEBUG_DRAW", 
    "_ENABLE_DEBUG_LOG", 
    "absolute_import", 
    "dependency", 
    "division", 
    "functools", 
    "helpers", 
    "math", 
    "math_utils", 
    "round_py2_style", 
    "vehicles", 
    "viewvalues"
  ]
}

### avatar_components.CombatEquipmentManager.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### avatar_components.CombatEquipmentManager.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CallbackDelayer"
}

### avatar_components.CombatEquipmentManager.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CallbackDelayer"
}

### avatar_components.CombatEquipmentManager.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CallbackDelayer"
}

### avatar_components.CombatEquipmentManager.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CallbackDelayer"
}

### avatar_components.CombatEquipmentManager.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CallbackDelayer"
}

### avatar_components.CombatEquipmentManager.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CallbackDelayer"
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_CombatEquipmentManager__calcBombsDistribution", 
    "_CombatEquipmentManager__delayedAreaDestroy", 
    "_CombatEquipmentManager__showMarkerCallback", 
    "_CombatEquipmentManager__triggerOnCombatEquipmentShot", 
    "createEquipmentSelectedArea", 
    "guiSessionProvider", 
    "handleKey", 
    "lastSmokeInfo", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCombatEquipmentShotLaunched", 
    "onSmoke", 
    "setEquipmentApplicationPoint", 
    "setGUIVisible", 
    "setVFXVisible", 
    "showCarpetBombing", 
    "showHittingArea", 
    "testArtyStrike", 
    "updatePlaneTrajectory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager._CombatEquipmentManager__calcBombsDistribution

- Kind: method
- Signature: (bombsCnt, areaWidth, areaLength)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager._CombatEquipmentManager__delayedAreaDestroy

- Kind: method
- Signature: (self, areaUID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager._CombatEquipmentManager__showMarkerCallback

- Kind: method
- Signature: (self, eq, pos, direction, time, areaUID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager._CombatEquipmentManager__triggerOnCombatEquipmentShot

- Kind: method
- Signature: (self, eventName, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.createEquipmentSelectedArea

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.lastSmokeInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.onCombatEquipmentShotLaunched

- Kind: method
- Signature: (self, equipmentID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.onSmoke

- Kind: method
- Signature: (self, smokeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.setEquipmentApplicationPoint

- Kind: method
- Signature: (self, equipmentID, point, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.setVFXVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.showCarpetBombing

- Kind: method
- Signature: (self, equipmentID, pos, direction, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.showHittingArea

- Kind: method
- Signature: (self, equipmentID, pos, direction, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.testArtyStrike

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

### avatar_components.CombatEquipmentManager.CombatEquipmentManager.updatePlaneTrajectory

- Kind: method
- Signature: (self, planeTrajectory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.CombatEquipmentManager"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider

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

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.IBattleSessionProvider"
}

### avatar_components.CombatEquipmentManager.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### avatar_components.CombatEquipmentManager.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### avatar_components.CombatEquipmentManager.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### avatar_components.CombatEquipmentManager.SmokeScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_SmokeScreen__loadSmokeScreen", 
    "_SmokeScreen__stopSmokeScreen", 
    "activeVignetteEquipmentID", 
    "enableSmokePostEffect", 
    "renderSettings", 
    "stop", 
    "vignetteEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.CombatEquipmentManager.SmokeScreen._SmokeScreen__loadSmokeScreen

- Kind: method
- Signature: (self, equipmentID, position, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.SmokeScreen"
}

### avatar_components.CombatEquipmentManager.SmokeScreen._SmokeScreen__stopSmokeScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.SmokeScreen"
}

### avatar_components.CombatEquipmentManager.SmokeScreen.enableSmokePostEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.SmokeScreen"
}

### avatar_components.CombatEquipmentManager.SmokeScreen.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.SmokeScreen"
}

### avatar_components.CombatEquipmentManager.VEHICLE_VIEW_STATE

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

### avatar_components.CombatEquipmentManager.Vector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### avatar_components.CombatEquipmentManager.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector2"
}

### avatar_components.CombatEquipmentManager.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### avatar_components.CombatEquipmentManager.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.CombatEquipmentManager.Vector3"
}

### avatar_components.CombatEquipmentManager._DebugFrontLine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_DebugFrontLine__onDeath", 
    "launch"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### avatar_components.CombatEquipmentManager._DebugFrontLine._DebugFrontLine__onDeath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager._DebugFrontLine"
}

### avatar_components.CombatEquipmentManager._DebugFrontLine.launch

- Kind: method
- Signature: (beginExplosionPos, endExplosionPos, areaWidth, velocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.CombatEquipmentManager._DebugFrontLine"
}

### avatar_components.CombatEquipmentManager._ENABLE_DEBUG_DRAW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### avatar_components.CombatEquipmentManager._ENABLE_DEBUG_LOG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### avatar_components.CombatEquipmentManager.round_py2_style

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### avatar_components.CombatEquipmentManager.viewvalues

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

- avatar_components.CombatEquipmentManager.CallbackDelayer — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CallbackDelayer — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CallbackDelayer — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CallbackDelayer.delayCallback (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CallbackDelayer — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CallbackDelayer.destroy (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CallbackDelayer — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CallbackDelayer — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CallbackDelayer.stopCallback (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CombatEquipmentManager._CombatEquipmentManager__calcBombsDistribution (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CombatEquipmentManager._CombatEquipmentManager__delayedAreaDestroy (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CombatEquipmentManager._CombatEquipmentManager__showMarkerCallback (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CombatEquipmentManager._CombatEquipmentManager__triggerOnCombatEquipmentShot (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CombatEquipmentManager.createEquipmentSelectedArea (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CombatEquipmentManager.handleKey (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CombatEquipmentManager.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CombatEquipmentManager.onBecomePlayer (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CombatEquipmentManager.onCombatEquipmentShotLaunched (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CombatEquipmentManager.onSmoke (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CombatEquipmentManager.setEquipmentApplicationPoint (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CombatEquipmentManager.setGUIVisible (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CombatEquipmentManager.setVFXVisible (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CombatEquipmentManager.showCarpetBombing (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CombatEquipmentManager.showHittingArea (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CombatEquipmentManager.testArtyStrike (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — DECLARES_METHOD → avatar_components.CombatEquipmentManager.CombatEquipmentManager.updatePlaneTrajectory (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.CombatEquipmentManager.lastSmokeInfo (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.CombatEquipmentManager — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.exit (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.getCtx (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.start (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.stop (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_METHOD → avatar_components.CombatEquipmentManager.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.IBattleSessionProvider.battleCache (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.IBattleSessionProvider.dynamic (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.IBattleSessionProvider.invitations (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.IBattleSessionProvider.shared (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.CombatEquipmentManager.SmokeScreen — DECLARES_METHOD → avatar_components.CombatEquipmentManager.SmokeScreen._SmokeScreen__loadSmokeScreen (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.SmokeScreen — DECLARES_METHOD → avatar_components.CombatEquipmentManager.SmokeScreen._SmokeScreen__stopSmokeScreen (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.SmokeScreen — DECLARES_METHOD → avatar_components.CombatEquipmentManager.SmokeScreen.enableSmokePostEffect (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.SmokeScreen — DECLARES_METHOD → avatar_components.CombatEquipmentManager.SmokeScreen.stop (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.SmokeScreen — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.CombatEquipmentManager.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector2.angle (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector2.cross2D (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector2.distSqrTo (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector2.distTo (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector2.dot (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector2.flatDistSqrTo (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector2.flatDistTo (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector2.getVector (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector2.list (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector2.normalise (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector2.scale (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector2.set (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector2.setPitchYaw (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector2.setVector (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector2.signedAngle (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector2.tuple (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.Vector2.isReference (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.Vector2.length (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.Vector2.lengthSquared (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.Vector2.x (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector2 — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.Vector2.y (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector3.angle (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector3.cross2D (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector3.distSqrTo (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector3.distTo (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector3.dot (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector3.flatDistSqrTo (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector3.flatDistTo (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector3.getVector (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector3.isZero (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector3.list (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector3.normalise (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector3.scale (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector3.set (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector3.setPitchYaw (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector3.setVector (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector3.signedAngle (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_METHOD → avatar_components.CombatEquipmentManager.Vector3.tuple (Runtime class dictionary)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.Vector3.isReference (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.Vector3.length (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.Vector3.lengthSquared (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.Vector3.pitch (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.Vector3.x (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.Vector3.y (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.Vector3.yaw (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector3 — DECLARES_PROPERTY → avatar_components.CombatEquipmentManager.Vector3.z (Runtime property descriptor)
- avatar_components.CombatEquipmentManager.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- avatar_components.CombatEquipmentManager._DebugFrontLine — DECLARES_METHOD → avatar_components.CombatEquipmentManager._DebugFrontLine._DebugFrontLine__onDeath (Runtime class dictionary)
- avatar_components.CombatEquipmentManager._DebugFrontLine — DECLARES_METHOD → avatar_components.CombatEquipmentManager._DebugFrontLine.launch (Runtime class dictionary)
- avatar_components.CombatEquipmentManager._DebugFrontLine — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- avatar_components.CombatEquipmentManager — IMPORTS → BattleReplay (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager — IMPORTS → BigWorld (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager — IMPORTS → BombersWing (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager — IMPORTS → CombatSelectedArea (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager — IMPORTS → Flock (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager — IMPORTS → SoundGroups (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager — IMPORTS → functools (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager — IMPORTS → helpers (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager — IMPORTS → items.vehicles (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager — IMPORTS → math (Runtime module namespace reference)
- avatar_components.CombatEquipmentManager — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:33Z | runtime_introspection | Read-only REPL inventory: 127 symbols and 131 relationships.
