# battle_royale.gui.battle_control.controllers.death_ctrl runtime API

- Module: battle_royale.gui.battle_control.controllers.death_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:51Z
- Symbols: 62
- Resources: 0

## Runtime symbols

### battle_royale.gui.battle_control.controllers.death_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "DeathScreenController", 
    "Event", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "partial"
  ]
}

### battle_royale.gui.battle_control.controllers.death_ctrl.BATTLE_CTRL_ID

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

### battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_DeathScreenController__clear", 
    "_DeathScreenController__onPlayerRankUpdated", 
    "_DeathScreenController__onVehicleControlling", 
    "_DeathScreenController__timeToShowHasCome", 
    "_SCREEN_SHOW_DELAY", 
    "_SKIP_SCREEN_FOR_TOP_POSITIONS", 
    "getControllerID", 
    "sessionProvider", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController", 
    "Event.EventsSubscriber"
  ]
}

### battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController._DeathScreenController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController._DeathScreenController__onPlayerRankUpdated

- Kind: method
- Signature: (self, playerRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController._DeathScreenController__onVehicleControlling

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController._DeathScreenController__timeToShowHasCome

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController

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

### battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider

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

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.death_ctrl._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### battle_royale.gui.battle_control.controllers.death_ctrl.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.battle_control.controllers.death_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController._DeathScreenController__clear (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController._DeathScreenController__onPlayerRankUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController._DeathScreenController__onVehicleControlling (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController._DeathScreenController__timeToShowHasCome (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController.getControllerID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController.startControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController.stopControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController — INHERITS → Event.EventsSubscriber (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.death_ctrl.DeathScreenController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.death_ctrl.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.death_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.death_ctrl.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.death_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.battle_control.controllers.death_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.death_ctrl — IMPORTS → Event (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.death_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.death_ctrl — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:51Z | runtime_introspection | Read-only REPL inventory: 62 symbols and 67 relationships.
