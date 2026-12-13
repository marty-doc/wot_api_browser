# gui.battle_control.controllers.prebattle_setup_ctrl runtime API

- Module: gui.battle_control.controllers.prebattle_setup_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:11Z
- Symbols: 114
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.prebattle_setup_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BattleReplay", 
    "BigWorld", 
    "CGF", 
    "Event", 
    "EventManager", 
    "GenericComponents", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "IPrebattleSetupController", 
    "Math", 
    "PrebattleSetupController", 
    "Sounds", 
    "TankSetups", 
    "VehicleBuilder", 
    "_SceneController", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "constants", 
    "dependency", 
    "iteritems", 
    "logging", 
    "playSound", 
    "typing"
  ]
}

### gui.battle_control.controllers.prebattle_setup_ctrl.ARENA_PERIOD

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

### gui.battle_control.controllers.prebattle_setup_ctrl.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_setup_ctrl.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.battle_control.controllers.prebattle_setup_ctrl.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.Event"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_setup_ctrl.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.EventManager"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.EventManager"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.EventManager"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache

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

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "chooseVehicle", 
    "confirmVehicleSelection", 
    "getCtrlScope", 
    "getCurrentGUIVehicle", 
    "getCurrentVehicleInfo", 
    "getVehiclesList", 
    "isSelectionConfirmed", 
    "isVehicleStateIndicatorAllowed", 
    "onBattleStarted", 
    "onSelectionConfirmed", 
    "onTeammateSelectionStatuses", 
    "onVehicleChanged", 
    "onVehiclesListUpdated", 
    "setAvailableVehicles", 
    "switchPrebattleSetup", 
    "updateConfirmationStatuses", 
    "updateSpawnPoints", 
    "updateVehicleInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.chooseVehicle

- Kind: method
- Signature: (self, newCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.confirmVehicleSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.getCurrentGUIVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.getCurrentVehicleInfo

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.getVehiclesList

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.isSelectionConfirmed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.isVehicleStateIndicatorAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.setAvailableVehicles

- Kind: method
- Signature: (self, vehiclesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.switchPrebattleSetup

- Kind: method
- Signature: (self, groupID, layoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.updateConfirmationStatuses

- Kind: method
- Signature: (self, newStatuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.updateSpawnPoints

- Kind: method
- Signature: (self, spawnPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.updateVehicleInfo

- Kind: method
- Signature: (self, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_PrebattleSetupController__extendWithDataFromList", 
    "_PrebattleSetupController__makeGUIVehicle", 
    "_PrebattleSetupController__sessionProvider", 
    "_PrebattleSetupController__updatePeriod", 
    "_updatePreBattleSetup", 
    "chooseVehicle", 
    "confirmVehicleSelection", 
    "getControllerID", 
    "getCurrentGUIVehicle", 
    "getCurrentVehicleInfo", 
    "getVehicleHealth", 
    "getVehiclesList", 
    "invalidatePeriodInfo", 
    "isSelectionConfirmed", 
    "isVehicleStateIndicatorAllowed", 
    "setAvailableVehicles", 
    "setPeriodInfo", 
    "startControl", 
    "stopControl", 
    "switchPrebattleSetup", 
    "updateConfirmationStatuses", 
    "updateSpawnPoints", 
    "updateVehicleInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
  ]
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController._PrebattleSetupController__extendWithDataFromList

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController._PrebattleSetupController__makeGUIVehicle

- Kind: method
- Signature: (vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController._PrebattleSetupController__updatePeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController._updatePreBattleSetup

- Kind: method
- Signature: (self, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.chooseVehicle

- Kind: method
- Signature: (self, newCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.confirmVehicleSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getCurrentGUIVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getCurrentVehicleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getVehicleHealth

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getVehiclesList

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.invalidatePeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.isSelectionConfirmed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.isVehicleStateIndicatorAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.setAvailableVehicles

- Kind: method
- Signature: (self, vehiclesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.setPeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.switchPrebattleSetup

- Kind: method
- Signature: (self, groupID, layoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.updateConfirmationStatuses

- Kind: method
- Signature: (self, newStatuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.updateSpawnPoints

- Kind: method
- Signature: (self, spawnPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.updateVehicleInfo

- Kind: method
- Signature: (self, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.Sounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "ENTER", 
    "ENTER_ELITE_VIEW", 
    "GAMEPLAY_SETUP_SWITCH", 
    "MODIFICATION_DESTROY", 
    "MODIFICATION_MOUNT", 
    "SETUP_SWITCH", 
    "STATE_PLACE", 
    "STATE_PLACE_PP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.prebattle_setup_ctrl.TankSetups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "EQUIPMENT", 
    "OPTIONAL_DEVICES", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_VehicleBuilder__assertNotSet", 
    "_VehicleBuilder__getUnpackedPostProgressionActionCDs", 
    "_VehicleBuilder__itemsFactory", 
    "_VehicleBuilder__setExtData", 
    "_VehicleBuilder__setInvData", 
    "_VehicleBuilder__updateInvData", 
    "getResult", 
    "setAmmunitionSetups", 
    "setCrew", 
    "setModifiers", 
    "setPostProgressionState", 
    "setRoleSlot", 
    "setSettings", 
    "setShells", 
    "setStrCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__assertNotSet

- Kind: method
- Signature: (target, keys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__getUnpackedPostProgressionActionCDs

- Kind: method
- Signature: (self, packedCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__setExtData

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__setInvData

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__updateInvData

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.getResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setAmmunitionSetups

- Kind: method
- Signature: (self, vehSetups, setupIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setCrew

- Kind: method
- Signature: (self, crewCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setModifiers

- Kind: method
- Signature: (self, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setPostProgressionState

- Kind: method
- Signature: (self, vehPostProgression, disabledSwitchGroupIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setRoleSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setShells

- Kind: method
- Signature: (self, strCD, vehSetups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

### gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setStrCD

- Kind: method
- Signature: (self, strCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder"
}

### gui.battle_control.controllers.prebattle_setup_ctrl._SceneController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_SceneController__createSpawnPointPrefab", 
    "_SceneController__dynObjectsCache", 
    "_SceneController__getAreaColor", 
    "_SceneController__onVehicleEnterWorld", 
    "clear", 
    "createSpawnPoint", 
    "updateSpawnPoint"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_setup_ctrl._SceneController._SceneController__createSpawnPointPrefab

- Kind: method
- Signature: (self, vehicle, positionNumber, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl._SceneController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl._SceneController._SceneController__getAreaColor

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl._SceneController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl._SceneController._SceneController__onVehicleEnterWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl._SceneController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl._SceneController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl._SceneController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl._SceneController.createSpawnPoint

- Kind: method
- Signature: (self, vehicleID, positionNumber, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl._SceneController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl._SceneController.updateSpawnPoint

- Kind: method
- Signature: (self, vehicleID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_setup_ctrl._SceneController"
}

### gui.battle_control.controllers.prebattle_setup_ctrl._logger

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

### gui.battle_control.controllers.prebattle_setup_ctrl.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.prebattle_setup_ctrl.playSound

- Kind: function
- Signature: (eventName)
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

- gui.battle_control.controllers.prebattle_setup_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.EventManager — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.EventManager.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.EventManager — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.EventManager.register (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.EventManager — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setup_ctrl.EventManager.hasAnyListener (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setup_ctrl.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.Event — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.Event.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_setup_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.chooseVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.confirmVehicleSelection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.getCurrentGUIVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.getCurrentVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.getVehiclesList (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.isSelectionConfirmed (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.isVehicleStateIndicatorAllowed (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.setAvailableVehicles (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.switchPrebattleSetup (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.updateConfirmationStatuses (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.updateSpawnPoints (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController.updateVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.IPrebattleSetupController — INHERITS → gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController._PrebattleSetupController__extendWithDataFromList (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController._PrebattleSetupController__makeGUIVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController._PrebattleSetupController__updatePeriod (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController._updatePreBattleSetup (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.chooseVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.confirmVehicleSelection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getCurrentGUIVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getCurrentVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.getVehiclesList (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.invalidatePeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.isSelectionConfirmed (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.isVehicleStateIndicatorAllowed (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.setAvailableVehicles (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.setPeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.switchPrebattleSetup (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.updateConfirmationStatuses (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.updateSpawnPoints (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController.updateVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.PrebattleSetupController — INHERITS → gui.battle_control.arena_info.interfaces.IPrebattleSetupController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.Sounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.TankSetups — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__assertNotSet (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__getUnpackedPostProgressionActionCDs (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__setExtData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__setInvData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder._VehicleBuilder__updateInvData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.getResult (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setAmmunitionSetups (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setCrew (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setModifiers (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setPostProgressionState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setRoleSlot (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setShells (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder.setStrCD (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl.VehicleBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl._SceneController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl._SceneController._SceneController__createSpawnPointPrefab (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl._SceneController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl._SceneController._SceneController__getAreaColor (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl._SceneController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl._SceneController._SceneController__onVehicleEnterWorld (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl._SceneController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl._SceneController.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl._SceneController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl._SceneController.createSpawnPoint (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl._SceneController — DECLARES_METHOD → gui.battle_control.controllers.prebattle_setup_ctrl._SceneController.updateSpawnPoint (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_setup_ctrl._SceneController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_setup_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_setup_ctrl — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl — IMPORTS → CGF (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl — IMPORTS → GenericComponents (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl — IMPORTS → Math (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl — IMPORTS → constants (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_setup_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:11Z | runtime_introspection | Read-only REPL inventory: 114 symbols and 122 relationships.
