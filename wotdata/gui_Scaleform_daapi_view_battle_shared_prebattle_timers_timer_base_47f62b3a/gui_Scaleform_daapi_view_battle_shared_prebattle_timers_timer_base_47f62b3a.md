# gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:27Z
- Symbols: 121
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "COUNTDOWN_STATE", 
    "EVENT_BUS_SCOPE", 
    "IAbstractPeriodView", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "PreBattleTimerBase", 
    "PrebattleTimerBaseMeta", 
    "R", 
    "_STATE_TO_MESSAGE", 
    "_TIMER_ANIMATION_SHIFT", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "events", 
    "i18n"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ARENA_PERIOD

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

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.BATTLE_CTRL_ID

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

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.COUNTDOWN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "START", 
    "STOP", 
    "UNDEFINED", 
    "VISIBLE", 
    "WAIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "hideCountdown", 
    "hideTotalTime", 
    "setAdditionalInfo", 
    "setCountdown", 
    "setPeriod", 
    "setState", 
    "setTotalTime", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.hideCountdown

- Kind: method
- Signature: (self, state, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.hideTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setAdditionalInfo

- Kind: method
- Signature: (self, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.updateBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_PreBattleTimerBase__setTimeShiftCallback", 
    "_PreBattleTimerBase__updateTimer", 
    "_clearTimeShiftCallback", 
    "_dispose", 
    "_getMessage", 
    "_isDisplayWinCondition", 
    "_onHideAll", 
    "_onPrebattleHighlightsClose", 
    "_onPrebattleHighlightsStart", 
    "_populate", 
    "getControllerID", 
    "hideCountdown", 
    "lobbyContext", 
    "sessionProvider", 
    "setCountdown", 
    "setPeriod", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.PrebattleTimerBaseMeta.PrebattleTimerBaseMeta", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._PreBattleTimerBase__setTimeShiftCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._PreBattleTimerBase__updateTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._clearTimeShiftCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._isDisplayWinCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._onHideAll

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._onPrebattleHighlightsClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._onPrebattleHighlightsStart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.hideCountdown

- Kind: method
- Signature: (self, state, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.updateBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_hideAllS", 
    "as_setMessageS", 
    "as_setTimerS", 
    "as_setWinConditionTextS", 
    "as_togglePreBattleHighlightsVisibilityS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_hideAllS

- Kind: method
- Signature: (self, useAnim)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_setMessageS

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_setTimerS

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_setWinConditionTextS

- Kind: method
- Signature: (self, winCondition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_togglePreBattleHighlightsVisibilityS

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base._TIMER_ANIMATION_SHIFT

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

- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.COUNTDOWN_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView — INHERITS → gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._PreBattleTimerBase__setTimeShiftCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._PreBattleTimerBase__updateTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._clearTimeShiftCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._getMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._isDisplayWinCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._onHideAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._onPrebattleHighlightsClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._onPrebattleHighlightsStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.getControllerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.hideCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.setCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.updateBattleCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase — INHERITS → gui.Scaleform.daapi.view.meta.PrebattleTimerBaseMeta.PrebattleTimerBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_hideAllS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_setMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_setTimerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_setWinConditionTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_togglePreBattleHighlightsVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:27Z | runtime_introspection | Read-only REPL inventory: 121 symbols and 126 relationships.
