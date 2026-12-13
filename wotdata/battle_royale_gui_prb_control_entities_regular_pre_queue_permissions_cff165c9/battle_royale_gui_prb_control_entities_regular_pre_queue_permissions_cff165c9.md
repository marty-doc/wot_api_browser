# battle_royale.gui.prb_control.entities.regular.pre_queue.permissions runtime API

- Module: battle_royale.gui.prb_control.entities.regular.pre_queue.permissions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:53Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BattleRoyalePermissions", 
    "IBattleRoyaleController", 
    "PreQueuePermissions", 
    "PrimeTimeStatus", 
    "absolute_import", 
    "dependency", 
    "time_utils"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.BattleRoyalePermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BattleRoyalePermissions__battleRoyaleController", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.BattleRoyalePermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.BattleRoyalePermissions"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PrimeTimeStatus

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.BattleRoyalePermissions — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.BattleRoyalePermissions.canCreateSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.BattleRoyalePermissions — INHERITS → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions — INHERITS → gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:09Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 46 relationships.
