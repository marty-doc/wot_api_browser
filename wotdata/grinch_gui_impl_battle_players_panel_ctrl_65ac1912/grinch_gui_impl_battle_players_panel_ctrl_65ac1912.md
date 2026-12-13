# grinch.gui.impl.battle.players_panel_ctrl runtime API

- Module: grinch.gui.impl.battle.players_panel_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:59Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### grinch.gui.impl.battle.players_panel_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "IS_DEVELOPMENT", 
    "PlayersPanelCtrl", 
    "TYPE_CHECKING", 
    "VehicleTypeEnum", 
    "_VEH_TYPES_SORT_ORDER", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "buildBadge", 
    "dependency", 
    "getScoreComponent", 
    "getTeamColorModelData", 
    "grModel", 
    "logging"
  ]
}

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController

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

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider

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

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_PlayersPanelCtrl__createPlayerModel", 
    "_PlayersPanelCtrl__getTeamPropName", 
    "_PlayersPanelCtrl__init", 
    "_PlayersPanelCtrl__onVehiclePointsUpdated", 
    "_PlayersPanelCtrl__onVehiclesTotalScoreUpdated", 
    "_PlayersPanelCtrl__updateAllTeams", 
    "_PlayersPanelCtrl__updateByDict", 
    "_PlayersPanelCtrl__updateByVoSet", 
    "_PlayersPanelCtrl__updateModelWithPlayers", 
    "_PlayersPanelCtrl__updateTeam", 
    "_PlayersPanelCtrl__updateTeamInfo", 
    "addVehicleInfo", 
    "dispose", 
    "invalidateArenaInfo", 
    "invalidateVehicleStatus", 
    "sessionProvider", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__createPlayerModel

- Kind: method
- Signature: (self, vInfo, playerVehicleID, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__getTeamPropName

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__onVehiclePointsUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__onVehiclesTotalScoreUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateAllTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateByDict

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateByVoSet

- Kind: method
- Signature: (self, vInfos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateModelWithPlayers

- Kind: method
- Signature: (self, propName, playerModels)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateTeamInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.addVehicleInfo

- Kind: method
- Signature: (self, vo, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.players_panel_ctrl.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.gui.impl.battle.players_panel_ctrl.VehicleTypeEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "HEAVYTANK", 
    "LIGHTTANK", 
    "MEDIUMTANK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.battle.players_panel_ctrl._logger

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

### grinch.gui.impl.battle.players_panel_ctrl.buildBadge

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.impl.battle.players_panel_ctrl.getScoreComponent

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.impl.battle.players_panel_ctrl.getTeamColorModelData

- Kind: function
- Signature: (team)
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

- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__createPlayerModel (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__getTeamPropName (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__init (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__onVehiclePointsUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__onVehiclesTotalScoreUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateAllTeams (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateByDict (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateByVoSet (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateModelWithPlayers (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateTeam (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateTeamInfo (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.addVehicleInfo (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.invalidateArenaInfo (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.invalidateVehicleStatus (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.updateVehiclesInfo (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- grinch.gui.impl.battle.players_panel_ctrl.VehicleTypeEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.battle.players_panel_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.impl.battle.players_panel_ctrl — IMPORTS → grinch.gui.impl.gen.view_models.views.battle.grinch_player_model (Runtime module namespace reference)
- grinch.gui.impl.battle.players_panel_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- grinch.gui.impl.battle.players_panel_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.battle.players_panel_ctrl — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:59Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 74 relationships.
