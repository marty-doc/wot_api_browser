# story_mode.gui.impl.lobby.difficulty_hint_checker runtime API

- Module: story_mode.gui.impl.lobby.difficulty_hint_checker
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:11Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### story_mode.gui.impl.lobby.difficulty_hint_checker

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DifficultyHintChecker", 
    "IStoryModeController", 
    "MissionLockCondition", 
    "MissionType", 
    "absolute_import", 
    "dependency", 
    "first"
  ]
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.DifficultyHintChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.DifficultyHintChecker.check

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.DifficultyHintChecker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/difficulty_hint_checker.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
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

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "missionId", 
      "taskId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceStop"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_hint_checker.MissionLockCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLES_COUNT", 
    "BY_MISSION", 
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

### story_mode.gui.impl.lobby.difficulty_hint_checker.MissionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EVENT", 
    "ONBOARDING", 
    "REGULAR", 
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

### story_mode.gui.impl.lobby.difficulty_hint_checker.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.impl.lobby.difficulty_hint_checker.DifficultyHintChecker — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.DifficultyHintChecker.check (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.DifficultyHintChecker — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.impl.lobby.difficulty_hint_checker.MissionLockCondition — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.gui.impl.lobby.difficulty_hint_checker.MissionLockCondition — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.gui.impl.lobby.difficulty_hint_checker.MissionType — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.gui.impl.lobby.difficulty_hint_checker.MissionType — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.gui.impl.lobby.difficulty_hint_checker — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:11Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 49 relationships.
