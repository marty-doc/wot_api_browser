# story_mode.gui.prb_control.entities.pre_queue runtime API

- Module: story_mode.gui.prb_control.entities.pre_queue
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:15Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### story_mode.gui.prb_control.entities.pre_queue

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController", 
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

### story_mode.gui.prb_control.entities.pre_queue.LogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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
  "attribute_count": 0, 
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
  "attribute_count": 0, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.prb_control.entities.pre_queue.checkTasksAvailable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.prb_control.entities.pre_queue.tasksAvailableCheck

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/__init__.py", 
    "first_line": 38, 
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

- 2026-12-17T13:13:15Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 53 relationships.
