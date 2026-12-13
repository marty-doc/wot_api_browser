# gui.battle_results.composer runtime API

- Module: gui.battle_results.composer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:35Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### gui.battle_results.composer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "CyberSportStatsComposer", 
    "EpicStatsComposer", 
    "IBattleResultStatsCtrl", 
    "IMapsTrainingController", 
    "MapsTrainingStatsComposer", 
    "RandomBattleResultStatsCtrl", 
    "RankedBattlesStatsComposer", 
    "RegularStatsComposer", 
    "StatsComposer", 
    "StrongholdBattleStatsComposer", 
    "StrongholdSortieBattleStatsComposer", 
    "base", 
    "dependency", 
    "event_dispatcher", 
    "registerBattleResultStatsCtrl", 
    "showLegacyBattleResultsWindow", 
    "templates", 
    "typing"
  ]
}

### gui.battle_results.composer.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.battle_results.composer.CyberSportStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

### gui.battle_results.composer.EpicStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_registerTabs"
  ], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

### gui.battle_results.composer.EpicStatsComposer._registerTabs

- Kind: method
- Signature: (self, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.EpicStatsComposer"
}

### gui.battle_results.composer.IBattleResultStatsCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CTRL_IMPL_TYPE_FLASH", 
    "CTRL_IMPL_TYPE_GAMEFACE", 
    "clear", 
    "ctrlImplType", 
    "getResults", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "representativeArenaBonusType", 
    "setResults"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.composer.IBattleResultStatsCtrl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IBattleResultStatsCtrl"
}

### gui.battle_results.composer.IBattleResultStatsCtrl.ctrlImplType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.composer.IBattleResultStatsCtrl"
}

### gui.battle_results.composer.IBattleResultStatsCtrl.getResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IBattleResultStatsCtrl"
}

### gui.battle_results.composer.IBattleResultStatsCtrl.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IBattleResultStatsCtrl"
}

### gui.battle_results.composer.IBattleResultStatsCtrl.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IBattleResultStatsCtrl"
}

### gui.battle_results.composer.IBattleResultStatsCtrl.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IBattleResultStatsCtrl"
}

### gui.battle_results.composer.IBattleResultStatsCtrl.representativeArenaBonusType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IBattleResultStatsCtrl"
}

### gui.battle_results.composer.IBattleResultStatsCtrl.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IBattleResultStatsCtrl"
}

### gui.battle_results.composer.IMapsTrainingController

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

### gui.battle_results.composer.IMapsTrainingController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.getPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.getSelectedMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.getSelectedTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.isMapsTrainingEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.isMapsTrainingPrbActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.onEnter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.onExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.preferences

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.requestInitialDataFromServer

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.selectMapsTrainingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.setExitSoundState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.setSelectedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.setSelectedTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.setSelectedVehicle

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.showMapsTrainingQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.IMapsTrainingController.updateSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

### gui.battle_results.composer.MapsTrainingStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_fromNotifications", 
    "clear", 
    "getVO", 
    "mapsTrainingController", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
  ]
}

### gui.battle_results.composer.MapsTrainingStatsComposer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.MapsTrainingStatsComposer"
}

### gui.battle_results.composer.MapsTrainingStatsComposer.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.MapsTrainingStatsComposer"
}

### gui.battle_results.composer.MapsTrainingStatsComposer.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.MapsTrainingStatsComposer"
}

### gui.battle_results.composer.MapsTrainingStatsComposer.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.MapsTrainingStatsComposer"
}

### gui.battle_results.composer.MapsTrainingStatsComposer.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.MapsTrainingStatsComposer"
}

### gui.battle_results.composer.RandomBattleResultStatsCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_RandomBattleResultStatsCtrl__sessionProvider", 
    "_RandomBattleResultStatsCtrl__setBattleContext", 
    "clear", 
    "ctrlImplType", 
    "getResults", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "representativeArenaBonusType", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
  ]
}

### gui.battle_results.composer.RandomBattleResultStatsCtrl._RandomBattleResultStatsCtrl__setBattleContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.RandomBattleResultStatsCtrl"
}

### gui.battle_results.composer.RandomBattleResultStatsCtrl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.RandomBattleResultStatsCtrl"
}

### gui.battle_results.composer.RandomBattleResultStatsCtrl.ctrlImplType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.composer.RandomBattleResultStatsCtrl"
}

### gui.battle_results.composer.RandomBattleResultStatsCtrl.getResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.RandomBattleResultStatsCtrl"
}

### gui.battle_results.composer.RandomBattleResultStatsCtrl.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.RandomBattleResultStatsCtrl"
}

### gui.battle_results.composer.RandomBattleResultStatsCtrl.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.RandomBattleResultStatsCtrl"
}

### gui.battle_results.composer.RandomBattleResultStatsCtrl.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.RandomBattleResultStatsCtrl"
}

### gui.battle_results.composer.RandomBattleResultStatsCtrl.representativeArenaBonusType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.RandomBattleResultStatsCtrl"
}

### gui.battle_results.composer.RandomBattleResultStatsCtrl.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.RandomBattleResultStatsCtrl"
}

### gui.battle_results.composer.RankedBattlesStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "getResultsTeamsVO", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

### gui.battle_results.composer.RankedBattlesStatsComposer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.RankedBattlesStatsComposer"
}

### gui.battle_results.composer.RankedBattlesStatsComposer.getResultsTeamsVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.RankedBattlesStatsComposer"
}

### gui.battle_results.composer.RankedBattlesStatsComposer.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.RankedBattlesStatsComposer"
}

### gui.battle_results.composer.RegularStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onResultsPosted"
  ], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

### gui.battle_results.composer.RegularStatsComposer.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.RegularStatsComposer"
}

### gui.battle_results.composer.StatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_block", 
    "_getBattlePassBlock", 
    "_registerTabs", 
    "clear", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
  ]
}

### gui.battle_results.composer.StatsComposer._getBattlePassBlock

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.StatsComposer"
}

### gui.battle_results.composer.StatsComposer._registerTabs

- Kind: method
- Signature: (self, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.StatsComposer"
}

### gui.battle_results.composer.StatsComposer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.StatsComposer"
}

### gui.battle_results.composer.StatsComposer.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.StatsComposer"
}

### gui.battle_results.composer.StatsComposer.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.StatsComposer"
}

### gui.battle_results.composer.StatsComposer.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.StatsComposer"
}

### gui.battle_results.composer.StatsComposer.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.composer.StatsComposer"
}

### gui.battle_results.composer.StrongholdBattleStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

### gui.battle_results.composer.StrongholdSortieBattleStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

### gui.battle_results.composer.registerBattleResultStatsCtrl

- Kind: function
- Signature: (bonusType, itemCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.composer.showLegacyBattleResultsWindow

- Kind: function
- Signature: (arenaUniqueID)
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

- gui.battle_results.composer.CyberSportStatsComposer — INHERITS → gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- gui.battle_results.composer.EpicStatsComposer — DECLARES_METHOD → gui.battle_results.composer.EpicStatsComposer._registerTabs (Runtime class dictionary)
- gui.battle_results.composer.EpicStatsComposer — INHERITS → gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.composer.IBattleResultStatsCtrl.clear (Runtime class dictionary)
- gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.composer.IBattleResultStatsCtrl.getResults (Runtime class dictionary)
- gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.composer.IBattleResultStatsCtrl.getVO (Runtime class dictionary)
- gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.composer.IBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.composer.IBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.composer.IBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.composer.IBattleResultStatsCtrl.setResults (Runtime class dictionary)
- gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_PROPERTY → gui.battle_results.composer.IBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- gui.battle_results.composer.IBattleResultStatsCtrl — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.composer.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.composer.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.composer.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.composer.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.composer.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.composer.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.composer.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.composer.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.composer.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.composer.IMapsTrainingController.reset (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.composer.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.composer.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.composer.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.composer.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.composer.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.composer.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.composer.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.composer.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_PROPERTY → gui.battle_results.composer.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_PROPERTY → gui.battle_results.composer.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.battle_results.composer.IMapsTrainingController — DECLARES_PROPERTY → gui.battle_results.composer.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.battle_results.composer.IMapsTrainingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.composer.MapsTrainingStatsComposer — DECLARES_METHOD → gui.battle_results.composer.MapsTrainingStatsComposer.clear (Runtime class dictionary)
- gui.battle_results.composer.MapsTrainingStatsComposer — DECLARES_METHOD → gui.battle_results.composer.MapsTrainingStatsComposer.getVO (Runtime class dictionary)
- gui.battle_results.composer.MapsTrainingStatsComposer — DECLARES_METHOD → gui.battle_results.composer.MapsTrainingStatsComposer.onResultsPosted (Runtime class dictionary)
- gui.battle_results.composer.MapsTrainingStatsComposer — DECLARES_METHOD → gui.battle_results.composer.MapsTrainingStatsComposer.onShowResults (Runtime class dictionary)
- gui.battle_results.composer.MapsTrainingStatsComposer — DECLARES_METHOD → gui.battle_results.composer.MapsTrainingStatsComposer.setResults (Runtime class dictionary)
- gui.battle_results.composer.MapsTrainingStatsComposer — INHERITS → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- gui.battle_results.composer.RandomBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.composer.RandomBattleResultStatsCtrl._RandomBattleResultStatsCtrl__setBattleContext (Runtime class dictionary)
- gui.battle_results.composer.RandomBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.composer.RandomBattleResultStatsCtrl.clear (Runtime class dictionary)
- gui.battle_results.composer.RandomBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.composer.RandomBattleResultStatsCtrl.getResults (Runtime class dictionary)
- gui.battle_results.composer.RandomBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.composer.RandomBattleResultStatsCtrl.getVO (Runtime class dictionary)
- gui.battle_results.composer.RandomBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.composer.RandomBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- gui.battle_results.composer.RandomBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.composer.RandomBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- gui.battle_results.composer.RandomBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.composer.RandomBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- gui.battle_results.composer.RandomBattleResultStatsCtrl — DECLARES_METHOD → gui.battle_results.composer.RandomBattleResultStatsCtrl.setResults (Runtime class dictionary)
- gui.battle_results.composer.RandomBattleResultStatsCtrl — DECLARES_PROPERTY → gui.battle_results.composer.RandomBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- gui.battle_results.composer.RandomBattleResultStatsCtrl — INHERITS → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- gui.battle_results.composer.RankedBattlesStatsComposer — DECLARES_METHOD → gui.battle_results.composer.RankedBattlesStatsComposer.clear (Runtime class dictionary)
- gui.battle_results.composer.RankedBattlesStatsComposer — DECLARES_METHOD → gui.battle_results.composer.RankedBattlesStatsComposer.getResultsTeamsVO (Runtime class dictionary)
- gui.battle_results.composer.RankedBattlesStatsComposer — DECLARES_METHOD → gui.battle_results.composer.RankedBattlesStatsComposer.setResults (Runtime class dictionary)
- gui.battle_results.composer.RankedBattlesStatsComposer — INHERITS → gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- gui.battle_results.composer.RegularStatsComposer — DECLARES_METHOD → gui.battle_results.composer.RegularStatsComposer.onResultsPosted (Runtime class dictionary)
- gui.battle_results.composer.RegularStatsComposer — INHERITS → gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- gui.battle_results.composer.StatsComposer — DECLARES_METHOD → gui.battle_results.composer.StatsComposer._getBattlePassBlock (Runtime class dictionary)
- gui.battle_results.composer.StatsComposer — DECLARES_METHOD → gui.battle_results.composer.StatsComposer._registerTabs (Runtime class dictionary)
- gui.battle_results.composer.StatsComposer — DECLARES_METHOD → gui.battle_results.composer.StatsComposer.clear (Runtime class dictionary)
- gui.battle_results.composer.StatsComposer — DECLARES_METHOD → gui.battle_results.composer.StatsComposer.getVO (Runtime class dictionary)
- gui.battle_results.composer.StatsComposer — DECLARES_METHOD → gui.battle_results.composer.StatsComposer.onResultsPosted (Runtime class dictionary)
- gui.battle_results.composer.StatsComposer — DECLARES_METHOD → gui.battle_results.composer.StatsComposer.onShowResults (Runtime class dictionary)
- gui.battle_results.composer.StatsComposer — DECLARES_METHOD → gui.battle_results.composer.StatsComposer.setResults (Runtime class dictionary)
- gui.battle_results.composer.StatsComposer — INHERITS → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- gui.battle_results.composer.StrongholdBattleStatsComposer — INHERITS → gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- gui.battle_results.composer.StrongholdSortieBattleStatsComposer — INHERITS → gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- gui.battle_results.composer — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.composer — IMPORTS → gui.battle_results.templates (Runtime module namespace reference)
- gui.battle_results.composer — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.battle_results.composer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_results.composer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:43Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 71 relationships.
