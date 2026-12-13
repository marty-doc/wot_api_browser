# gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:30Z
- Symbols: 284
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleStatisticDataControllerMeta", 
    "BattleStatisticsDataController", 
    "BigWorld", 
    "GAME", 
    "GRAPHICS", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "INGAME_GUI", 
    "INVALIDATE_OP", 
    "ISettingsCore", 
    "IVehiclesAndPersonalInvitationsController", 
    "MISSIONS_STATES", 
    "PERSONAL_MISSIONS_30", 
    "PERSONAL_STATUS", 
    "RES_ICONS", 
    "VEHICLE_VIEW_STATE", 
    "_BOOL_SETTING_TO_BIT", 
    "_createExchangeCtx", 
    "_makePersonalStatusFromSettingsDiff", 
    "_makePersonalStatusFromSettingsStorage", 
    "absolute_import", 
    "broker", 
    "dependency", 
    "g_messengerEvents", 
    "icons", 
    "team_overrides", 
    "text_styles", 
    "viewitems", 
    "vos_collections"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BATTLE_CTRL_ID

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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "as_addVehiclesInfoS", 
    "as_refreshS", 
    "as_resetFragsS", 
    "as_setArenaInfoS", 
    "as_setFragsS", 
    "as_setPersonalStatusS", 
    "as_setQuestStatusS", 
    "as_setQuestsInfoS", 
    "as_setUserTagsS", 
    "as_setVehiclesDataS", 
    "as_updateInvitationsStatusesS", 
    "as_updatePersonalStatusS", 
    "as_updatePlayerStatusS", 
    "as_updatePriorityChatCommandS", 
    "as_updateQuestHeaderProgressS", 
    "as_updateQuestProgressS", 
    "as_updateTriggeredChatCommandsS", 
    "as_updateUserTagsS", 
    "as_updateVehicleStatusS", 
    "as_updateVehiclesInfoS", 
    "as_updateVehiclesStatsS", 
    "onRefreshComplete"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_addVehiclesInfoS

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_refreshS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_resetFragsS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setArenaInfoS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setFragsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setPersonalStatusS

- Kind: method
- Signature: (self, bitmask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setQuestStatusS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setQuestsInfoS

- Kind: method
- Signature: (self, data, setForce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setUserTagsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setVehiclesDataS

- Kind: method
- Signature: (self, vehData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateInvitationsStatusesS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updatePersonalStatusS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updatePlayerStatusS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updatePriorityChatCommandS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateQuestHeaderProgressS

- Kind: method
- Signature: (self, headerProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateQuestProgressS

- Kind: method
- Signature: (self, condID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateTriggeredChatCommandsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateUserTagsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateVehicleStatusS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateVehiclesInfoS

- Kind: method
- Signature: (self, upVehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateVehiclesStatsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.onRefreshComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController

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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__canDisplayPMMission

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__clearMissionConditionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__clearTeamOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__doFullQuestUIUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__getStatusData

- Kind: method
- Signature: (self, selectedQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__getTeamOverrides

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__isEnemyTeam

- Kind: method
- Signature: (self, arenaDP, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onFullConditionsUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onHeaderProgressesUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onQuestProgressUpdate

- Kind: method
- Signature: (self, progressID, conditionVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onVOIPChannelStateToggled

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__setArenaDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__setPersonalStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__updatePersonalPrebattleID

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__updateQuestStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__updateSquadRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._createExchangeBroker

- Kind: method
- Signature: (self, exchangeCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._createExchangeCollector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._getArenaWinTextShort

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.getStatsCollector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateInvitationsStatuses

- Kind: method
- Signature: (self, vos, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateUserTags

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateUsersTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS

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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS.getColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS.getCustomColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS.getScreenConstants

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext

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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1095, 
  "attribute_names": [
    "AIM_ZOOM", 
    "ATTACKREASON_ARTILLERYPROTECTION", 
    "ATTACKREASON_ARTILLERY_SECTOR", 
    "ATTACKREASON_BOMBERS", 
    "BATTLECOMMUNICATION_HINT_DESCRIPTION", 
    "BATTLECOMMUNICATION_HINT_PRESS", 
    "BATTLEENDWARNING_TEXT", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_W2GT_WARNING_GETTINGDATAERROR", 
    "BATTLEMESSENGER_W2GT_WARNING_NODATA", 
    "BATTLEPROGRESS_HINT_DESCRIPTION", 
    "BATTLEPROGRESS_HINT_NOBINDINGKEY", 
    "BATTLEPROGRESS_HINT_PRESS", 
    "BATTLE_NOTIFIER_LOSE", 
    "BATTLE_NOTIFIER_TIE", 
    "BATTLE_NOTIFIER_WIN", 
    "BOT_BOSS", 
    "BOT_ELITE", 
    "BURNOUT_HINT_ENGINEDAMAGED", 
    "BURNOUT_HINT_ENGINEDAMAGEWARNING", 
    "CHAT_EXAMPLE_AFFIRMATIVE", 
    "CHAT_EXAMPLE_ATTACK_ENEMY", 
    "CHAT_EXAMPLE_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_ATK", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_DEF", 
    "CHAT_EXAMPLE_ATTENTION_TO_CELL", 
    "CHAT_EXAMPLE_ATTENTION_TO_POSITION", 
    "CHAT_EXAMPLE_ENUM", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_EAST", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_WEST", 
    "CHAT_EXAMPLE_GOING_THERE", 
    "CHAT_EXAMPLE_HELP_ME", 
    "CHAT_EXAMPLE_HELP_ME_EX", 
    "CHAT_EXAMPLE_NEGATIVE", 
    "CHAT_EXAMPLE_OVERHEATED_GUN", 
    "CHAT_EXAMPLE_POSITIVE", 
    "CHAT_EXAMPLE_RELOADING_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_GUN", 
    "CHAT_EXAMPLE_RELOADING_READY", 
    "CHAT_EXAMPLE_RELOADING_READY_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_UNAVAILABLE", 
    "CHAT_EXAMPLE_SPG_AIM_AREA", 
    "CHAT_EXAMPLE_SUPPORTING_ALLY", 
    "CHAT_EXAMPLE_THANKS", 
    "CHAT_EXAMPLE_TURN_BACK", 
    "CHAT_SHORTCUTS_AFFIRMATIVE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ATTACKING_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_EMPTY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_RELOADING", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_CELL", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION_GRIDINFO", 
    "CHAT_SHORTCUTS_DEFENDING_BASE", 
    "CHAT_SHORTCUTS_DEFENDING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ENUM", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_EAST", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_WEST", 
    "CHAT_SHORTCUTS_GOING_THERE", 
    "CHAT_SHORTCUTS_GOING_THERE_GRIDINFO", 
    "CHAT_SHORTCUTS_HELP_ME", 
    "CHAT_SHORTCUTS_HELP_ME_EX", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_NEGATIVE", 
    "CHAT_SHORTCUTS_OVERHEATED_GUN", 
    "CHAT_SHORTCUTS_POSITIVE", 
    "CHAT_SHORTCUTS_RELOADING_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_GUN", 
    "CHAT_SHORTCUTS_RELOADING_READY", 
    "CHAT_SHORTCUTS_RELOADING_READY_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_UNAVAILABLE", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_EMPTY_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING_GRIDINFO", 
    "CHAT_SHORTCUTS_SUPPORTING_ALLY", 
    "CHAT_SHORTCUTS_THANKS", 
    "CHAT_SHORTCUTS_TURN_BACK", 
    "COLORSETTINGSTIPPANEL_BTNLABEL", 
    "COMMANDERCAM_HINT_DESCRIPTION", 
    "CONSUMABLES_PANEL_EQUIPMENT_COOLDOWNSECONDS", 
    "CONSUMABLES_PANEL_EQUIPMENT_TOOLTIP_EMPTY", 
    "COUNTRIBBONS_MULTISEPARATOR", 
    "CRUISE_CTRL_SPEEDMETRIC", 
    "DAMAGEINDICATOR_FRIENDLYFIRE_NODAMAGELABEL", 
    "DAMAGEINDICATOR_MULTIPLIER", 
    "DAMAGELOG_MULTIPLIER", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_CR", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_HE", 
    "DAMAGELOG_SHELLTYPE_HIGH_EXPLOSIVE", 
    "DAMAGELOG_SHELLTYPE_HOLLOW_CHARGE", 
    "DAMAGE_PANEL_CREW_COMMANDER_DESTROYED", 
    "DAMAGE_PANEL_CREW_COMMANDER_NORMAL", 
    "DAMAGE_PANEL_CREW_DRIVER_DESTROYED", 
    "DAMAGE_PANEL_CREW_DRIVER_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER1_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER2_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER1_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER2_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_NORMAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_NORMAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_NORMAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_ENGINE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_GUN_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_GUN_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_GUN_NORMAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_RADIO_NORMAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TRACK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_NORMAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_WHEEL_NORMAL", 
    "DANGER_ZONE_INDICATOR", 
    "DESTROYTIMER_LIFTOVER", 
    "DEVICES_AMMO_BAY", 
    "DEVICES_CHASSIS", 
    "DEVICES_ENGINE", 
    "DEVICES_FUEL_TANK", 
    "DEVICES_GUN", 
    "DEVICES_LEFT_TRACK", 
    "DEVICES_RADIO", 
    "DEVICES_RIGHT_TRACK", 
    "DEVICES_SURVEING_DEVICE", 
    "DEVICES_TRACK", 
    "DEVICES_TRACK_LEFT", 
    "DEVICES_TRACK_MAIN", 
    "DEVICES_TRACK_OUTER", 
    "DEVICES_TRACK_RIGHT", 
    "DEVICES_TURRET_ROTATOR", 
    "DEVICES_WHEEL", 
    "DEVMAPS_HINT_DESCRIPTION", 
    "DEVMAPS_HINT_PRESS", 
    "DEVMAPS_MAPINFO_INFO", 
    "DEVMAPS_MAPINFO_TEXT", 
    "DISTANCE_METERS", 
    "DYNAMICSQUAD_ALLY_ADD", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_CLAN", 
    "DYNAMICSQUAD_ALLY_ANONYMIZE

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.chat_example

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.chat_shortcuts

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.efficiencyribbons

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.getRewardWindowBtnLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.getRewardWindowDescText

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.getRewardWindowHeader

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.getRewardWindowSubHeader

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.siegeModeHint

- Kind: method
- Signature: (cls, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INVALIDATE_OP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "INVITATION_DELIVERY_STATUS", 
    "NONE", 
    "PLAYER_STATUS", 
    "PREBATTLE_CHANGED", 
    "SORTING", 
    "VEHICLE_INFO", 
    "VEHICLE_ISTATS", 
    "VEHICLE_STATS", 
    "VEHICLE_STATUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IVehiclesAndPersonalInvitationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getCtrlScope"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController", 
    "gui.battle_control.arena_info.interfaces.IPersonalInvitationsController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IVehiclesAndPersonalInvitationsController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IVehiclesAndPersonalInvitationsController"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.MISSIONS_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPLETED", 
    "DISABLED", 
    "EVENT_STATUS", 
    "FULL_COMPLETED", 
    "IN_PROGRESS", 
    "IS_ON_PAUSE", 
    "NONE", 
    "NOT_AVAILABLE", 
    "WRONG_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.PERSONAL_MISSIONS_30

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 273, 
  "attribute_names": [
    "CAMPAIGNSELECTOR_COMPLETEDALL_SUBTITLE", 
    "CAMPAIGNSELECTOR_COMPLETEDALL_TITLE", 
    "CAMPAIGNSELECTOR_LOCKED", 
    "CAMPAIGNSELECTOR_OPERATION_TOOLTIP_LOCKED", 
    "CAMPAIGNSELECTOR_STATUS_BUTTON_ACTIVATE", 
    "CAMPAIGNSELECTOR_STATUS_BUTTON_SWITCHCAMPAIGN", 
    "CAMPAIGNSELECTOR_STATUS_BUTTON_SWITCHCAMPAIGNS", 
    "CAMPAIGNSELECTOR_STATUS_BUTTON_TOOLTIP", 
    "CAMPAIGNSELECTOR_STATUS_COMPLETED_FIRSTTWO", 
    "CAMPAIGNSELECTOR_STATUS_COMPLETED_THIRD", 
    "CAMPAIGNSELECTOR_STATUS_TEXT_ACTIVATE", 
    "CAMPAIGNSELECTOR_STATUS_TEXT_SWITCHCAMPAIGN", 
    "CAMPAIGNSELECTOR_STATUS_TEXT_SWITCHCAMPAIGNS", 
    "CAMPAIGNSELECTOR_STATUS_TOOLTIP_FIRSTTWO", 
    "CAMPAIGNSELECTOR_STATUS_TOOLTIP_THIRD", 
    "CAMPAIGNSELECTOR_STATUS_TOOLTIP_TITLE", 
    "COMMON_CATEGORY_ASSAULT", 
    "COMMON_CATEGORY_SNIPER", 
    "COMMON_CATEGORY_SUPPORT", 
    "COMMON_ROLE_ASSAULT", 
    "COMMON_ROLE_BREAKTHROUGH", 
    "COMMON_ROLE_SNIPER", 
    "COMMON_ROLE_SUPPORT", 
    "COMMON_ROLE_UNIVERSAL", 
    "CONDITIONS_REQUIREDVEHICLE_BOTTOMLABEL", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_1", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_10", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_11", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_12", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_13", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_14", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_15", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_2", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_3", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_4", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_5", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_6", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_7", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_8", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_9", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_1", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_10", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_11", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_12", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_13", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_14", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_15", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_2", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_3", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_4", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_5", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_6", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_7", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_8", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_9", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_1", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_10", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_11", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_12", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_13", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_14", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_15", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_2", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_3", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_4", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_5", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_6", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_7", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_8", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_9", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_1", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_10", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_11", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_12", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_13", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_14", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_15", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_2", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_3", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_4", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_5", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_6", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_7", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_8", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_9", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_1", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_10", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_11", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_12", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_13", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_14", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_15", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_2", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_3", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_4", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_5", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_6", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_7", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_8", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_9", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_1", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_10", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_11", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_12", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_13", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_14", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_15", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_2", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_3", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_4", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_5", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_6", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_7", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_8", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_9", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_1", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_10", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_11", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_12", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_13", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_14", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_15", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_2", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_3", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_4", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_5", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_6", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_7", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_8", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_9", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_1", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_10", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_11", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_12", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_13", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_14", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_15", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_2", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_3", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_4", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_5", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_6", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_7", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_8", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_9", 
    "MAIN_ADDITIONALMISSION_TEXT_COMPLETED", 
    "MAIN_ADDITIONALMISSION_TEXT_DAILY", 
    "MAIN_ADDITIONALMISSION_TEXT_WEEKLY", 
    "MAIN_ADDITIONALMISSION_TITLE_DAILY", 
    "MAIN_ADDITIONALMISSION_TITLE_WEEKLY", 
    "MAIN_ASSEMBLING_COMPONENT", 
    "MAIN_BANNER_TITLE", 
    "MAIN_CHAIN_ALL_NAME_ENUM", 
    "MAIN_CHAIN_ASSAULT_NAME", 
    "MAIN_CHAIN_SNIPER_NAME", 
    "MAIN_CHAIN_SUPPORT_NAME", 
    "MAIN_COMPLETE_BUTTON", 
    "MAIN_COMPLETE_DESCRIPTION_CAMPAIGNFINISHED", 
    "MAIN_COMPLETE_DESCRIPTION_NOTALLCOMPLETED", 
    "MAIN_COMPLETE_DESCRIPTION_NOTALLCOMPLETEDWITHHONOR", 
    "MAIN_COMPLETE_TITLE", 
    "MAIN_MENUITEM_STATE_ACTIVE", 
    "MAIN_MENUITEM_STATE_AVAILABLE", 
    "MAIN_MENUITEM_STATE_COMPLETED", 
    "MAIN_MENUITEM_STATE_COMPLETEDWITHHONORS", 
    "MAIN_MENUITEM_STATE_UNAVAILABLE", 
    "MAIN_MENUITEM_TOOLTIP_VIDEOINTRO", 
    "MAIN_MISSIONS_BUTTON_TOOLTIP_TOACTIVEMISSION", 
    "MAIN_MISSIONS_CARD_TOOLTIP_DONE", 
    "MAIN_MISSIONS_CARD_TOOLTIP_LOCKED", 
    "MAIN_MISSIONS_CATEGORY_DESCRIPTION", 
    "MAIN_MISSIONS_CATEGORY_VEHICLES_ASSAULT", 
    "MAIN_MISSIONS_CATEGORY_VEHICLES_SNIPER", 
    "MAIN_MISSIONS_CATEGORY_VEHICLES_SUPPORT", 
    "MAIN_MISSION_COUNTER", 
    "MAIN_MISSION_MISSION_QUEST_SEPARATOR", 
    "MAIN_MISSION_SUBTITLE", 
    "MAIN_MISSION_TEXT_ALERT", 
    "MAIN_MISSION_TEXT_COMPLETED", 
    "MAIN_OPERATION_BUTTON_A

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.PERSONAL_MISSIONS_30.chainNameByRole

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.PERSONAL_MISSIONS_30"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.PERSONAL_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CAN_SEND_INVITE_TO_ALLY", 
    "CAN_SEND_INVITE_TO_ENEMY", 
    "DEFAULT", 
    "IS_COLOR_BLIND", 
    "IS_VEHICLE_COUNTER_SHOWN", 
    "IS_VEHICLE_LEVEL_SHOWN", 
    "SHOW_ALLY_INVITES", 
    "SHOW_ENEMY_INVITES", 
    "SQUAD_RESTRICTIONS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl._createExchangeCtx

- Kind: function
- Signature: (battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl._makePersonalStatusFromSettingsDiff

- Kind: function
- Signature: (diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl._makePersonalStatusFromSettingsStorage

- Kind: function
- Signature: (settingsCore)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.viewitems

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

- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_addVehiclesInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_refreshS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_resetFragsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setArenaInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setFragsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setPersonalStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setQuestStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setQuestsInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setUserTagsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_setVehiclesDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateInvitationsStatusesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updatePersonalStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updatePlayerStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updatePriorityChatCommandS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateQuestHeaderProgressS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateQuestProgressS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateTriggeredChatCommandsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateUserTagsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateVehicleStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateVehiclesInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.as_updateVehiclesStatsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta.onRefreshComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticDataControllerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__canDisplayPMMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__clearMissionConditionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__clearTeamOverrides (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__doFullQuestUIUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__getStatusData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__getTeamOverrides (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__isEnemyTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onFullConditionsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onHeaderProgressesUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onQuestProgressUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onVOIPChannelStateToggled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__setArenaDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__setPersonalStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__updatePersonalPrebattleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__updateQuestStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._BattleStatisticsDataController__updateSquadRestrictions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._createExchangeBroker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._createExchangeCollector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._getArenaWinTextShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.getControllerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.getStatsCollector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateInvitationsStatuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateUserTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateUsersTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.startControl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.stopControl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — INHERITS → gui.Scaleform.daapi.view.meta.BattleStatisticDataControllerMeta.BattleStatisticDataControllerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController — INHERITS → gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.GRAPHICS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.chat_example (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INGAME_GUI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.INVALIDATE_OP — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IVehiclesAndPersonalInvitationsController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IVehiclesAndPersonalInvitationsController.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IVehiclesAndPersonalInvitationsController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.IVehiclesAndPersonalInvitationsController — INHERITS → gui.battle_control.arena_info.interfaces.IPersonalInvitationsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.MISSIONS_STATES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.PERSONAL_MISSIONS_30 — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.PERSONAL_MISSIONS_30.chainNameByRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.PERSONAL_MISSIONS_30 — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.PERSONAL_STATUS — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl — IMPORTS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl — IMPORTS → gui.battle_control.arena_info.team_overrides (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl — IMPORTS → gui.battle_control.arena_info.vos_collections (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:30Z | runtime_introspection | Read-only REPL inventory: 284 symbols and 288 relationships.
