# last_stand.gui.game_control.ls_difficulty_missions_controller runtime API

- Module: last_stand.gui.game_control.ls_difficulty_missions_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:01Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### last_stand.gui.game_control.ls_difficulty_missions_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "DifficultyMission", 
    "DifficultyMissionsSettings", 
    "Event", 
    "ILSController", 
    "ILSDifficultyMissionsController", 
    "ILSQuestsUICache", 
    "LSDifficultyMissionsController", 
    "absolute_import", 
    "dependency", 
    "getBonusPriority", 
    "getFormattedMissionsList", 
    "isDifficultyMissionQuest", 
    "mergeBonuses", 
    "namedtuple", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.DifficultyMission

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getCtx"
  ], 
  "bases": [
    "last_stand.gui.game_control.ls_difficulty_missions_controller.DifficultyMission"
  ]
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.DifficultyMission.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.DifficultyMission"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.DifficultyMissionsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DIFFICULTY_MISSISONS_QUEST_PREFFIX", 
    "DIFFICULTY_MISSISONS_QUEST_TPL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addArenaIDToCache", 
    "getAggregatedMissionRewards", 
    "getCompletedMissionsIndexByDifficulty", 
    "getIndexes", 
    "getMission", 
    "getMissionByIndex", 
    "getMissionIDByIndex", 
    "getMissionsCount", 
    "isArenaIDInCache", 
    "isEnabled", 
    "isProgressCompleted", 
    "missionsSorted", 
    "onDifficultyMissionsStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.addArenaIDToCache

- Kind: method
- Signature: (self, arenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getAggregatedMissionRewards

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getIndexes

- Kind: method
- Signature: (self, missionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getMission

- Kind: method
- Signature: (self, missionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getMissionByIndex

- Kind: method
- Signature: (self, difficulty, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getMissionIDByIndex

- Kind: method
- Signature: (self, difficulty, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getMissionsCount

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.isArenaIDInCache

- Kind: method
- Signature: (self, arenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.isProgressCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.missionsSorted

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSQuestsUICache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getQuests", 
    "onCacheUpdated", 
    "onSyncCompleted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.ILSQuestsUICache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.ILSQuestsUICache"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_LSDifficultyMissionsController__getConfig", 
    "_LSDifficultyMissionsController__getMissionBonuses", 
    "_LSDifficultyMissionsController__onQuestsUpdated", 
    "_LSDifficultyMissionsController__onSyncQuestCompleted", 
    "_initMissions", 
    "addArenaIDToCache", 
    "fini", 
    "getAggregatedMissionRewards", 
    "getCompletedMissionsIndexByDifficulty", 
    "getIndexes", 
    "getMission", 
    "getMissionByIndex", 
    "getMissionIDByIndex", 
    "getMissionsCount", 
    "init", 
    "isArenaIDInCache", 
    "isEnabled", 
    "isProgressCompleted", 
    "lsCtrl", 
    "missionsSorted", 
    "onDisconnected", 
    "questsCache"
  ], 
  "bases": [
    "last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
  ]
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController._LSDifficultyMissionsController__getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController._LSDifficultyMissionsController__getMissionBonuses

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController._LSDifficultyMissionsController__onQuestsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController._LSDifficultyMissionsController__onSyncQuestCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController._initMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.addArenaIDToCache

- Kind: method
- Signature: (self, arenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.getAggregatedMissionRewards

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.getIndexes

- Kind: method
- Signature: (self, missionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.getMission

- Kind: method
- Signature: (self, missionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.getMissionByIndex

- Kind: method
- Signature: (self, difficulty, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.getMissionIDByIndex

- Kind: method
- Signature: (self, difficulty, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.getMissionsCount

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.isArenaIDInCache

- Kind: method
- Signature: (self, arenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.isProgressCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.missionsSorted

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController"
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.getBonusPriority

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.getFormattedMissionsList

- Kind: function
- Signature: (missionsIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.isDifficultyMissionQuest

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.mergeBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_difficulty_missions_controller.viewvalues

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

- last_stand.gui.game_control.ls_difficulty_missions_controller.DifficultyMissionsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_difficulty_missions_controller.DifficultyMission — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.DifficultyMission.getCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.DifficultyMission — INHERITS → last_stand.gui.game_control.ls_difficulty_missions_controller.DifficultyMission (Runtime class __bases__)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — DECLARES_PROPERTY → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.addArenaIDToCache (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getAggregatedMissionRewards (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getIndexes (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getMission (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getMissionByIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getMissionIDByIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getMissionsCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.isArenaIDInCache (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController.missionsSorted (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSDifficultyMissionsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSQuestsUICache — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.ILSQuestsUICache.getQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.ILSQuestsUICache — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController._LSDifficultyMissionsController__getConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController._LSDifficultyMissionsController__getMissionBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController._LSDifficultyMissionsController__onQuestsUpdated (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController._LSDifficultyMissionsController__onSyncQuestCompleted (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController._initMissions (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.addArenaIDToCache (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.getAggregatedMissionRewards (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.getIndexes (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.getMission (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.getMissionByIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.getMissionIDByIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.getMissionsCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.isArenaIDInCache (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.missionsSorted (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController.onDisconnected (Runtime class dictionary)
- last_stand.gui.game_control.ls_difficulty_missions_controller.LSDifficultyMissionsController — INHERITS → last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController (Runtime class __bases__)
- last_stand.gui.game_control.ls_difficulty_missions_controller — IMPORTS → Event (Runtime module namespace reference)
- last_stand.gui.game_control.ls_difficulty_missions_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.game_control.ls_difficulty_missions_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:01Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 64 relationships.
