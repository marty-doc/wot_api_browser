# gui.Scaleform.daapi.view.battle.shared.stats_exchange runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.stats_exchange
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:29Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.stats_exchange

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BattleStatisticsDataController", 
    "absolute_import", 
    "broker", 
    "createExchangeBroker", 
    "player", 
    "stats_ctrl", 
    "vehicle", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController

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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__canDisplayPMMission

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__clearMissionConditionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__clearTeamOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__doFullQuestUIUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getStatusData

- Kind: method
- Signature: (self, selectedQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getTeamOverrides

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__isEnemyTeam

- Kind: method
- Signature: (self, arenaDP, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onFullConditionsUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onHeaderProgressesUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onQuestProgressUpdate

- Kind: method
- Signature: (self, progressID, conditionVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onVOIPChannelStateToggled

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__setArenaDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__setPersonalStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updatePersonalPrebattleID

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updateQuestStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updateSquadRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._createExchangeBroker

- Kind: method
- Signature: (self, exchangeCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._createExchangeCollector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._getArenaWinTextShort

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.getStatsCollector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateInvitationsStatuses

- Kind: method
- Signature: (self, vos, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateUserTags

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateUsersTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.createExchangeBroker

- Kind: function
- Signature: (exchangeCtx)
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

- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__canDisplayPMMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__clearMissionConditionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__clearTeamOverrides (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__doFullQuestUIUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getStatusData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__getTeamOverrides (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__isEnemyTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onFullConditionsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onHeaderProgressesUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onQuestProgressUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onVOIPChannelStateToggled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__setArenaDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__setPersonalStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updatePersonalPrebattleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updateQuestStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._BattleStatisticsDataController__updateSquadRestrictions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._createExchangeBroker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._createExchangeCollector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._getArenaWinTextShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.getControllerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.getStatsCollector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateInvitationsStatuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateUserTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateUsersTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.startControl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.stopControl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — INHERITS → gui.Scaleform.daapi.view.meta.BattleStatisticDataControllerMeta.BattleStatisticDataControllerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.BattleStatisticsDataController — INHERITS → gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange — IMPORTS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange — IMPORTS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.player (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange — IMPORTS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange — IMPORTS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:29Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 48 relationships.
