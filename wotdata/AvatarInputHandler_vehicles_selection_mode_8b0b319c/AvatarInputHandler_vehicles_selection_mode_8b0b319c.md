# AvatarInputHandler.vehicles_selection_mode runtime API

- Module: AvatarInputHandler.vehicles_selection_mode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:25Z
- Symbols: 151
- Resources: 0

## Runtime symbols

### AvatarInputHandler.vehicles_selection_mode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "EVENT_BUS_SCOPE", 
    "GameEvent", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "IControlMode", 
    "ISettingsCore", 
    "Math", 
    "RotatingCoursorCamera", 
    "TankPartIndexes", 
    "VEHICLE_SELECTION_BLOCK_DELAY", 
    "VehiclesSelectionControlMode", 
    "_CameraManager", 
    "_CameraMover", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "cameras", 
    "dependency", 
    "division", 
    "g_eventBus", 
    "keys_handlers", 
    "logging", 
    "math", 
    "math_utils", 
    "weakref"
  ]
}

### AvatarInputHandler.vehicles_selection_mode.ARENA_PERIOD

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

### AvatarInputHandler.vehicles_selection_mode.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.vehicles_selection_mode.CallbackDelayer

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

### AvatarInputHandler.vehicles_selection_mode.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.CallbackDelayer"
}

### AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.CallbackDelayer"
}

### AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.CallbackDelayer"
}

### AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.CallbackDelayer"
}

### AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.CallbackDelayer"
}

### AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.CallbackDelayer"
}

### AvatarInputHandler.vehicles_selection_mode.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.vehicles_selection_mode.GameEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider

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

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableSwitchAutorotationMode", 
    "getAimingMode", 
    "getDesiredShotPoint", 
    "getPreferredAutorotationMode", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isManualBind", 
    "isSelfVehicle", 
    "onAutorotationChanged", 
    "onMinimapClicked", 
    "onRecreateDevice", 
    "onSwitchViewpoint", 
    "prerequisites", 
    "resetAimingMode", 
    "resetGunMarkers", 
    "selectPlayer", 
    "selectViewPoint", 
    "setAimingMode", 
    "setForcedGuiControlMode", 
    "setGUIVisible", 
    "setGunMarkerFlag", 
    "setObservedVehicle", 
    "updateGunMarker", 
    "updateShootingStatus", 
    "updateTargetedEnemiesForGuns", 
    "updateTrajectory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.enableSwitchAutorotationMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.getAimingMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.getPreferredAutorotationMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.isManualBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.onAutorotationChanged

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, cameraPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.resetAimingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.resetGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.selectPlayer

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.selectViewPoint

- Kind: method
- Signature: (self, pointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.setAimingMode

- Kind: method
- Signature: (self, enable, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.setGunMarkerFlag

- Kind: method
- Signature: (self, positive, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.setObservedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.updateGunMarker

- Kind: method
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.updateShootingStatus

- Kind: method
- Signature: (self, canShoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.updateTargetedEnemiesForGuns

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.IControlMode.updateTrajectory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore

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

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_RotatingCoursorCamera__createCamera", 
    "aimingSystem", 
    "clampDistance", 
    "destroy", 
    "handleMouseEvent", 
    "move", 
    "pivotDistance", 
    "setup", 
    "sourceMatrix"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera._RotatingCoursorCamera__createCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera"
}

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera"
}

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.clampDistance

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera"
}

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera"
}

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera"
}

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.move

- Kind: method
- Signature: (self, rotations, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera"
}

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.pivotDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera"
}

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.setup

- Kind: method
- Signature: (self, targetPosition, initialRotations, distanceToTarget)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera"
}

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.sourceMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera"
}

### AvatarInputHandler.vehicles_selection_mode.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.vehicles_selection_mode.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.TankPartIndexes"
}

### AvatarInputHandler.vehicles_selection_mode.VEHICLE_SELECTION_BLOCK_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_VehiclesSelectionControlMode__dynamicObjectsCache", 
    "_VehiclesSelectionControlMode__guiSessionProvider", 
    "_VehiclesSelectionControlMode__onArenaPeriodChanged", 
    "_VehiclesSelectionControlMode__onLockedState", 
    "_VehiclesSelectionControlMode__updateArenaPeriod", 
    "alwaysReceiveKeyEvents", 
    "camera", 
    "destroy", 
    "disable", 
    "enable", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "moveCameraToDefault", 
    "onRecreateDevice"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode._VehiclesSelectionControlMode__onArenaPeriodChanged

- Kind: method
- Signature: (self, period, periodEndTime, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode._VehiclesSelectionControlMode__onLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode._VehiclesSelectionControlMode__updateArenaPeriod

- Kind: method
- Signature: (self, period, periodEndTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.moveCameraToDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

### AvatarInputHandler.vehicles_selection_mode._CameraManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CAMERA_TRANSITION_DURATION", 
    "_CameraManager__CAMERA_PITCH", 
    "_CameraManager__CAM_CHANGING_SETTINGS", 
    "_CameraManager__MIN_CAMERA_DISTANCE", 
    "_CameraManager__locateCameraOnAllVehicles", 
    "_CameraManager__onSettingsChanged", 
    "_CameraManager__onVehicleEnteredWorld", 
    "_CameraManager__sessionProvider", 
    "_CameraManager__setCamera", 
    "_CameraManager__settingsCore", 
    "camera", 
    "handleMouseEvent", 
    "moveCameraToDefault", 
    "reset", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.vehicles_selection_mode._CameraManager._CameraManager__locateCameraOnAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

### AvatarInputHandler.vehicles_selection_mode._CameraManager._CameraManager__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

### AvatarInputHandler.vehicles_selection_mode._CameraManager._CameraManager__onVehicleEnteredWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

### AvatarInputHandler.vehicles_selection_mode._CameraManager._CameraManager__setCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

### AvatarInputHandler.vehicles_selection_mode._CameraManager.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

### AvatarInputHandler.vehicles_selection_mode._CameraManager.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

### AvatarInputHandler.vehicles_selection_mode._CameraManager.moveCameraToDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

### AvatarInputHandler.vehicles_selection_mode._CameraManager.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

### AvatarInputHandler.vehicles_selection_mode._CameraManager.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

### AvatarInputHandler.vehicles_selection_mode._CameraManager.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

### AvatarInputHandler.vehicles_selection_mode._CameraMover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CameraMover__TICK_DELAY", 
    "_CameraMover__getNewValueForParameter", 
    "_CameraMover__getYawTotalChange", 
    "_CameraMover__tick", 
    "startMovementTo", 
    "stop"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### AvatarInputHandler.vehicles_selection_mode._CameraMover._CameraMover__getNewValueForParameter

- Kind: method
- Signature: (self, paramName, timePassed, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraMover"
}

### AvatarInputHandler.vehicles_selection_mode._CameraMover._CameraMover__getYawTotalChange

- Kind: method
- Signature: (self, startYaw, finalYaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraMover"
}

### AvatarInputHandler.vehicles_selection_mode._CameraMover._CameraMover__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraMover"
}

### AvatarInputHandler.vehicles_selection_mode._CameraMover.startMovementTo

- Kind: method
- Signature: (self, finalYaw, finalPitch, pivotDistance, transtitionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraMover"
}

### AvatarInputHandler.vehicles_selection_mode._CameraMover.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraMover"
}

### AvatarInputHandler.vehicles_selection_mode._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarInputHandler.vehicles_selection_mode.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.create (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.isManualBind (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.onAutorotationChanged (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.onSwitchViewpoint (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.prerequisites (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.resetAimingMode (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.resetGunMarkers (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.selectViewPoint (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.setGunMarkerFlag (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.updateGunMarker (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.updateShootingStatus (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.IControlMode.updateTrajectory (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.applySetting (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.applySettings (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.applyStorages (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.clear (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.clearStorages (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.confirmChanges (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.fini (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.getApplyMethod (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.getSetting (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.init (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.isSettingChanged (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.packSettings (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.previewSetting (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.revertSettings (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.interfaceScale (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.isReady (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.options (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.serverSettings (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.vehicles_selection_mode.ISettingsCore.storages (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera._RotatingCoursorCamera__createCamera (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.clampDistance (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.move (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.setup (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera — DECLARES_PROPERTY → AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera — DECLARES_PROPERTY → AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.pivotDistance (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera — DECLARES_PROPERTY → AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.sourceMatrix (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.TankPartIndexes — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.TankPartIndexes.getName (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode._VehiclesSelectionControlMode__onArenaPeriodChanged (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode._VehiclesSelectionControlMode__onLockedState (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode._VehiclesSelectionControlMode__updateArenaPeriod (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.moveCameraToDefault (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode — DECLARES_PROPERTY → AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.camera (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode._CameraManager — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode._CameraManager._CameraManager__locateCameraOnAllVehicles (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraManager — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode._CameraManager._CameraManager__onSettingsChanged (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraManager — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode._CameraManager._CameraManager__onVehicleEnteredWorld (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraManager — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode._CameraManager._CameraManager__setCamera (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraManager — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode._CameraManager.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraManager — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode._CameraManager.moveCameraToDefault (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraManager — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode._CameraManager.reset (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraManager — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode._CameraManager.start (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraManager — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode._CameraManager.stop (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraManager — DECLARES_PROPERTY → AvatarInputHandler.vehicles_selection_mode._CameraManager.camera (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode._CameraManager — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode._CameraMover — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode._CameraMover._CameraMover__getNewValueForParameter (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraMover — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode._CameraMover._CameraMover__getYawTotalChange (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraMover — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode._CameraMover._CameraMover__tick (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraMover — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode._CameraMover.startMovementTo (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraMover — DECLARES_METHOD → AvatarInputHandler.vehicles_selection_mode._CameraMover.stop (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraMover — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.vehicles_selection_mode — IMPORTS → AvatarInputHandler.cameras (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode — IMPORTS → AvatarInputHandler.keys_handlers (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode — IMPORTS → Math (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode — IMPORTS → logging (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode — IMPORTS → math (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode — IMPORTS → math_utils (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:41Z | runtime_introspection | Read-only REPL inventory: 151 symbols and 158 relationships.
- 2026-12-13T12:14:25Z | runtime_introspection | Read-only REPL inventory: 151 symbols and 158 relationships.
