# VehicleGunRotator runtime API

- Module: VehicleGunRotator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:32Z
- Symbols: 161
- Resources: 0

## Runtime symbols

### VehicleGunRotator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "AIMING_MODE", 
    "AimingSystems", 
    "BattleReplay", 
    "BigWorld", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "FEEDBACK_EVENT_ID", 
    "GunMarkerInfo", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "Math", 
    "MatrixAnimator", 
    "SERVER_TICK_LENGTH", 
    "VEHICLE_SIEGE_STATE", 
    "VehicleGunRotator", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "calcGunPitchCorrection", 
    "calcPitchLimitsFromDesc", 
    "dependency", 
    "division", 
    "fmod", 
    "getLocalAimPoint", 
    "getShotAngles", 
    "getVehicleMechanicComponent", 
    "lrange", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "partial", 
    "pi", 
    "weakref"
  ]
}

### VehicleGunRotator.AIMING_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "SHOOTING", 
    "TARGET_LOCK", 
    "USER_DISABLED"
  ], 
  "bases": []
}

### VehicleGunRotator.DEFAULT_GUN_INSTALLATION_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VehicleGunRotator.FEEDBACK_EVENT_ID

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

### VehicleGunRotator.GunMarkerInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GunMarkerInfo(gunInstallationIndex, gunIndex, position, direction, size, dualAccSize, sizeOffset, collData)

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "collData", 
    "direction", 
    "dualAccSize", 
    "gunIndex", 
    "gunInstallationIndex", 
    "position", 
    "size", 
    "sizeOffset"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VehicleGunRotator.GunMarkerInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

### VehicleGunRotator.GunMarkerInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GunMarkerInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

### VehicleGunRotator.GunMarkerInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GunMarkerInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

### VehicleGunRotator.GunMarkerInfo.collData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

### VehicleGunRotator.GunMarkerInfo.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

### VehicleGunRotator.GunMarkerInfo.dualAccSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

### VehicleGunRotator.GunMarkerInfo.gunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

### VehicleGunRotator.GunMarkerInfo.gunInstallationIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

### VehicleGunRotator.GunMarkerInfo.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

### VehicleGunRotator.GunMarkerInfo.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

### VehicleGunRotator.GunMarkerInfo.sizeOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

### VehicleGunRotator.IBattleSessionProvider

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

### VehicleGunRotator.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

### VehicleGunRotator.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleGunRotator.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

### VehicleGunRotator.MatrixAnimator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "matrix", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleGunRotator.MatrixAnimator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.MatrixAnimator"
}

### VehicleGunRotator.MatrixAnimator.matrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.MatrixAnimator"
}

### VehicleGunRotator.MatrixAnimator.update

- Kind: method
- Signature: (self, matrix, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.MatrixAnimator"
}

### VehicleGunRotator.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### VehicleGunRotator.VEHICLE_SIEGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

### VehicleGunRotator.VEHICLE_SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VEHICLE_SIEGE_STATE"
}

### VehicleGunRotator.VEHICLE_SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VEHICLE_SIEGE_STATE"
}

### VehicleGunRotator.VEHICLE_SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VEHICLE_SIEGE_STATE"
}

### VehicleGunRotator.VehicleGunRotator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 82, 
  "attribute_names": [
    "ANGLE_EPS", 
    "USE_LOCK_PREDICTION", 
    "_VehicleGunRotator__AIMING_PERFECTION_DELAY", 
    "_VehicleGunRotator__AIMING_PERFECTION_RANGE", 
    "_VehicleGunRotator__INSUFFICIENT_TIME_DIFF", 
    "_VehicleGunRotator__MAX_TIME_DIFF", 
    "_VehicleGunRotator__ROTATION_TICK_LENGTH", 
    "_VehicleGunRotator__TURRET_YAW_ALLOWED_ERROR_CONST", 
    "_VehicleGunRotator__TURRET_YAW_ALLOWED_ERROR_FACTOR", 
    "_VehicleGunRotator__applyTurretYawLimits", 
    "_VehicleGunRotator__calcAngleBetweenShotPointAndMarker", 
    "_VehicleGunRotator__getCappedShotTargetInfo", 
    "_VehicleGunRotator__getGunInstallationShotsInfo", 
    "_VehicleGunRotator__getGunMarkerInfo", 
    "_VehicleGunRotator__getGunPitchLimits", 
    "_VehicleGunRotator__getGunStaticPitch", 
    "_VehicleGunRotator__getRotationWays", 
    "_VehicleGunRotator__getShotPosition", 
    "_VehicleGunRotator__getSupportMarkersInfo", 
    "_VehicleGunRotator__getTargetedEnemyForGun", 
    "_VehicleGunRotator__getTimeDiff", 
    "_VehicleGunRotator__getTurretStaticYaw", 
    "_VehicleGunRotator__getTurretYawLimits", 
    "_VehicleGunRotator__getTurretYawWithSpeedLimit", 
    "_VehicleGunRotator__isOutOfLimits", 
    "_VehicleGunRotator__onTick", 
    "_VehicleGunRotator__onVehicleFeedbackReceived", 
    "_VehicleGunRotator__rotate", 
    "_VehicleGunRotator__sessionProvider", 
    "_VehicleGunRotator__set_clientMode", 
    "_VehicleGunRotator__set_shotPointSourceFunctor", 
    "_VehicleGunRotator__set_showServerMarker", 
    "_VehicleGunRotator__set_targetLastShotPoint", 
    "_VehicleGunRotator__shotPointSourceFunctor_Default", 
    "_VehicleGunRotator__stopTrackingWithPerfection", 
    "_VehicleGunRotator__syncWithServerTurretYaw", 
    "_VehicleGunRotator__trackPointOnServer", 
    "_VehicleGunRotator__updateGunMarker", 
    "_VehicleGunRotator__updateGunMatrix", 
    "_VehicleGunRotator__updateShotPointOnServer", 
    "_VehicleGunRotator__updateTurretMatrix", 
    "applySettings", 
    "clientMode", 
    "destroy", 
    "dispersionAngle", 
    "fixShotPosition", 
    "forceGunParams", 
    "getAttachedVehicleID", 
    "getAvatarOwnVehicleStabilisedMatrix", 
    "getCurShotDispersionAngles", 
    "getCurShotPosition", 
    "getNextGunPitch", 
    "getNextTurretYaw", 
    "getShotParams", 
    "gunMatrix", 
    "gunPitch", 
    "lock", 
    "markerInfo", 
    "maxturretRotationSpeed", 
    "predictLockedTargetShotPoint", 
    "reset", 
    "setShotPosition", 
    "settingsCore", 
    "shotPointSourceFunctor", 
    "showServerMarker", 
    "start", 
    "stop", 
    "stopTrackingOnServer", 
    "switchActiveGun", 
    "targetLastShotPoint", 
    "turretMatrix", 
    "turretRotationSpeed", 
    "turretYaw", 
    "unFixShotPosition", 
    "update", 
    "updateMultiGunCollisionData", 
    "updateRotationAndGunMarker"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__applyTurretYawLimits

- Kind: method
- Signature: (self, diff, angle, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__calcAngleBetweenShotPointAndMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getCappedShotTargetInfo

- Kind: method
- Signature: (self, shotPos, shotVec, shotDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getGunInstallationShotsInfo

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getGunMarkerInfo

- Kind: method
- Signature: (self, shotPos, shotVec, dispersionAngles, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getGunPitchLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getGunStaticPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getRotationWays

- Kind: method
- Signature: (self, curAngle, shotAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getShotPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getSupportMarkersInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTargetedEnemyForGun

- Kind: method
- Signature: (self, gunShotPosition, excludeTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTimeDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretStaticYaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretYawLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretYawWithSpeedLimit

- Kind: method
- Signature: (self, angle, diff, limit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__isOutOfLimits

- Kind: method
- Signature: (self, angle, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__onTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__rotate

- Kind: method
- Signature: (self, shotPoint, timeDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__set_clientMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__set_shotPointSourceFunctor

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__set_showServerMarker

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__set_targetLastShotPoint

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__shotPointSourceFunctor_Default

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__stopTrackingWithPerfection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__syncWithServerTurretYaw

- Kind: method
- Signature: (self, turretYaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__trackPointOnServer

- Kind: method
- Signature: (self, shotPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__updateGunMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__updateGunMatrix

- Kind: method
- Signature: (self, pitch, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__updateShotPointOnServer

- Kind: method
- Signature: (self, shotPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__updateTurretMatrix

- Kind: method
- Signature: (self, yaw, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.clientMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.dispersionAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.fixShotPosition

- Kind: method
- Signature: (self, turretYaw, gunPitch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.forceGunParams

- Kind: method
- Signature: (self, turretYaw, gunPitch, dispAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.getAttachedVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.getAvatarOwnVehicleStabilisedMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.getCurShotDispersionAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.getCurShotPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.getNextGunPitch

- Kind: method
- Signature: (self, curAngle, shotAngle, timeDiff, angleLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.getNextTurretYaw

- Kind: method
- Signature: (self, curAngle, shotAngle, speedLimit, angleLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.getShotParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.gunMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.gunPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.lock

- Kind: method
- Signature: (self, isLocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.markerInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.maxturretRotationSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.predictLockedTargetShotPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.setShotPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.shotPointSourceFunctor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.showServerMarker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.stopTrackingOnServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.switchActiveGun

- Kind: method
- Signature: (self, activeGuns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.targetLastShotPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.turretMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.turretRotationSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.turretYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.unFixShotPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.update

- Kind: method
- Signature: (self, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.updateMultiGunCollisionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleGunRotator.updateRotationAndGunMarker

- Kind: method
- Signature: (self, shotPoint, timeDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

### VehicleGunRotator.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleGunRotator.calcGunPitchCorrection

- Kind: function
- Signature: (turretYaw, turretPitch, gunJointPitch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleGunRotator.calcPitchLimitsFromDesc

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleGunRotator.fmod

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

fmod(x, y)

Return fmod(x, y), according to platform C.  x % y may differ.

Attributes JSON:
{
  "callable": true
}

### VehicleGunRotator.getLocalAimPoint

- Kind: function
- Signature: (vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleGunRotator.getShotAngles

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleGunRotator.getVehicleMechanicComponent

- Kind: function
- Signature: (vehicle, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleGunRotator.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true
}

### VehicleGunRotator.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleGunRotator.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleGunRotator.pi

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VehicleGunRotator.FEEDBACK_EVENT_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleGunRotator.GunMarkerInfo — DECLARES_METHOD → VehicleGunRotator.GunMarkerInfo._asdict (Runtime class dictionary)
- VehicleGunRotator.GunMarkerInfo — DECLARES_METHOD → VehicleGunRotator.GunMarkerInfo._make (Runtime class dictionary)
- VehicleGunRotator.GunMarkerInfo — DECLARES_METHOD → VehicleGunRotator.GunMarkerInfo._replace (Runtime class dictionary)
- VehicleGunRotator.GunMarkerInfo — DECLARES_PROPERTY → VehicleGunRotator.GunMarkerInfo.collData (Runtime property descriptor)
- VehicleGunRotator.GunMarkerInfo — DECLARES_PROPERTY → VehicleGunRotator.GunMarkerInfo.direction (Runtime property descriptor)
- VehicleGunRotator.GunMarkerInfo — DECLARES_PROPERTY → VehicleGunRotator.GunMarkerInfo.dualAccSize (Runtime property descriptor)
- VehicleGunRotator.GunMarkerInfo — DECLARES_PROPERTY → VehicleGunRotator.GunMarkerInfo.gunIndex (Runtime property descriptor)
- VehicleGunRotator.GunMarkerInfo — DECLARES_PROPERTY → VehicleGunRotator.GunMarkerInfo.gunInstallationIndex (Runtime property descriptor)
- VehicleGunRotator.GunMarkerInfo — DECLARES_PROPERTY → VehicleGunRotator.GunMarkerInfo.position (Runtime property descriptor)
- VehicleGunRotator.GunMarkerInfo — DECLARES_PROPERTY → VehicleGunRotator.GunMarkerInfo.size (Runtime property descriptor)
- VehicleGunRotator.GunMarkerInfo — DECLARES_PROPERTY → VehicleGunRotator.GunMarkerInfo.sizeOffset (Runtime property descriptor)
- VehicleGunRotator.GunMarkerInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.exit (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.getCtx (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.start (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.stop (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_METHOD → VehicleGunRotator.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_PROPERTY → VehicleGunRotator.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_PROPERTY → VehicleGunRotator.IBattleSessionProvider.battleCache (Runtime property descriptor)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_PROPERTY → VehicleGunRotator.IBattleSessionProvider.dynamic (Runtime property descriptor)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_PROPERTY → VehicleGunRotator.IBattleSessionProvider.invitations (Runtime property descriptor)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_PROPERTY → VehicleGunRotator.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- VehicleGunRotator.IBattleSessionProvider — DECLARES_PROPERTY → VehicleGunRotator.IBattleSessionProvider.shared (Runtime property descriptor)
- VehicleGunRotator.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleGunRotator.ISettingsCore — DECLARES_METHOD → VehicleGunRotator.ISettingsCore.applySetting (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore — DECLARES_METHOD → VehicleGunRotator.ISettingsCore.applySettings (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore — DECLARES_METHOD → VehicleGunRotator.ISettingsCore.applyStorages (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore — DECLARES_METHOD → VehicleGunRotator.ISettingsCore.clear (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore — DECLARES_METHOD → VehicleGunRotator.ISettingsCore.clearStorages (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore — DECLARES_METHOD → VehicleGunRotator.ISettingsCore.confirmChanges (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore — DECLARES_METHOD → VehicleGunRotator.ISettingsCore.fini (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore — DECLARES_METHOD → VehicleGunRotator.ISettingsCore.getApplyMethod (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore — DECLARES_METHOD → VehicleGunRotator.ISettingsCore.getSetting (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore — DECLARES_METHOD → VehicleGunRotator.ISettingsCore.init (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore — DECLARES_METHOD → VehicleGunRotator.ISettingsCore.isSettingChanged (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore — DECLARES_METHOD → VehicleGunRotator.ISettingsCore.packSettings (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore — DECLARES_METHOD → VehicleGunRotator.ISettingsCore.previewSetting (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore — DECLARES_METHOD → VehicleGunRotator.ISettingsCore.revertSettings (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore — DECLARES_METHOD → VehicleGunRotator.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore — DECLARES_METHOD → VehicleGunRotator.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore — DECLARES_PROPERTY → VehicleGunRotator.ISettingsCore.interfaceScale (Runtime property descriptor)
- VehicleGunRotator.ISettingsCore — DECLARES_PROPERTY → VehicleGunRotator.ISettingsCore.isReady (Runtime property descriptor)
- VehicleGunRotator.ISettingsCore — DECLARES_PROPERTY → VehicleGunRotator.ISettingsCore.options (Runtime property descriptor)
- VehicleGunRotator.ISettingsCore — DECLARES_PROPERTY → VehicleGunRotator.ISettingsCore.serverSettings (Runtime property descriptor)
- VehicleGunRotator.ISettingsCore — DECLARES_PROPERTY → VehicleGunRotator.ISettingsCore.storages (Runtime property descriptor)
- VehicleGunRotator.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleGunRotator.MatrixAnimator — DECLARES_METHOD → VehicleGunRotator.MatrixAnimator.destroy (Runtime class dictionary)
- VehicleGunRotator.MatrixAnimator — DECLARES_METHOD → VehicleGunRotator.MatrixAnimator.update (Runtime class dictionary)
- VehicleGunRotator.MatrixAnimator — DECLARES_PROPERTY → VehicleGunRotator.MatrixAnimator.matrix (Runtime property descriptor)
- VehicleGunRotator.MatrixAnimator — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleGunRotator.VEHICLE_SIEGE_STATE — DECLARES_METHOD → VehicleGunRotator.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- VehicleGunRotator.VEHICLE_SIEGE_STATE — DECLARES_METHOD → VehicleGunRotator.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- VehicleGunRotator.VEHICLE_SIEGE_STATE — DECLARES_METHOD → VehicleGunRotator.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__applyTurretYawLimits (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__calcAngleBetweenShotPointAndMarker (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getCappedShotTargetInfo (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getGunInstallationShotsInfo (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getGunMarkerInfo (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getGunPitchLimits (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getGunStaticPitch (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getRotationWays (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getShotPosition (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getSupportMarkersInfo (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTargetedEnemyForGun (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTimeDiff (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretStaticYaw (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretYawLimits (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretYawWithSpeedLimit (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__isOutOfLimits (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__onTick (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__onVehicleFeedbackReceived (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__rotate (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__set_clientMode (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__set_shotPointSourceFunctor (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__set_showServerMarker (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__set_targetLastShotPoint (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__shotPointSourceFunctor_Default (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__stopTrackingWithPerfection (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__syncWithServerTurretYaw (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__trackPointOnServer (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__updateGunMarker (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__updateGunMatrix (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__updateShotPointOnServer (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__updateTurretMatrix (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.applySettings (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.destroy (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.fixShotPosition (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.forceGunParams (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.getAttachedVehicleID (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.getAvatarOwnVehicleStabilisedMatrix (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.getCurShotDispersionAngles (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.getCurShotPosition (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.getNextGunPitch (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.getNextTurretYaw (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.getShotParams (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.lock (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.predictLockedTargetShotPoint (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.reset (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.setShotPosition (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.start (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.stop (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.stopTrackingOnServer (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.switchActiveGun (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.unFixShotPosition (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.update (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.updateMultiGunCollisionData (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleGunRotator.VehicleGunRotator.updateRotationAndGunMarker (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleGunRotator.VehicleGunRotator.clientMode (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleGunRotator.VehicleGunRotator.dispersionAngle (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleGunRotator.VehicleGunRotator.gunMatrix (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleGunRotator.VehicleGunRotator.gunPitch (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleGunRotator.VehicleGunRotator.markerInfo (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleGunRotator.VehicleGunRotator.maxturretRotationSpeed (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleGunRotator.VehicleGunRotator.shotPointSourceFunctor (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleGunRotator.VehicleGunRotator.showServerMarker (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleGunRotator.VehicleGunRotator.targetLastShotPoint (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleGunRotator.VehicleGunRotator.turretMatrix (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleGunRotator.VehicleGunRotator.turretRotationSpeed (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleGunRotator.VehicleGunRotator.turretYaw (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleGunRotator.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleGunRotator.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleGunRotator — IMPORTS → AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- VehicleGunRotator — IMPORTS → BattleReplay (Runtime module namespace reference)
- VehicleGunRotator — IMPORTS → BigWorld (Runtime module namespace reference)
- VehicleGunRotator — IMPORTS → Math (Runtime module namespace reference)
- VehicleGunRotator — IMPORTS → helpers.dependency (Runtime module namespace reference)
- VehicleGunRotator — IMPORTS → math (Runtime module namespace reference)
- VehicleGunRotator — IMPORTS → math_utils (Runtime module namespace reference)
- VehicleGunRotator — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:32Z | runtime_introspection | Read-only REPL inventory: 161 symbols and 155 relationships.
