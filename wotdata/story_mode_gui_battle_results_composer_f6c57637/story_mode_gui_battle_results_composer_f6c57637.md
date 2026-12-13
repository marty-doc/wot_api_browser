# story_mode.gui.battle_results.composer runtime API

- Module: story_mode.gui.battle_results.composer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:27Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### story_mode.gui.battle_results.composer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "IBattleResultStatsCtrl", 
    "ILobbyContext", 
    "IStoryModeController", 
    "LOGGER_NAME", 
    "PLAYER_TEAM_RESULT", 
    "STORY_MODE_RESULTS_BLOCK", 
    "StoryModeStatsComposer", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getLogger", 
    "partial", 
    "showBattleResultWindow", 
    "showEpilogueWindow", 
    "showOnboardingBattleResultWindow", 
    "showOutroVideo", 
    "showPrebattleAndGoToQueue"
  ]
}

### story_mode.gui.battle_results.composer.IBattleResultStatsCtrl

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

### story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.ctrlImplType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.getResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.representativeArenaBonusType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### story_mode.gui.battle_results.composer.ILobbyContext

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

### story_mode.gui.battle_results.composer.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

### story_mode.gui.battle_results.composer.IStoryModeController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "awardShown", 
    "chooseSelectedMissionId", 
    "exitQueue", 
    "filterMissions", 
    "getFirstMission", 
    "getNextMission", 
    "goToBattle", 
    "goToHangar", 
    "goToQueue", 
    "isAnyTaskNotCompleted", 
    "isEnabled", 
    "isEventEntryPointVisible", 
    "isEventMissionSuitable", 
    "isFirstTaskNotCompleted", 
    "isInPrb", 
    "isMissionCompleted", 
    "isMissionLocked", 
    "isMissionTaskCompleted", 
    "isNewNeededForNewbies", 
    "isNewbieGuidanceNeeded", 
    "isOnboarding", 
    "isQuittingBattle", 
    "isSelectedMissionLocked", 
    "isSelectedMissionOnboarding", 
    "isShowActiveModeState", 
    "missions", 
    "needToShowAward", 
    "newMissionIdForNewbies", 
    "onMissionsConfigUpdated", 
    "onOutroVideoComplete", 
    "onSettingsUpdated", 
    "onSyncDataUpdated", 
    "popMissionProgressDiff", 
    "popWaitingToBeShownAwardData", 
    "quitBattle", 
    "selectedMissionId", 
    "setNewForNewbiesSeen", 
    "settings", 
    "startBattleMusic", 
    "startMusic", 
    "stopBattleMusic", 
    "stopMusic", 
    "storyModeInfoPageKey", 
    "switchPrb"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### story_mode.gui.battle_results.composer.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

### story_mode.gui.battle_results.composer.LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_results.composer.PLAYER_TEAM_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.battle_results.composer.StoryModeStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_lobbyContext", 
    "_processOnboardingResults", 
    "_storyModeCtrl", 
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

### story_mode.gui.battle_results.composer.StoryModeStatsComposer._processOnboardingResults

- Kind: method
- Signature: (self, resultVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.StoryModeStatsComposer"
}

### story_mode.gui.battle_results.composer.StoryModeStatsComposer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.StoryModeStatsComposer"
}

### story_mode.gui.battle_results.composer.StoryModeStatsComposer.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.StoryModeStatsComposer"
}

### story_mode.gui.battle_results.composer.StoryModeStatsComposer.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.StoryModeStatsComposer"
}

### story_mode.gui.battle_results.composer.StoryModeStatsComposer.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.StoryModeStatsComposer"
}

### story_mode.gui.battle_results.composer.StoryModeStatsComposer.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.composer.StoryModeStatsComposer"
}

### story_mode.gui.battle_results.composer._logger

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

### story_mode.gui.battle_results.composer.getLogger

- Kind: function
- Signature: (name=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.battle_results.composer.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.battle_results.composer.showBattleResultWindow

- Kind: function
- Signature: (arenaUniqueId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.battle_results.composer.showEpilogueWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.battle_results.composer.showOnboardingBattleResultWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.battle_results.composer.showOutroVideo

- Kind: function
- Signature: (missionId, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.battle_results.composer.showPrebattleAndGoToQueue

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

- story_mode.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.clear (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.getResults (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.getVO (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.setResults (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_PROPERTY → story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IBattleResultStatsCtrl — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.clear (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.getBattlesCount (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.getCredentials (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.getGuiCtx (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.getPeripheryName (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.getRegionCode (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.getServerSettings (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.isAccountComplete (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.setAccountComplete (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.setCredentials (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.setServerSettings (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.update (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_METHOD → story_mode.gui.battle_results.composer.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_PROPERTY → story_mode.gui.battle_results.composer.ILobbyContext.collectUiStats (Runtime property descriptor)
- story_mode.gui.battle_results.composer.ILobbyContext — DECLARES_PROPERTY → story_mode.gui.battle_results.composer.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- story_mode.gui.battle_results.composer.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.composer.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.battle_results.composer.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.battle_results.composer.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.battle_results.composer.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.battle_results.composer.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.battle_results.composer.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.battle_results.composer.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.battle_results.composer.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.battle_results.composer.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.battle_results.composer.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.battle_results.composer.PLAYER_TEAM_RESULT — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_results.composer.StoryModeStatsComposer — DECLARES_METHOD → story_mode.gui.battle_results.composer.StoryModeStatsComposer._processOnboardingResults (Runtime class dictionary)
- story_mode.gui.battle_results.composer.StoryModeStatsComposer — DECLARES_METHOD → story_mode.gui.battle_results.composer.StoryModeStatsComposer.clear (Runtime class dictionary)
- story_mode.gui.battle_results.composer.StoryModeStatsComposer — DECLARES_METHOD → story_mode.gui.battle_results.composer.StoryModeStatsComposer.getVO (Runtime class dictionary)
- story_mode.gui.battle_results.composer.StoryModeStatsComposer — DECLARES_METHOD → story_mode.gui.battle_results.composer.StoryModeStatsComposer.onResultsPosted (Runtime class dictionary)
- story_mode.gui.battle_results.composer.StoryModeStatsComposer — DECLARES_METHOD → story_mode.gui.battle_results.composer.StoryModeStatsComposer.onShowResults (Runtime class dictionary)
- story_mode.gui.battle_results.composer.StoryModeStatsComposer — DECLARES_METHOD → story_mode.gui.battle_results.composer.StoryModeStatsComposer.setResults (Runtime class dictionary)
- story_mode.gui.battle_results.composer.StoryModeStatsComposer — INHERITS → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- story_mode.gui.battle_results.composer.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_results.composer — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- story_mode.gui.battle_results.composer — IMPORTS → BigWorld (Runtime module namespace reference)
- story_mode.gui.battle_results.composer — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:27Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 97 relationships.
