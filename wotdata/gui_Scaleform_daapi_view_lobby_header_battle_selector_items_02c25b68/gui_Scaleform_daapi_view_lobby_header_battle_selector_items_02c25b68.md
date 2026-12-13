# gui.Scaleform.daapi.view.lobby.header.battle_selector_items runtime API

- Module: gui.Scaleform.daapi.view.lobby.header.battle_selector_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:15Z
- Symbols: 506
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 112, 
  "attribute_names": [
    "ACCOUNT_ATTR", 
    "BATTLES_SELECTOR_ITEMS", 
    "BATTLES_SELECTOR_SQUAD_ITEMS", 
    "BattleRoyalePerfProblems", 
    "EPIC_PERF_GROUP", 
    "EpicBattleItem", 
    "GUI_SETTINGS", 
    "IBattleRoyaleController", 
    "IBattleRoyaleTournamentController", 
    "IEpicBattleMetaGameController", 
    "IEventBattlesController", 
    "ILobbyContext", 
    "IMapboxController", 
    "IMapsTrainingController", 
    "IRankedBattlesController", 
    "IWinbackController", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PrbAction", 
    "PrimeTimeStatus", 
    "QUEUE_TYPE", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "SelectorItem", 
    "SpecialSquadItem", 
    "_BattleRoyaleItem", 
    "_BattleRoyaleSquadItem", 
    "_BattleSelectorItems", 
    "_CommandItem", 
    "_DEFAULT_PAN", 
    "_DEFAULT_SQUAD_PAN", 
    "_DisabledSelectorItem", 
    "_EpicTrainingItem", 
    "_EventBattlesItem", 
    "_EventSquadItem", 
    "_MapboxItem", 
    "_MapboxSquadItem", 
    "_MapsTrainingItem", 
    "_R_BATTLE_MENU", 
    "_R_BATTLE_TYPES", 
    "_R_BR_TOURNAMENT_BUTTON", 
    "_R_HEADER_BUTTONS", 
    "_R_ICONS", 
    "_RandomQueueItem", 
    "_RankedItem", 
    "_SimpleSquadItem", 
    "_SpecBattleItem", 
    "_SquadItem", 
    "_SquadSelectorItems", 
    "_StrongholdsItem", 
    "_TrainingItem", 
    "_WinbackQueueItem", 
    "_addBattleRoyaleSquadType", 
    "_addCommandBattleType", 
    "_addEpicBattleType", 
    "_addEpicTrainingBattleType", 
    "_addEventBattlesType", 
    "_addEventSquadType", 
    "_addMapboxBattleType", 
    "_addMapboxSquadType", 
    "_addMapsTrainingBattleType", 
    "_addRandomBattleType", 
    "_addRankedBattleType", 
    "_addRoyaleBattleType", 
    "_addSimpleSquadType", 
    "_addSpecialBattleType", 
    "_addStrongholdsBattleType", 
    "_addTrainingBattleType", 
    "_addWinbackBattleType", 
    "_createItems", 
    "_createSquadSelectorItems", 
    "_g_items", 
    "_g_squadItems", 
    "_getCycleEndsInStr", 
    "_getCycleStartsAtStr", 
    "_getSeasonInfoStr", 
    "_getTillTimeString", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "areSpecBattlesHidden", 
    "backport", 
    "chain", 
    "clear", 
    "create", 
    "dependency", 
    "g_currentVehicle", 
    "g_prbLoader", 
    "getItems", 
    "getSquadItems", 
    "icons", 
    "int2roman", 
    "isDemonstrator", 
    "isDemonstratorExpert", 
    "isStrongholdsEnabled", 
    "logging", 
    "makeTooltip", 
    "mapbox_helpers", 
    "object", 
    "prbEntityProperty", 
    "selectorUtils", 
    "text_styles", 
    "time_utils", 
    "total_ordering", 
    "typing", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ACCOUNT_ATTR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ADMIN", 
    "ALPHA", 
    "AOGAS", 
    "ARENA_CHANGE", 
    "BATTLE_TYPE_CHANGE", 
    "CBETA", 
    "CHAT_ADMIN", 
    "CLAN", 
    "DAILY_BONUS_1", 
    "DAILY_BONUS_2", 
    "DAILY_MULTIPLIED_XP", 
    "EXCLUDED_FROM_FAIRPLAY", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "MERCENARY", 
    "NEWBIE_FEATURES_DISABLED", 
    "OBETA", 
    "OUT_OF_SESSION_WALLET", 
    "PAYMENTS", 
    "PREMIUM", 
    "RANDOM_BATTLES", 
    "RATING", 
    "ROAMING", 
    "STATISTICS", 
    "SUSPENDED", 
    "USER_INFO"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.BattleRoyalePerfProblems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EPIC_PERF_GROUP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_EpicBattleItem__epicController", 
    "_EpicBattleItem__getPerformanceAlarmStr", 
    "_EpicBattleItem__getScheduleStr", 
    "_doSelect", 
    "_update", 
    "getFormattedLabel", 
    "isRandomBattle", 
    "isShowEventIndication"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem._EpicBattleItem__getPerformanceAlarmStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem._EpicBattleItem__getScheduleStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem._doSelect

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem.getFormattedLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem.isRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem.isShowEventIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "getParticipants", 
    "getSelectedToken", 
    "getTokens", 
    "isAvailable", 
    "isSelected", 
    "join", 
    "leave", 
    "leaveBattleRoyaleTournament", 
    "leaveCurrentAndJoinToAnotherTournament", 
    "notReady", 
    "onSelectBattleRoyaleTournament", 
    "onUpdatedParticipants", 
    "ready", 
    "resetReady", 
    "selectBattleRoyaleTournament", 
    "updateParticipants"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.getParticipants

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.getSelectedToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.isSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.join

- Kind: method
- Signature: (self, tokenStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Kind: method
- Signature: (self, tournamentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.notReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.ready

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.resetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.selectBattleRoyaleTournament

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.updateParticipants

- Kind: method
- Signature: (self, participants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getConfig", 
    "isAvailable", 
    "isEnabled", 
    "isFrozen", 
    "onPrimeTimeStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "getConfig", 
    "getPageCtx", 
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle", 
    "isMapsTrainingEnabled", 
    "isMapsTrainingPrbActive", 
    "isValid", 
    "onEnter", 
    "onExit", 
    "onUpdated", 
    "preferences", 
    "requestInitialDataFromServer", 
    "reset", 
    "selectMapsTrainingMode", 
    "selectRandomMode", 
    "setExitSoundState", 
    "setSelectedMap", 
    "setSelectedTeam", 
    "setSelectedVehicle", 
    "showMapsTrainingQueue", 
    "updateSelectedVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.getPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.getSelectedMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.getSelectedTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.isMapsTrainingEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.isMapsTrainingPrbActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.onEnter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.onExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.preferences

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.requestInitialDataFromServer

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.selectMapsTrainingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.setExitSoundState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.setSelectedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.setSelectedTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.setSelectedVehicle

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.showMapsTrainingQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.updateSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "HISTORICAL", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANKED", 
    "SORTIE", 
    "STORY_MODE", 
    "UNIT", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "_data", 
    "_doSelect", 
    "_isDisabled", 
    "_isExtra", 
    "_isKnownBattleType", 
    "_isLocked", 
    "_isNew", 
    "_isSelected", 
    "_isVisible", 
    "_label", 
    "_order", 
    "_selectorType", 
    "_update", 
    "getData", 
    "getFightButtonHighlight", 
    "getFightButtonLabel", 
    "getFormattedLabel", 
    "getHighlightLinkage", 
    "getLabel", 
    "getLargerIcon", 
    "getOrder", 
    "getSelectorType", 
    "getSmallIcon", 
    "getSpecialBGIcon", 
    "getVO", 
    "hasSparksAnimation", 
    "isDemoButtonDisabled", 
    "isDisabled", 
    "isExtra", 
    "isLocked", 
    "isRandomBattle", 
    "isSelected", 
    "isSelectorBtnEnabled", 
    "isShowEventIndication", 
    "isShowNewIndicator", 
    "isVisible", 
    "lobbyContext", 
    "select", 
    "setLocked", 
    "update"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem._doSelect

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem._isKnownBattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getFightButtonHighlight

- Kind: method
- Signature: (self, isNewbie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getFightButtonLabel

- Kind: method
- Signature: (self, state, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getFormattedLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getHighlightLinkage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getLargerIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getSelectorType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getSpecialBGIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.hasSparksAnimation

- Kind: method
- Signature: (self, isNewbie, hasEventIndication)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isDemoButtonDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isSelectorBtnEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isShowEventIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isShowNewIndicator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.select

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.setLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_update", 
    "getVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_BattleRoyaleItem__battleRoyaleController", 
    "_BattleRoyaleItem__getIsVisible", 
    "_BattleRoyaleItem__getPerformanceAlarmStr", 
    "_BattleRoyaleItem__getScheduleStr", 
    "_doSelect", 
    "_update", 
    "getFormattedLabel", 
    "getVO", 
    "isRandomBattle", 
    "isShowEventIndication"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._BattleRoyaleItem__getIsVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._BattleRoyaleItem__getPerformanceAlarmStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._BattleRoyaleItem__getScheduleStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._doSelect

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem.getFormattedLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem.isRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem.isShowEventIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleRoyaleSquadItem__battleRoyaleController", 
    "_update", 
    "getSmallIcon", 
    "getSpecialBGIcon"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem.getSpecialBGIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_BattleSelectorItems__lobbyContext", 
    "_getDefaultPAN", 
    "_winbackController", 
    "allItems", 
    "fini", 
    "getItems", 
    "getSelected", 
    "getVOs", 
    "hasEventIndication", 
    "hasNew", 
    "init", 
    "isDemoButtonEnabled", 
    "isDemonstrator", 
    "isSelected", 
    "select", 
    "update", 
    "validateAccountAttrs"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems._getDefaultPAN

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.allItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.getSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.getVOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.hasEventIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.hasNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.isDemoButtonEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.isDemonstrator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.isSelected

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.validateAccountAttrs

- Kind: method
- Signature: (self, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_update", 
    "isRandomBattle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem.isRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DEFAULT_PAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DEFAULT_SQUAD_PAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_update", 
    "select", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem.select

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem.update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_update", 
    "getFightButtonLabel", 
    "getFormattedLabel", 
    "select"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem.getFightButtonLabel

- Kind: method
- Signature: (self, state, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem.getFormattedLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem.select

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventBattlesItem__eventBattlesCtrl", 
    "_update", 
    "isRandomBattle", 
    "isShowEventIndication"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem.isRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem.isShowEventIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventSquadItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EventSquadItem__eventBattlesCtrl", 
    "getSmallIcon"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventSquadItem.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventSquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_MapboxItem__getIsVisible", 
    "_MapboxItem__getScheduleStr", 
    "_MapboxItem__mapboxCtrl", 
    "_doSelect", 
    "_update", 
    "getFormattedLabel", 
    "getVO", 
    "isRandomBattle", 
    "isShowEventIndication"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem._MapboxItem__getIsVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem._MapboxItem__getScheduleStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem._doSelect

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem.getFormattedLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem.isRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem.isShowEventIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_MapboxSquadItem__mapboxCtrl", 
    "_update", 
    "getSmallIcon"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_doSelect", 
    "_update", 
    "isRandomBattle", 
    "mapsTrainingController", 
    "setLocked"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem._doSelect

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem.isRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem.setLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_update", 
    "_winbackController", 
    "isDemoButtonDisabled", 
    "isRandomBattle", 
    "isVisible", 
    "setLocked"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem.isDemoButtonDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem.isRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem.setLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_RankedItem__getAvailabilityStr", 
    "_update", 
    "getFormattedLabel", 
    "getSpecialBGIcon", 
    "isRandomBattle", 
    "isShowEventIndication", 
    "rankedController", 
    "select"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem._RankedItem__getAvailabilityStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.getFormattedLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.getSpecialBGIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.isRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.isShowEventIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.select

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SimpleSquadItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SimpleSquadItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SimpleSquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SpecBattleItem__battleRoyaleController", 
    "_SpecBattleItem__battleRoyaleTournamentController", 
    "_update", 
    "getFightButtonLabel", 
    "prbEntity"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem.getFightButtonLabel

- Kind: method
- Signature: (self, state, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_createTooltip", 
    "getFormattedLabel", 
    "getPrebattleType", 
    "getSmallIcon", 
    "getVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem._createTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem.getFormattedLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadSelectorItems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDefaultPAN"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadSelectorItems._getDefaultPAN

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._StrongholdsItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_update", 
    "isRandomBattle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._StrongholdsItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._StrongholdsItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._StrongholdsItem.isRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._StrongholdsItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_update", 
    "getFightButtonLabel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem.getFightButtonLabel

- Kind: method
- Signature: (self, state, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_update", 
    "isDemoButtonDisabled", 
    "isShowEventIndication", 
    "isShowNewIndicator", 
    "isVisible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem.isDemoButtonDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem.isShowEventIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem.isShowNewIndicator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addBattleRoyaleSquadType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addCommandBattleType

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addEpicBattleType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addEpicTrainingBattleType

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addEventBattlesType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addEventSquadType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addMapboxBattleType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addMapboxSquadType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addMapsTrainingBattleType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addRandomBattleType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addRankedBattleType

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addRoyaleBattleType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addSimpleSquadType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addSpecialBattleType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addStrongholdsBattleType

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addTrainingBattleType

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addWinbackBattleType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._createItems

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._createSquadSelectorItems

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._g_items

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._g_squadItems

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._getCycleEndsInStr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._getCycleStartsAtStr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._getSeasonInfoStr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._getTillTimeString

- Kind: function
- Signature: (timeStamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._logger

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

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.areSpecBattlesHidden

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.clear

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.create

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.getItems

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.getSquadItems

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.isDemonstrator

- Kind: function
- Signature: (attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.isDemonstratorExpert

- Kind: function
- Signature: (attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.isStrongholdsEnabled

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.object

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.object.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.object"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.total_ordering

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.viewvalues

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

- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.BattleRoyalePerfProblems — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EPIC_PERF_GROUP — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem._EpicBattleItem__getPerformanceAlarmStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem._EpicBattleItem__getScheduleStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem._doSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem.getFormattedLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem.isShowEventIndication (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.join (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.leave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.notReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.ready (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController.isFrozen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.showSurvey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.surveyManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.getQuestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem._doSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem._isKnownBattleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getFightButtonHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getFightButtonLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getFormattedLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getHighlightLinkage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getLargerIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getSelectorType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getSpecialBGIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.hasSparksAnimation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isDemoButtonDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isExtra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isSelectorBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isShowEventIndication (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isShowNewIndicator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.setLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._BattleRoyaleItem__getIsVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._BattleRoyaleItem__getPerformanceAlarmStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._BattleRoyaleItem__getScheduleStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._doSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem.getFormattedLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem.isShowEventIndication (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem.getSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem.getSpecialBGIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems._getDefaultPAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.getSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.getVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.hasEventIndication (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.hasNew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.isSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.validateAccountAttrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.allItems (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.isDemoButtonEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.isDemonstrator (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem.getFightButtonLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem.getFormattedLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem.isShowEventIndication (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventSquadItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventSquadItem.getSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventSquadItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem._MapboxItem__getIsVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem._MapboxItem__getScheduleStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem._doSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem.getFormattedLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem.isShowEventIndication (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem.getSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem._doSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem.setLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem.isDemoButtonDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem.setLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem._RankedItem__getAvailabilityStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.getFormattedLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.getSpecialBGIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.isShowEventIndication (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SimpleSquadItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SimpleSquadItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SimpleSquadItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem.getFightButtonLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem.prbEntity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem._createTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem.getFormattedLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem.getPrebattleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem.getSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadSelectorItems — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadSelectorItems._getDefaultPAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadSelectorItems — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._StrongholdsItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._StrongholdsItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._StrongholdsItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._StrongholdsItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._StrongholdsItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem.getFightButtonLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem.isDemoButtonDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem.isShowEventIndication (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem.isShowNewIndicator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.object — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.object.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.object — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → gui.mapbox.mapbox_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:15Z | runtime_introspection | Read-only REPL inventory: 506 symbols and 476 relationships.
