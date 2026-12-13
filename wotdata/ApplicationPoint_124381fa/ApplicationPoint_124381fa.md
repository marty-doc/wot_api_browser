# ApplicationPoint runtime API

- Module: ApplicationPoint
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:06Z
- Symbols: 137
- Resources: 0

## Runtime symbols

### ApplicationPoint

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AoeEffects", 
    "ApplicationPoint", 
    "AreaShow", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "CombatSelectedArea", 
    "EffectRunner", 
    "FEEDBACK_EVENT_ID", 
    "GRAPHICS", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "List", 
    "Math", 
    "OmniLightComponent", 
    "SoundGroups", 
    "_ApplicationPointEffect", 
    "_Comp7ApplicationPointEffect", 
    "_Comp7IlluminationFlareApplicationPointEffect", 
    "_Comp7ReconApplicationPointEffect", 
    "_Comp7RedLineApplicationPointEffect", 
    "_EQUIPMENT_APPLICATION_POINTS", 
    "_PoiArtilleryAoeApplicationPointEffect", 
    "_equipmentEffectFactory", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "division", 
    "math", 
    "math_utils", 
    "vehicles", 
    "weakref"
  ]
}

### ApplicationPoint.AoeEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTION", 
    "POSTSTART", 
    "START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ApplicationPoint.ApplicationPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "areaColor", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "prerequisites"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### ApplicationPoint.ApplicationPoint.areaColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.ApplicationPoint"
}

### ApplicationPoint.ApplicationPoint.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ApplicationPoint"
}

### ApplicationPoint.ApplicationPoint.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ApplicationPoint"
}

### ApplicationPoint.ApplicationPoint.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ApplicationPoint"
}

### ApplicationPoint.AreaShow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALWAYS", 
    "BEFORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ApplicationPoint.CallbackDelayer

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

### ApplicationPoint.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.CallbackDelayer"
}

### ApplicationPoint.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.CallbackDelayer"
}

### ApplicationPoint.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.CallbackDelayer"
}

### ApplicationPoint.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.CallbackDelayer"
}

### ApplicationPoint.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.CallbackDelayer"
}

### ApplicationPoint.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.CallbackDelayer"
}

### ApplicationPoint.EffectRunner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "GRAVITY", 
    "MAX_SHOTS", 
    "RAY_CAST_HEIGHT", 
    "SHELL_VELOCITY", 
    "SHOT_HEIGHT", 
    "_play", 
    "areaColor", 
    "playEffect", 
    "prerequisites"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ApplicationPoint.EffectRunner._play

- Kind: method
- Signature: (self, playID, effect, targetPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.EffectRunner"
}

### ApplicationPoint.EffectRunner.areaColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.EffectRunner"
}

### ApplicationPoint.EffectRunner.playEffect

- Kind: method
- Signature: (self, effectType, position, radius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.EffectRunner"
}

### ApplicationPoint.EffectRunner.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.EffectRunner"
}

### ApplicationPoint.FEEDBACK_EVENT_ID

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

### ApplicationPoint.GRAPHICS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "BORDERLESS_SIZE", 
    "BRIGHTNESS_CORRECTION", 
    "COLOR_BLIND", 
    "COLOR_FILTER_IMAGES", 
    "COLOR_FILTER_INTENSITY", 
    "COLOR_FILTER_SETTING", 
    "COLOR_GRADING_TECHNIQUE", 
    "CONTRAST_CORRECTION", 
    "CUSTOM_AA_MODE", 
    "DECOR_LEVEL", 
    "DRR_AUTOSCALER_ENABLED", 
    "DYNAMIC_FOV_ENABLED", 
    "DYNAMIC_RENDERER", 
    "EFFECTS_QUALITY", 
    "FAR_PLANE", 
    "FLORA_QUALITY", 
    "FOV", 
    "GAMMA_SETTING", 
    "GRAPHICS_QUALITY_HD_SD", 
    "GRAPHICS_QUALITY_HD_SD_HIGH", 
    "GRAPHICS_SETTINGS_LIST", 
    "HAVOK_ENABLED", 
    "HAVOK_QUALITY", 
    "IGB_HARDWARE_ACCELERATION", 
    "INCREASE_EFFECTS_CONTRAST_ENABLED", 
    "INTERFACE_SCALE", 
    "IS_SD_QUALITY", 
    "LIGHTING_QUALITY", 
    "MONITOR", 
    "MOTION_BLUR_QUALITY", 
    "MSAA_QUALITY", 
    "NATIVE_RESOLUTION", 
    "OBJECT_LOD", 
    "POST_PROCESSING_QUALITY", 
    "PRESETS", 
    "QUALITY_PRESET", 
    "REFRESH_RATE", 
    "RENDER_PIPELINE", 
    "RENDER_PIPELINE_QUALITY", 
    "RESOLUTION", 
    "SATURATION_CORRECTON", 
    "SEMITRANSPARENT_LEAVES_ENABLED", 
    "SHADER_DEBUG", 
    "SHADOWS_QUALITY", 
    "SHOW_PREBATTLE_HIGHLIGHTS", 
    "SNIPER_MODE_EFFECTS_QUALITY", 
    "SNIPER_MODE_GRASS_ENABLED", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_MODE_TERRAIN_TESSELLATION_ENABLED", 
    "SPEEDTREE_QUALITY", 
    "TERRAIN_QUALITY", 
    "TERRAIN_TESSELLATION_ENABLED", 
    "TESSELLATION_SUPPORTED", 
    "TEXTURE_QUALITY", 
    "TRACK_PHYSICS_QUALITY", 
    "TRIPLE_BUFFERED", 
    "VEHICLE_DUST_ENABLED", 
    "VEHICLE_TRACES_ENABLED", 
    "VERTICAL_SYNC", 
    "VIDEO_MODE", 
    "VISIBILITY_TUNNEL", 
    "WATER_QUALITY", 
    "WINDOW_MODE", 
    "WINDOW_SIZE", 
    "getColorSettings", 
    "getCustomColorSettings", 
    "getScreenConstants", 
    "presets"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### ApplicationPoint.GRAPHICS.getColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.GRAPHICS"
}

### ApplicationPoint.GRAPHICS.getCustomColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.GRAPHICS"
}

### ApplicationPoint.GRAPHICS.getScreenConstants

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.GRAPHICS"
}

### ApplicationPoint.IBattleSessionProvider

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

### ApplicationPoint.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

### ApplicationPoint.ISettingsCore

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

### ApplicationPoint.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

### ApplicationPoint.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### ApplicationPoint.OmniLightComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "updateOuterRadius"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### ApplicationPoint.OmniLightComponent.updateOuterRadius

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

updateOuterRadius(self: LightComponents.OmniLightComponent, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "ApplicationPoint.OmniLightComponent"
}

### ApplicationPoint._ApplicationPointEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_entity", 
    "_equipment", 
    "areaColor", 
    "equipment", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ApplicationPoint._ApplicationPointEffect.areaColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint._ApplicationPointEffect"
}

### ApplicationPoint._ApplicationPointEffect.equipment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint._ApplicationPointEffect"
}

### ApplicationPoint._ApplicationPointEffect.onEnterWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._ApplicationPointEffect"
}

### ApplicationPoint._ApplicationPointEffect.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._ApplicationPointEffect"
}

### ApplicationPoint._Comp7ApplicationPointEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_VIEW_STATE_DURATION", 
    "_clearArea", 
    "_clearMarker", 
    "_createArea", 
    "_createMarker", 
    "_getAreaDuration", 
    "_getEndTime", 
    "_getFeedbackEventId", 
    "_getRadius", 
    "_getViewStateDuration", 
    "_guiSessionProvider", 
    "_isEnded", 
    "_isEnemy", 
    "_isVisible", 
    "_onAreaGOLoaded", 
    "_updateCoordinates", 
    "_updateViewState", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "ApplicationPoint._ApplicationPointEffect"
  ]
}

### ApplicationPoint._Comp7ApplicationPointEffect._clearArea

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

### ApplicationPoint._Comp7ApplicationPointEffect._clearMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

### ApplicationPoint._Comp7ApplicationPointEffect._createArea

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

### ApplicationPoint._Comp7ApplicationPointEffect._createMarker

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

### ApplicationPoint._Comp7ApplicationPointEffect._getAreaDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

### ApplicationPoint._Comp7ApplicationPointEffect._getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

### ApplicationPoint._Comp7ApplicationPointEffect._getFeedbackEventId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

### ApplicationPoint._Comp7ApplicationPointEffect._getRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

### ApplicationPoint._Comp7ApplicationPointEffect._getViewStateDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

### ApplicationPoint._Comp7ApplicationPointEffect._isEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

### ApplicationPoint._Comp7ApplicationPointEffect._isEnemy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

### ApplicationPoint._Comp7ApplicationPointEffect._isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

### ApplicationPoint._Comp7ApplicationPointEffect._onAreaGOLoaded

- Kind: method
- Signature: (self, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

### ApplicationPoint._Comp7ApplicationPointEffect._updateCoordinates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

### ApplicationPoint._Comp7ApplicationPointEffect._updateViewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

### ApplicationPoint._Comp7ApplicationPointEffect.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

### ApplicationPoint._Comp7ApplicationPointEffect.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_APPLY_SOUND_ALLY", 
    "_APPLY_SOUND_ENEMY", 
    "_APPLY_SOUND_SELF", 
    "_END_EFFECT_OFFSET", 
    "_START_EFFECT_TIME", 
    "_activatePrefab", 
    "_clearArea", 
    "_clearMarker", 
    "_createMarker", 
    "_getAreaDuration", 
    "_getRadius", 
    "_getViewStateDuration", 
    "_isVisible", 
    "_onAreaGOLoaded", 
    "_playApplySound", 
    "_settingsCore", 
    "_showDelayedPrefab", 
    "_updateTransformTick", 
    "_updateViewState", 
    "areaColor", 
    "onEnterWorld"
  ], 
  "bases": [
    "ApplicationPoint._Comp7ApplicationPointEffect"
  ]
}

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._activatePrefab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._clearArea

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._clearMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._createMarker

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._getAreaDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._getRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._getViewStateDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._onAreaGOLoaded

- Kind: method
- Signature: (self, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._playApplySound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._showDelayedPrefab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._updateTransformTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._updateViewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect.areaColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

### ApplicationPoint._Comp7ReconApplicationPointEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_COMP7_RECON_MARKER", 
    "_VIEW_STATE_DURATION", 
    "_clearMarker", 
    "_createMarker", 
    "_getFeedbackEventId"
  ], 
  "bases": [
    "ApplicationPoint._Comp7ApplicationPointEffect"
  ]
}

### ApplicationPoint._Comp7ReconApplicationPointEffect._clearMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ReconApplicationPointEffect"
}

### ApplicationPoint._Comp7ReconApplicationPointEffect._createMarker

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ReconApplicationPointEffect"
}

### ApplicationPoint._Comp7ReconApplicationPointEffect._getFeedbackEventId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7ReconApplicationPointEffect"
}

### ApplicationPoint._Comp7RedLineApplicationPointEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_VIEW_STATE_DURATION", 
    "_createMarker", 
    "_getFeedbackEventId", 
    "_playEffect", 
    "onEnterWorld"
  ], 
  "bases": [
    "ApplicationPoint._Comp7ApplicationPointEffect", 
    "AreaOfEffect.EffectRunner"
  ]
}

### ApplicationPoint._Comp7RedLineApplicationPointEffect._createMarker

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7RedLineApplicationPointEffect"
}

### ApplicationPoint._Comp7RedLineApplicationPointEffect._getFeedbackEventId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7RedLineApplicationPointEffect"
}

### ApplicationPoint._Comp7RedLineApplicationPointEffect._playEffect

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7RedLineApplicationPointEffect"
}

### ApplicationPoint._Comp7RedLineApplicationPointEffect.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._Comp7RedLineApplicationPointEffect"
}

### ApplicationPoint._PoiArtilleryAoeApplicationPointEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getRadius"
  ], 
  "bases": [
    "ApplicationPoint._Comp7RedLineApplicationPointEffect"
  ]
}

### ApplicationPoint._PoiArtilleryAoeApplicationPointEffect._getRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ApplicationPoint._PoiArtilleryAoeApplicationPointEffect"
}

### ApplicationPoint._equipmentEffectFactory

- Kind: function
- Signature: (entity)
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

- ApplicationPoint.AoeEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- ApplicationPoint.ApplicationPoint — DECLARES_METHOD → ApplicationPoint.ApplicationPoint.onEnterWorld (Runtime class dictionary)
- ApplicationPoint.ApplicationPoint — DECLARES_METHOD → ApplicationPoint.ApplicationPoint.onLeaveWorld (Runtime class dictionary)
- ApplicationPoint.ApplicationPoint — DECLARES_METHOD → ApplicationPoint.ApplicationPoint.prerequisites (Runtime class dictionary)
- ApplicationPoint.ApplicationPoint — DECLARES_PROPERTY → ApplicationPoint.ApplicationPoint.areaColor (Runtime property descriptor)
- ApplicationPoint.ApplicationPoint — INHERITS → BigWorld.Entity (Runtime class __bases__)
- ApplicationPoint.AreaShow — INHERITS → __builtin__.object (Runtime class __bases__)
- ApplicationPoint.CallbackDelayer — DECLARES_METHOD → ApplicationPoint.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- ApplicationPoint.CallbackDelayer — DECLARES_METHOD → ApplicationPoint.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- ApplicationPoint.CallbackDelayer — DECLARES_METHOD → ApplicationPoint.CallbackDelayer.delayCallback (Runtime class dictionary)
- ApplicationPoint.CallbackDelayer — DECLARES_METHOD → ApplicationPoint.CallbackDelayer.destroy (Runtime class dictionary)
- ApplicationPoint.CallbackDelayer — DECLARES_METHOD → ApplicationPoint.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- ApplicationPoint.CallbackDelayer — DECLARES_METHOD → ApplicationPoint.CallbackDelayer.stopCallback (Runtime class dictionary)
- ApplicationPoint.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- ApplicationPoint.EffectRunner — DECLARES_METHOD → ApplicationPoint.EffectRunner._play (Runtime class dictionary)
- ApplicationPoint.EffectRunner — DECLARES_METHOD → ApplicationPoint.EffectRunner.playEffect (Runtime class dictionary)
- ApplicationPoint.EffectRunner — DECLARES_METHOD → ApplicationPoint.EffectRunner.prerequisites (Runtime class dictionary)
- ApplicationPoint.EffectRunner — DECLARES_PROPERTY → ApplicationPoint.EffectRunner.areaColor (Runtime property descriptor)
- ApplicationPoint.EffectRunner — INHERITS → __builtin__.object (Runtime class __bases__)
- ApplicationPoint.FEEDBACK_EVENT_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- ApplicationPoint.GRAPHICS — DECLARES_METHOD → ApplicationPoint.GRAPHICS.getColorSettings (Runtime class dictionary)
- ApplicationPoint.GRAPHICS — DECLARES_METHOD → ApplicationPoint.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- ApplicationPoint.GRAPHICS — DECLARES_METHOD → ApplicationPoint.GRAPHICS.getScreenConstants (Runtime class dictionary)
- ApplicationPoint.GRAPHICS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.exit (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.getCtx (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.start (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.stop (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_METHOD → ApplicationPoint.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider — DECLARES_PROPERTY → ApplicationPoint.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- ApplicationPoint.IBattleSessionProvider — DECLARES_PROPERTY → ApplicationPoint.IBattleSessionProvider.battleCache (Runtime property descriptor)
- ApplicationPoint.IBattleSessionProvider — DECLARES_PROPERTY → ApplicationPoint.IBattleSessionProvider.dynamic (Runtime property descriptor)
- ApplicationPoint.IBattleSessionProvider — DECLARES_PROPERTY → ApplicationPoint.IBattleSessionProvider.invitations (Runtime property descriptor)
- ApplicationPoint.IBattleSessionProvider — DECLARES_PROPERTY → ApplicationPoint.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- ApplicationPoint.IBattleSessionProvider — DECLARES_PROPERTY → ApplicationPoint.IBattleSessionProvider.shared (Runtime property descriptor)
- ApplicationPoint.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- ApplicationPoint.ISettingsCore — DECLARES_METHOD → ApplicationPoint.ISettingsCore.applySetting (Runtime class dictionary)
- ApplicationPoint.ISettingsCore — DECLARES_METHOD → ApplicationPoint.ISettingsCore.applySettings (Runtime class dictionary)
- ApplicationPoint.ISettingsCore — DECLARES_METHOD → ApplicationPoint.ISettingsCore.applyStorages (Runtime class dictionary)
- ApplicationPoint.ISettingsCore — DECLARES_METHOD → ApplicationPoint.ISettingsCore.clear (Runtime class dictionary)
- ApplicationPoint.ISettingsCore — DECLARES_METHOD → ApplicationPoint.ISettingsCore.clearStorages (Runtime class dictionary)
- ApplicationPoint.ISettingsCore — DECLARES_METHOD → ApplicationPoint.ISettingsCore.confirmChanges (Runtime class dictionary)
- ApplicationPoint.ISettingsCore — DECLARES_METHOD → ApplicationPoint.ISettingsCore.fini (Runtime class dictionary)
- ApplicationPoint.ISettingsCore — DECLARES_METHOD → ApplicationPoint.ISettingsCore.getApplyMethod (Runtime class dictionary)
- ApplicationPoint.ISettingsCore — DECLARES_METHOD → ApplicationPoint.ISettingsCore.getSetting (Runtime class dictionary)
- ApplicationPoint.ISettingsCore — DECLARES_METHOD → ApplicationPoint.ISettingsCore.init (Runtime class dictionary)
- ApplicationPoint.ISettingsCore — DECLARES_METHOD → ApplicationPoint.ISettingsCore.isSettingChanged (Runtime class dictionary)
- ApplicationPoint.ISettingsCore — DECLARES_METHOD → ApplicationPoint.ISettingsCore.packSettings (Runtime class dictionary)
- ApplicationPoint.ISettingsCore — DECLARES_METHOD → ApplicationPoint.ISettingsCore.previewSetting (Runtime class dictionary)
- ApplicationPoint.ISettingsCore — DECLARES_METHOD → ApplicationPoint.ISettingsCore.revertSettings (Runtime class dictionary)
- ApplicationPoint.ISettingsCore — DECLARES_METHOD → ApplicationPoint.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- ApplicationPoint.ISettingsCore — DECLARES_METHOD → ApplicationPoint.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- ApplicationPoint.ISettingsCore — DECLARES_PROPERTY → ApplicationPoint.ISettingsCore.interfaceScale (Runtime property descriptor)
- ApplicationPoint.ISettingsCore — DECLARES_PROPERTY → ApplicationPoint.ISettingsCore.isReady (Runtime property descriptor)
- ApplicationPoint.ISettingsCore — DECLARES_PROPERTY → ApplicationPoint.ISettingsCore.options (Runtime property descriptor)
- ApplicationPoint.ISettingsCore — DECLARES_PROPERTY → ApplicationPoint.ISettingsCore.serverSettings (Runtime property descriptor)
- ApplicationPoint.ISettingsCore — DECLARES_PROPERTY → ApplicationPoint.ISettingsCore.storages (Runtime property descriptor)
- ApplicationPoint.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- ApplicationPoint.List — INHERITS → __builtin__.list (Runtime class __bases__)
- ApplicationPoint.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- ApplicationPoint.OmniLightComponent — DECLARES_METHOD → ApplicationPoint.OmniLightComponent.updateOuterRadius (Runtime class dictionary)
- ApplicationPoint.OmniLightComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- ApplicationPoint._ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._ApplicationPointEffect.onEnterWorld (Runtime class dictionary)
- ApplicationPoint._ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._ApplicationPointEffect.onLeaveWorld (Runtime class dictionary)
- ApplicationPoint._ApplicationPointEffect — DECLARES_PROPERTY → ApplicationPoint._ApplicationPointEffect.areaColor (Runtime property descriptor)
- ApplicationPoint._ApplicationPointEffect — DECLARES_PROPERTY → ApplicationPoint._ApplicationPointEffect.equipment (Runtime property descriptor)
- ApplicationPoint._ApplicationPointEffect — INHERITS → __builtin__.object (Runtime class __bases__)
- ApplicationPoint._Comp7ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ApplicationPointEffect._clearArea (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ApplicationPointEffect._clearMarker (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ApplicationPointEffect._createArea (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ApplicationPointEffect._createMarker (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ApplicationPointEffect._getAreaDuration (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ApplicationPointEffect._getEndTime (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ApplicationPointEffect._getFeedbackEventId (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ApplicationPointEffect._getRadius (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ApplicationPointEffect._getViewStateDuration (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ApplicationPointEffect._isEnded (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ApplicationPointEffect._isEnemy (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ApplicationPointEffect._isVisible (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ApplicationPointEffect._onAreaGOLoaded (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ApplicationPointEffect._updateCoordinates (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ApplicationPointEffect._updateViewState (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ApplicationPointEffect.onEnterWorld (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ApplicationPointEffect.onLeaveWorld (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect — INHERITS → ApplicationPoint._ApplicationPointEffect (Runtime class __bases__)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._activatePrefab (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._clearArea (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._clearMarker (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._createMarker (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._getAreaDuration (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._getRadius (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._getViewStateDuration (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._isVisible (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._onAreaGOLoaded (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._playApplySound (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._showDelayedPrefab (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._updateTransformTick (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._updateViewState (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect.onEnterWorld (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect — DECLARES_PROPERTY → ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect.areaColor (Runtime property descriptor)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect — INHERITS → ApplicationPoint._Comp7ApplicationPointEffect (Runtime class __bases__)
- ApplicationPoint._Comp7ReconApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ReconApplicationPointEffect._clearMarker (Runtime class dictionary)
- ApplicationPoint._Comp7ReconApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ReconApplicationPointEffect._createMarker (Runtime class dictionary)
- ApplicationPoint._Comp7ReconApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7ReconApplicationPointEffect._getFeedbackEventId (Runtime class dictionary)
- ApplicationPoint._Comp7ReconApplicationPointEffect — INHERITS → ApplicationPoint._Comp7ApplicationPointEffect (Runtime class __bases__)
- ApplicationPoint._Comp7RedLineApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7RedLineApplicationPointEffect._createMarker (Runtime class dictionary)
- ApplicationPoint._Comp7RedLineApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7RedLineApplicationPointEffect._getFeedbackEventId (Runtime class dictionary)
- ApplicationPoint._Comp7RedLineApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7RedLineApplicationPointEffect._playEffect (Runtime class dictionary)
- ApplicationPoint._Comp7RedLineApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._Comp7RedLineApplicationPointEffect.onEnterWorld (Runtime class dictionary)
- ApplicationPoint._Comp7RedLineApplicationPointEffect — INHERITS → ApplicationPoint._Comp7ApplicationPointEffect (Runtime class __bases__)
- ApplicationPoint._Comp7RedLineApplicationPointEffect — INHERITS → AreaOfEffect.EffectRunner (Runtime class __bases__)
- ApplicationPoint._PoiArtilleryAoeApplicationPointEffect — DECLARES_METHOD → ApplicationPoint._PoiArtilleryAoeApplicationPointEffect._getRadius (Runtime class dictionary)
- ApplicationPoint._PoiArtilleryAoeApplicationPointEffect — INHERITS → ApplicationPoint._Comp7RedLineApplicationPointEffect (Runtime class __bases__)
- ApplicationPoint — IMPORTS → BigWorld (Runtime module namespace reference)
- ApplicationPoint — IMPORTS → CGF (Runtime module namespace reference)
- ApplicationPoint — IMPORTS → CombatSelectedArea (Runtime module namespace reference)
- ApplicationPoint — IMPORTS → Math (Runtime module namespace reference)
- ApplicationPoint — IMPORTS → SoundGroups (Runtime module namespace reference)
- ApplicationPoint — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- ApplicationPoint — IMPORTS → helpers.dependency (Runtime module namespace reference)
- ApplicationPoint — IMPORTS → items.vehicles (Runtime module namespace reference)
- ApplicationPoint — IMPORTS → math (Runtime module namespace reference)
- ApplicationPoint — IMPORTS → math_utils (Runtime module namespace reference)
- ApplicationPoint — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:27Z | runtime_introspection | Read-only REPL inventory: 137 symbols and 148 relationships.
