# battle_royale.gui.prb_control.entities.regular.scheduler runtime API

- Module: battle_royale.gui.prb_control.entities.regular.scheduler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:54Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### battle_royale.gui.prb_control.entities.regular.scheduler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseScheduler", 
    "IBattleRoyaleController", 
    "PrimeTimeStatus", 
    "R", 
    "RoyaleScheduler", 
    "SystemMessages", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_eventDispatcher"
  ]
}

### battle_royale.gui.prb_control.entities.regular.scheduler.BaseScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### battle_royale.gui.prb_control.entities.regular.scheduler.BaseScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.BaseScheduler"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.BaseScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.BaseScheduler"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController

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

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.PrimeTimeStatus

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

### battle_royale.gui.prb_control.entities.regular.scheduler.RoyaleScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_RoyaleScheduler__battleRoyaleController", 
    "_RoyaleScheduler__update", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

### battle_royale.gui.prb_control.entities.regular.scheduler.RoyaleScheduler._RoyaleScheduler__update

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.RoyaleScheduler"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.RoyaleScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.RoyaleScheduler"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.RoyaleScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.scheduler.RoyaleScheduler"
}

### battle_royale.gui.prb_control.entities.regular.scheduler.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.prb_control.entities.regular.scheduler.BaseScheduler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.BaseScheduler.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.BaseScheduler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.BaseScheduler.init (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.BaseScheduler — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.scheduler.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.scheduler.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.scheduler.RoyaleScheduler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.RoyaleScheduler._RoyaleScheduler__update (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.RoyaleScheduler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.RoyaleScheduler.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.RoyaleScheduler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.scheduler.RoyaleScheduler.init (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.scheduler.RoyaleScheduler — INHERITS → gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.scheduler — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.regular.scheduler — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.regular.scheduler — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.regular.scheduler — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:09Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 50 relationships.
- 2026-12-13T12:14:54Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 50 relationships.
