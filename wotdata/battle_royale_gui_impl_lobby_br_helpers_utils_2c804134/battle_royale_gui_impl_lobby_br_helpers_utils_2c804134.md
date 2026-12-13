# battle_royale.gui.impl.lobby.br_helpers.utils runtime API

- Module: battle_royale.gui.impl.lobby.br_helpers.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:04Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.br_helpers.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleRoyaleBattleResultsState", 
    "CoinType", 
    "IBattleRoyaleController", 
    "SubMode", 
    "absolute_import", 
    "dependency", 
    "getLobbyStateMachine", 
    "isBattleResultsStateEntered", 
    "setEventInfo"
  ]
}

### battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "getViewKey", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "gui.battle_results.service.PostBattleResultsStateMixin"
  ]
}

### battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.CoinType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BRCOIN", 
    "STPCOIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController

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

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.br_helpers.utils.SubMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "DEFAULT", 
    "STPATRICK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battle_royale.gui.impl.lobby.br_helpers.utils.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.br_helpers.utils.isBattleResultsStateEntered

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.br_helpers.utils.setEventInfo

- Kind: function
- Signature: (*args, **kwargs)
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

- battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState._onEntered (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState._onExited (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState.getNavigationDescription (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState.getViewKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState.registerTransitions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState.serializeParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState — INHERITS → gui.battle_results.service.PostBattleResultsStateMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- battle_royale.gui.impl.lobby.br_helpers.utils.CoinType — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.br_helpers.utils.SubMode — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.br_helpers.utils — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:04Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 49 relationships.
