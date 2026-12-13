# gui.Scaleform.daapi.view.battle.classic.stats_exchange runtime API

- Module: gui.Scaleform.daapi.view.battle.classic.stats_exchange
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:14Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.classic.stats_exchange

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BattleStatisticsDataController", 
    "ChatCommandVO", 
    "ClassicStatisticsDataController", 
    "DynamicVehicleStatsComponent", 
    "FragsCollectableStats", 
    "ISettingsCore", 
    "VehicleSpottedStatus", 
    "absolute_import", 
    "broker", 
    "createExchangeBroker", 
    "defaultdict", 
    "dependency", 
    "vehicle", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_BattleStatisticsDataController__canDisplayPMMission", 
    "_BattleStatisticsDataController__clearMissionConditionState", 
    "_BattleStatisticsDataController__clearTeamOverrides", 
    "_BattleStatisticsDataController__doFullQuestUIUpdate", 
    "_BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr", 
    "_BattleStatisticsDataController__getStatusData", 
    "_BattleStatisticsDataController__getTeamOverrides", 
    "_BattleStatisticsDataController__isEnemyTeam", 
    "_BattleStatisticsDataController__onFullConditionsUpdate", 
    "_BattleStatisticsDataController__onHeaderProgressesUpdate", 
    "_BattleStatisticsDataController__onQuestProgressUpdate", 
    "_BattleStatisticsDataController__onSettingsChanged", 
    "_BattleStatisticsDataController__onVOIPChannelStateToggled", 
    "_BattleStatisticsDataController__onVehicleStateUpdated", 
    "_BattleStatisticsDataController__setArenaDescription", 
    "_BattleStatisticsDataController__setPersonalStatus", 
    "_BattleStatisticsDataController__updatePersonalPrebattleID", 
    "_BattleStatisticsDataController__updateQuestStatus", 
    "_BattleStatisticsDataController__updateSquadRestrictions", 
    "_createExchangeBroker", 
    "_createExchangeCollector", 
    "_dispose", 
    "_getArenaWinTextShort", 
    "_populate", 
    "addVehicleInfo", 
    "getControllerID", 
    "getStatsCollector", 
    "invalidateArenaInfo", 
    "invalidateInvitationsStatuses", 
    "invalidatePlayerStatus", 
    "invalidateUserTags", 
    "invalidateUsersTags", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "lobbyContext", 
    "sessionProvider", 
    "settingsCore", 
    "startControl", 
    "stopControl", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleStatisticDataControllerMeta.BattleStatisticDataControllerMeta", 
    "gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__canDisplayPMMission

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__clearMissionConditionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__clearTeamOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__doFullQuestUIUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getStatusData

- Kind: method
- Signature: (self, selectedQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getTeamOverrides

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__isEnemyTeam

- Kind: method
- Signature: (self, arenaDP, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onFullConditionsUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onHeaderProgressesUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onQuestProgressUpdate

- Kind: method
- Signature: (self, progressID, conditionVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onVOIPChannelStateToggled

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__setArenaDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__setPersonalStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updatePersonalPrebattleID

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updateQuestStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updateSquadRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._createExchangeBroker

- Kind: method
- Signature: (self, exchangeCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._createExchangeCollector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._getArenaWinTextShort

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.getStatsCollector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateInvitationsStatuses

- Kind: method
- Signature: (self, vos, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateUserTags

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateUsersTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ChatCommandVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "activeChatCommand", 
    "chatCommandFlags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createExchangeBroker", 
    "_createExchangeCollector"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController._createExchangeBroker

- Kind: method
- Signature: (self, exchangeCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController._createExchangeCollector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_chatCommand", 
    "_chatCommandFlags", 
    "_frags", 
    "_spottedStatus", 
    "addStats", 
    "clear", 
    "get", 
    "settingsCore"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent.addStats

- Kind: method
- Signature: (self, vStatsVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_FragsCollectableStats__teamsDeaths", 
    "addVehicleStatsUpdate", 
    "addVehicleStatusUpdate", 
    "clear", 
    "getTotalStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats.addVehicleStatsUpdate

- Kind: method
- Signature: (self, vInfoVO, vStatsVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats.addVehicleStatusUpdate

- Kind: method
- Signature: (self, vInfoVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats.getTotalStats

- Kind: method
- Signature: (self, arenaVisitor, sessionProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.VehicleSpottedStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT", 
    "SPOTTED", 
    "UNSPOTTED"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.createExchangeBroker

- Kind: function
- Signature: (exchangeCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.stats_exchange.viewitems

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

- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__canDisplayPMMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__clearMissionConditionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__clearTeamOverrides (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__doFullQuestUIUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getStatusData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getTeamOverrides (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__isEnemyTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onFullConditionsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onHeaderProgressesUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onQuestProgressUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onVOIPChannelStateToggled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__setArenaDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__setPersonalStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updatePersonalPrebattleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updateQuestStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updateSquadRestrictions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._createExchangeBroker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._createExchangeCollector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._getArenaWinTextShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.getControllerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.getStatsCollector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateInvitationsStatuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateUserTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateUsersTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.startControl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.stopControl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — INHERITS → gui.Scaleform.daapi.view.meta.BattleStatisticDataControllerMeta.BattleStatisticDataControllerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.BattleStatisticsDataController — INHERITS → gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ChatCommandVO — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController._createExchangeBroker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController._createExchangeCollector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent.addStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats.addVehicleStatsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats.addVehicleStatusUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats.getTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.FragsCollectableStats — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.CollectableStats (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.VehicleSpottedStatus — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange — IMPORTS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange — IMPORTS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.stats_exchange — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:14Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 83 relationships.
