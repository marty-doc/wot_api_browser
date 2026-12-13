# story_mode.gui.prb_control.entities.pre_queue runtime API

- Module: story_mode.gui.prb_control.entities.pre_queue
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:37Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### story_mode.gui.prb_control.entities.pre_queue

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "IStoryModeController", 
    "LogButtons", 
    "R", 
    "TasksCompletedWarningLogger", 
    "WarningDialogBuilder", 
    "absolute_import", 
    "actions_validator", 
    "adisp_async", 
    "adisp_process", 
    "checkTasksAvailable", 
    "ctx", 
    "dependency", 
    "dialogs", 
    "entity", 
    "future_async", 
    "permissions", 
    "tasksAvailableCheck"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController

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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

### story_mode.gui.prb_control.entities.pre_queue.LogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "ABOUT", 
    "APPLY", 
    "BATTLE", 
    "CLOSE", 
    "CONTINUE", 
    "GARAGE", 
    "HELP", 
    "INFO", 
    "OK", 
    "QUIT", 
    "RESTART_BATTLE", 
    "SELECT", 
    "SETTINGS", 
    "SKIP", 
    "SUBMIT", 
    "TAB", 
    "TAB_SECTION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.TasksCompletedWarningLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.WindowLogger"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.WarningDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.builders.ResSimpleDialogBuilder"
  ]
}

### story_mode.gui.prb_control.entities.pre_queue.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.prb_control.entities.pre_queue.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.prb_control.entities.pre_queue.checkTasksAvailable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.prb_control.entities.pre_queue.tasksAvailableCheck

- Kind: function
- Signature: (func)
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

- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_METHOD → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.LogButtons — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.LogButtons — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.TasksCompletedWarningLogger — INHERITS → story_mode.uilogging.story_mode.loggers.WindowLogger (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.WarningDialogBuilder — INHERITS → gui.impl.dialogs.builders.ResSimpleDialogBuilder (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue — IMPORTS → gui.impl.dialogs.dialogs (Runtime module namespace reference)
- story_mode.gui.prb_control.entities.pre_queue — IMPORTS → helpers.dependency (Runtime module namespace reference)
- story_mode.gui.prb_control.entities.pre_queue — IMPORTS → story_mode.gui.prb_control.entities.pre_queue.actions_validator (Runtime module namespace reference)
- story_mode.gui.prb_control.entities.pre_queue — IMPORTS → story_mode.gui.prb_control.entities.pre_queue.ctx (Runtime module namespace reference)
- story_mode.gui.prb_control.entities.pre_queue — IMPORTS → story_mode.gui.prb_control.entities.pre_queue.entity (Runtime module namespace reference)
- story_mode.gui.prb_control.entities.pre_queue — IMPORTS → story_mode.gui.prb_control.entities.pre_queue.permissions (Runtime module namespace reference)
- story_mode.gui.prb_control.entities.pre_queue — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:37Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 53 relationships.
