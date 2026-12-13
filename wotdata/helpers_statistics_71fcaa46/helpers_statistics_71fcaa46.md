# helpers.statistics runtime API

- Module: helpers.statistics
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:22Z
- Symbols: 190
- Resources: 0

## Runtime symbols

### helpers.statistics

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "GRAPHICS", 
    "HANGAR_LOADING_STATE", 
    "HARDWARE_SCORE_PARAMS", 
    "IBattleSessionProvider", 
    "IConnectionManager", 
    "IGameSessionController", 
    "IHangarSpace", 
    "INVALID_CLIENT_STATS", 
    "ISettingsCore", 
    "IStatisticsCollector", 
    "LOG_DEBUG", 
    "LOG_NOTE", 
    "ResMgr", 
    "SOUND", 
    "STATISTICS_VERSION", 
    "Settings", 
    "Sound", 
    "SoundPhysicsQuality", 
    "StatisticsCollector", 
    "_HANGAR_LOADING_STATES", 
    "_HANGAR_LOADING_STATES_IDS", 
    "_HANGAR_LOADING_STATES_PREFIX", 
    "_IMPORTANT_GRAPHICS_SETTINGS_SET", 
    "_NEW_CUSTOM_PRESET_IDX", 
    "_OLD_CUSTOM_PRESET_IDX", 
    "_OTHER_GRAPHICS_SETTINGS_SET", 
    "_STATISTICS_STATE", 
    "_VIDEO_MODE_SIZE_CHANGE_SET", 
    "absolute_import", 
    "dependency", 
    "getClientPeripheryID", 
    "getGraphicsEngineValue", 
    "isPlayerAvatar", 
    "monitor_settings", 
    "round_py2_style_int"
  ]
}

### helpers.statistics.ARENA_PERIOD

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

### helpers.statistics.GRAPHICS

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

### helpers.statistics.GRAPHICS.getColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.GRAPHICS"
}

### helpers.statistics.GRAPHICS.getCustomColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.GRAPHICS"
}

### helpers.statistics.GRAPHICS.getScreenConstants

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.GRAPHICS"
}

### helpers.statistics.HANGAR_LOADING_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CONNECTED", 
    "COUNT", 
    "DISCONNECTED", 
    "FINISH_LOADING_SPACE", 
    "FINISH_LOADING_TUTORIAL", 
    "FINISH_LOADING_VEHICLE", 
    "HANGAR_READY", 
    "HANGAR_UI_READY", 
    "LOGIN", 
    "QUESTS_SYNC", 
    "SHOW_GUI", 
    "START_LOADING_SPACE", 
    "START_LOADING_TUTORIAL", 
    "START_LOADING_VEHICLE", 
    "TRAINING_UI_READY", 
    "USER_SERVER_SETTINGS_SYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.statistics.HARDWARE_SCORE_PARAMS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "MAX_PARAMS", 
    "PARAM_CPU_CORES", 
    "PARAM_CPU_SCORE", 
    "PARAM_GPU_MEMORY", 
    "PARAM_GPU_SCORE", 
    "PARAM_GPU_SHARED", 
    "PARAM_RAM", 
    "PARAM_VIRTUAL_MEMORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.statistics.IBattleSessionProvider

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

### helpers.statistics.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

### helpers.statistics.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.statistics.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

### helpers.statistics.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### helpers.statistics.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.statistics.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

### helpers.statistics.INVALID_CLIENT_STATS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CLIENT_DEATH", 
    "CLIENT_DRR_SCALE_CHANGED", 
    "CLIENT_FOCUS_LOST", 
    "CLIENT_GS_MAJOR_CHANGED", 
    "CLIENT_GS_MINOR_CHANGED", 
    "CLIENT_RESOLUTION_CHANGED", 
    "CLIENT_STRAIGHT_INTO_BATTLE", 
    "CLIENT_WM_CHANGED", 
    "OK"
  ], 
  "bases": []
}

### helpers.statistics.ISettingsCore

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

### helpers.statistics.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.ISettingsCore"
}

### helpers.statistics.IStatisticsCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.statistics.IStatisticsCollector.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

### helpers.statistics.IStatisticsCollector.getSessionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

### helpers.statistics.IStatisticsCollector.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

### helpers.statistics.IStatisticsCollector.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

### helpers.statistics.IStatisticsCollector.needCollectSessionData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

### helpers.statistics.IStatisticsCollector.needCollectSystemData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

### helpers.statistics.IStatisticsCollector.noteHangarLoadingState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

### helpers.statistics.IStatisticsCollector.noteLastArenaData

- Kind: method
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

### helpers.statistics.IStatisticsCollector.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

### helpers.statistics.IStatisticsCollector.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

### helpers.statistics.IStatisticsCollector.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

### helpers.statistics.IStatisticsCollector.update

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

### helpers.statistics.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.statistics.LOG_NOTE

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.statistics.SOUND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALT_VOICES", 
    "AMBIENT", 
    "ARTY_SHOT_ALERT_SOUND", 
    "BASS_BOOST", 
    "CAPTURE_DEVICES", 
    "DETECTION_ALERT_SOUND", 
    "EFFECTS", 
    "GAME_EVENT_AMBIENT", 
    "GAME_EVENT_EFFECTS", 
    "GAME_EVENT_GUI", 
    "GAME_EVENT_MUSIC", 
    "GAME_EVENT_VEHICLES", 
    "GAME_EVENT_VOICE", 
    "GUI", 
    "LOW_QUALITY", 
    "MASTER", 
    "MASTER_TOGGLE", 
    "MUSIC", 
    "MUSIC_HANGAR", 
    "NATIONS_VOICES", 
    "NIGHT_MODE", 
    "PHYSICS_QUALITY", 
    "SOUND_DEVICE", 
    "SOUND_QUALITY", 
    "SOUND_QUALITY_VISIBLE", 
    "SOUND_SPEAKERS", 
    "SUBTITLES", 
    "VEHICLES", 
    "VOICE_NOTIFICATION", 
    "VOIP_ENABLE", 
    "VOIP_ENABLE_CHANNEL", 
    "VOIP_MASTER", 
    "VOIP_MASTER_FADE", 
    "VOIP_MIC", 
    "VOIP_SUPPORTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### helpers.statistics.STATISTICS_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.statistics.SoundPhysicsQuality

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DISABLE", 
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "ORDER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### helpers.statistics.StatisticsCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_StatisticsCollector__getPresetIdx", 
    "_StatisticsCollector__getSessionData", 
    "_StatisticsCollector__getSystemData", 
    "_StatisticsCollector__onClientDisconnected", 
    "_StatisticsCollector__onDRRChanged", 
    "_StatisticsCollector__onHangarSpaceLoaded", 
    "_StatisticsCollector__onSettingsChanged", 
    "_StatisticsCollector__updateBattle", 
    "_StatisticsCollector__updateIdle", 
    "_StatisticsCollector__updatePrebattle", 
    "connectionMgr", 
    "fini", 
    "gameSession", 
    "getSessionData", 
    "getStatistics", 
    "hangarSpace", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "sessionProvider", 
    "settingsCore", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "skeletons.helpers.statistics.IStatisticsCollector"
  ]
}

### helpers.statistics.StatisticsCollector._StatisticsCollector__getPresetIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector._StatisticsCollector__getSessionData

- Kind: method
- Signature: (self, statisticsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector._StatisticsCollector__getSystemData

- Kind: method
- Signature: (self, statisticsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector._StatisticsCollector__onClientDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector._StatisticsCollector__onDRRChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector._StatisticsCollector__onHangarSpaceLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector._StatisticsCollector__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector._StatisticsCollector__updateBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector._StatisticsCollector__updateIdle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector._StatisticsCollector__updatePrebattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector.getSessionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector.needCollectSessionData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector.needCollectSystemData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector.noteHangarLoadingState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector.noteLastArenaData

- Kind: method
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics.StatisticsCollector.update

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.StatisticsCollector"
}

### helpers.statistics._HANGAR_LOADING_STATES_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.statistics._NEW_CUSTOM_PRESET_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.statistics._OLD_CUSTOM_PRESET_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.statistics._STATISTICS_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IN_PROGRESS", 
    "STARTED", 
    "STOPPED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.statistics.getClientPeripheryID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.statistics.getGraphicsEngineValue

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.statistics.isPlayerAvatar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.statistics.round_py2_style_int

- Kind: function
- Signature: (number)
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

- helpers.statistics.GRAPHICS — DECLARES_METHOD → helpers.statistics.GRAPHICS.getColorSettings (Runtime class dictionary)
- helpers.statistics.GRAPHICS — DECLARES_METHOD → helpers.statistics.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- helpers.statistics.GRAPHICS — DECLARES_METHOD → helpers.statistics.GRAPHICS.getScreenConstants (Runtime class dictionary)
- helpers.statistics.GRAPHICS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- helpers.statistics.HANGAR_LOADING_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.statistics.HARDWARE_SCORE_PARAMS — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.exit (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.getCtx (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.start (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.stop (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_METHOD → helpers.statistics.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider — DECLARES_PROPERTY → helpers.statistics.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- helpers.statistics.IBattleSessionProvider — DECLARES_PROPERTY → helpers.statistics.IBattleSessionProvider.battleCache (Runtime property descriptor)
- helpers.statistics.IBattleSessionProvider — DECLARES_PROPERTY → helpers.statistics.IBattleSessionProvider.dynamic (Runtime property descriptor)
- helpers.statistics.IBattleSessionProvider — DECLARES_PROPERTY → helpers.statistics.IBattleSessionProvider.invitations (Runtime property descriptor)
- helpers.statistics.IBattleSessionProvider — DECLARES_PROPERTY → helpers.statistics.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- helpers.statistics.IBattleSessionProvider — DECLARES_PROPERTY → helpers.statistics.IBattleSessionProvider.shared (Runtime property descriptor)
- helpers.statistics.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.statistics.IConnectionManager — DECLARES_METHOD → helpers.statistics.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- helpers.statistics.IConnectionManager — DECLARES_METHOD → helpers.statistics.IConnectionManager.disconnect (Runtime class dictionary)
- helpers.statistics.IConnectionManager — DECLARES_METHOD → helpers.statistics.IConnectionManager.initiateConnection (Runtime class dictionary)
- helpers.statistics.IConnectionManager — DECLARES_METHOD → helpers.statistics.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- helpers.statistics.IConnectionManager — DECLARES_METHOD → helpers.statistics.IConnectionManager.isConnected (Runtime class dictionary)
- helpers.statistics.IConnectionManager — DECLARES_METHOD → helpers.statistics.IConnectionManager.isDisconnected (Runtime class dictionary)
- helpers.statistics.IConnectionManager — DECLARES_METHOD → helpers.statistics.IConnectionManager.isStandalone (Runtime class dictionary)
- helpers.statistics.IConnectionManager — DECLARES_METHOD → helpers.statistics.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- helpers.statistics.IConnectionManager — DECLARES_METHOD → helpers.statistics.IConnectionManager.setLastLogin (Runtime class dictionary)
- helpers.statistics.IConnectionManager — DECLARES_METHOD → helpers.statistics.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- helpers.statistics.IConnectionManager — DECLARES_METHOD → helpers.statistics.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- helpers.statistics.IConnectionManager — DECLARES_PROPERTY → helpers.statistics.IConnectionManager.areaID (Runtime property descriptor)
- helpers.statistics.IConnectionManager — DECLARES_PROPERTY → helpers.statistics.IConnectionManager.availableHosts (Runtime property descriptor)
- helpers.statistics.IConnectionManager — DECLARES_PROPERTY → helpers.statistics.IConnectionManager.connectionMethod (Runtime property descriptor)
- helpers.statistics.IConnectionManager — DECLARES_PROPERTY → helpers.statistics.IConnectionManager.databaseID (Runtime property descriptor)
- helpers.statistics.IConnectionManager — DECLARES_PROPERTY → helpers.statistics.IConnectionManager.lastLoginName (Runtime property descriptor)
- helpers.statistics.IConnectionManager — DECLARES_PROPERTY → helpers.statistics.IConnectionManager.loginName (Runtime property descriptor)
- helpers.statistics.IConnectionManager — DECLARES_PROPERTY → helpers.statistics.IConnectionManager.peripheryID (Runtime property descriptor)
- helpers.statistics.IConnectionManager — DECLARES_PROPERTY → helpers.statistics.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- helpers.statistics.IConnectionManager — DECLARES_PROPERTY → helpers.statistics.IConnectionManager.serverUserName (Runtime property descriptor)
- helpers.statistics.IConnectionManager — DECLARES_PROPERTY → helpers.statistics.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- helpers.statistics.IConnectionManager — DECLARES_PROPERTY → helpers.statistics.IConnectionManager.url (Runtime property descriptor)
- helpers.statistics.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.statistics.IGameSessionController — DECLARES_METHOD → helpers.statistics.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- helpers.statistics.IGameSessionController — DECLARES_METHOD → helpers.statistics.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- helpers.statistics.IGameSessionController — DECLARES_METHOD → helpers.statistics.IGameSessionController.getKickAtTime (Runtime class dictionary)
- helpers.statistics.IGameSessionController — DECLARES_METHOD → helpers.statistics.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- helpers.statistics.IGameSessionController — DECLARES_METHOD → helpers.statistics.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- helpers.statistics.IGameSessionController — DECLARES_METHOD → helpers.statistics.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- helpers.statistics.IGameSessionController — DECLARES_METHOD → helpers.statistics.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- helpers.statistics.IGameSessionController — DECLARES_PROPERTY → helpers.statistics.IGameSessionController.battlesCount (Runtime property descriptor)
- helpers.statistics.IGameSessionController — DECLARES_PROPERTY → helpers.statistics.IGameSessionController.isAdult (Runtime property descriptor)
- helpers.statistics.IGameSessionController — DECLARES_PROPERTY → helpers.statistics.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- helpers.statistics.IGameSessionController — DECLARES_PROPERTY → helpers.statistics.IGameSessionController.isParentControlActive (Runtime property descriptor)
- helpers.statistics.IGameSessionController — DECLARES_PROPERTY → helpers.statistics.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- helpers.statistics.IGameSessionController — DECLARES_PROPERTY → helpers.statistics.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- helpers.statistics.IGameSessionController — DECLARES_PROPERTY → helpers.statistics.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- helpers.statistics.IGameSessionController — DECLARES_PROPERTY → helpers.statistics.IGameSessionController.lastBanMsg (Runtime property descriptor)
- helpers.statistics.IGameSessionController — DECLARES_PROPERTY → helpers.statistics.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- helpers.statistics.IGameSessionController — DECLARES_PROPERTY → helpers.statistics.IGameSessionController.sessionDuration (Runtime property descriptor)
- helpers.statistics.IGameSessionController — DECLARES_PROPERTY → helpers.statistics.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- helpers.statistics.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.destroy (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.getAnchorParams (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.init (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.refreshSpace (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.removeVehicle (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.spaceLoading (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.updateVehicle (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_METHOD → helpers.statistics.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- helpers.statistics.IHangarSpace — DECLARES_PROPERTY → helpers.statistics.IHangarSpace.inited (Runtime property descriptor)
- helpers.statistics.IHangarSpace — DECLARES_PROPERTY → helpers.statistics.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- helpers.statistics.IHangarSpace — DECLARES_PROPERTY → helpers.statistics.IHangarSpace.isModelLoaded (Runtime property descriptor)
- helpers.statistics.IHangarSpace — DECLARES_PROPERTY → helpers.statistics.IHangarSpace.isPremium (Runtime property descriptor)
- helpers.statistics.IHangarSpace — DECLARES_PROPERTY → helpers.statistics.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- helpers.statistics.IHangarSpace — DECLARES_PROPERTY → helpers.statistics.IHangarSpace.space (Runtime property descriptor)
- helpers.statistics.IHangarSpace — DECLARES_PROPERTY → helpers.statistics.IHangarSpace.spaceID (Runtime property descriptor)
- helpers.statistics.IHangarSpace — DECLARES_PROPERTY → helpers.statistics.IHangarSpace.spaceInited (Runtime property descriptor)
- helpers.statistics.IHangarSpace — DECLARES_PROPERTY → helpers.statistics.IHangarSpace.spacePath (Runtime property descriptor)
- helpers.statistics.IHangarSpace — DECLARES_PROPERTY → helpers.statistics.IHangarSpace.videoCameraController (Runtime property descriptor)
- helpers.statistics.IHangarSpace — DECLARES_PROPERTY → helpers.statistics.IHangarSpace.visibilityMask (Runtime property descriptor)
- helpers.statistics.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.statistics.ISettingsCore — DECLARES_METHOD → helpers.statistics.ISettingsCore.applySetting (Runtime class dictionary)
- helpers.statistics.ISettingsCore — DECLARES_METHOD → helpers.statistics.ISettingsCore.applySettings (Runtime class dictionary)
- helpers.statistics.ISettingsCore — DECLARES_METHOD → helpers.statistics.ISettingsCore.applyStorages (Runtime class dictionary)
- helpers.statistics.ISettingsCore — DECLARES_METHOD → helpers.statistics.ISettingsCore.clear (Runtime class dictionary)
- helpers.statistics.ISettingsCore — DECLARES_METHOD → helpers.statistics.ISettingsCore.clearStorages (Runtime class dictionary)
- helpers.statistics.ISettingsCore — DECLARES_METHOD → helpers.statistics.ISettingsCore.confirmChanges (Runtime class dictionary)
- helpers.statistics.ISettingsCore — DECLARES_METHOD → helpers.statistics.ISettingsCore.fini (Runtime class dictionary)
- helpers.statistics.ISettingsCore — DECLARES_METHOD → helpers.statistics.ISettingsCore.getApplyMethod (Runtime class dictionary)
- helpers.statistics.ISettingsCore — DECLARES_METHOD → helpers.statistics.ISettingsCore.getSetting (Runtime class dictionary)
- helpers.statistics.ISettingsCore — DECLARES_METHOD → helpers.statistics.ISettingsCore.init (Runtime class dictionary)
- helpers.statistics.ISettingsCore — DECLARES_METHOD → helpers.statistics.ISettingsCore.isSettingChanged (Runtime class dictionary)
- helpers.statistics.ISettingsCore — DECLARES_METHOD → helpers.statistics.ISettingsCore.packSettings (Runtime class dictionary)
- helpers.statistics.ISettingsCore — DECLARES_METHOD → helpers.statistics.ISettingsCore.previewSetting (Runtime class dictionary)
- helpers.statistics.ISettingsCore — DECLARES_METHOD → helpers.statistics.ISettingsCore.revertSettings (Runtime class dictionary)
- helpers.statistics.ISettingsCore — DECLARES_METHOD → helpers.statistics.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- helpers.statistics.ISettingsCore — DECLARES_METHOD → helpers.statistics.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- helpers.statistics.ISettingsCore — DECLARES_PROPERTY → helpers.statistics.ISettingsCore.interfaceScale (Runtime property descriptor)
- helpers.statistics.ISettingsCore — DECLARES_PROPERTY → helpers.statistics.ISettingsCore.isReady (Runtime property descriptor)
- helpers.statistics.ISettingsCore — DECLARES_PROPERTY → helpers.statistics.ISettingsCore.options (Runtime property descriptor)
- helpers.statistics.ISettingsCore — DECLARES_PROPERTY → helpers.statistics.ISettingsCore.serverSettings (Runtime property descriptor)
- helpers.statistics.ISettingsCore — DECLARES_PROPERTY → helpers.statistics.ISettingsCore.storages (Runtime property descriptor)
- helpers.statistics.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.statistics.IStatisticsCollector — DECLARES_METHOD → helpers.statistics.IStatisticsCollector.fini (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector — DECLARES_METHOD → helpers.statistics.IStatisticsCollector.getSessionData (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector — DECLARES_METHOD → helpers.statistics.IStatisticsCollector.getStatistics (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector — DECLARES_METHOD → helpers.statistics.IStatisticsCollector.init (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector — DECLARES_METHOD → helpers.statistics.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector — DECLARES_METHOD → helpers.statistics.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector — DECLARES_METHOD → helpers.statistics.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector — DECLARES_METHOD → helpers.statistics.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector — DECLARES_METHOD → helpers.statistics.IStatisticsCollector.reset (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector — DECLARES_METHOD → helpers.statistics.IStatisticsCollector.start (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector — DECLARES_METHOD → helpers.statistics.IStatisticsCollector.stop (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector — DECLARES_PROPERTY → helpers.statistics.IStatisticsCollector.update (Runtime property descriptor)
- helpers.statistics.IStatisticsCollector — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.statistics.SOUND — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- helpers.statistics.SoundPhysicsQuality — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector._StatisticsCollector__getPresetIdx (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector._StatisticsCollector__getSessionData (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector._StatisticsCollector__getSystemData (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector._StatisticsCollector__onClientDisconnected (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector._StatisticsCollector__onDRRChanged (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector._StatisticsCollector__onHangarSpaceLoaded (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector._StatisticsCollector__onSettingsChanged (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector._StatisticsCollector__updateBattle (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector._StatisticsCollector__updateIdle (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector._StatisticsCollector__updatePrebattle (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector.fini (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector.getSessionData (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector.getStatistics (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector.init (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector.needCollectSessionData (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector.needCollectSystemData (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector.noteLastArenaData (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector.reset (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector.start (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_METHOD → helpers.statistics.StatisticsCollector.stop (Runtime class dictionary)
- helpers.statistics.StatisticsCollector — DECLARES_PROPERTY → helpers.statistics.StatisticsCollector.update (Runtime property descriptor)
- helpers.statistics.StatisticsCollector — INHERITS → skeletons.helpers.statistics.IStatisticsCollector (Runtime class __bases__)
- helpers.statistics._STATISTICS_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.statistics — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.statistics — IMPORTS → ResMgr (Runtime module namespace reference)
- helpers.statistics — IMPORTS → Settings (Runtime module namespace reference)
- helpers.statistics — IMPORTS → Sound (Runtime module namespace reference)
- helpers.statistics — IMPORTS → gui.shared.utils.monitor_settings (Runtime module namespace reference)
- helpers.statistics — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:22Z | runtime_introspection | Read-only REPL inventory: 190 symbols and 183 relationships.
