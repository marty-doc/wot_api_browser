# story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items runtime API

- Module: story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:19Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "IStoryModeController", 
    "PREBATTLE_ACTION_NAME", 
    "QUEUE_TYPE", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "_StoryModeItem", 
    "absolute_import", 
    "addStoryModeType", 
    "backport", 
    "battle_selector_items", 
    "dependency", 
    "selectorUtils"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController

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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController", 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STORY_MODE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STORY_MODE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_update", 
    "getLargerIcon", 
    "getSmallIcon", 
    "isRandomBattle", 
    "isShowEventIndication", 
    "select", 
    "setLocked", 
    "storyModeCtrl"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.getLargerIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.isRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.isShowEventIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.select

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.setLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.addStoryModeType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "items"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 15, 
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

- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem._update (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.getLargerIcon (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.getSmallIcon (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.isRandomBattle (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.isShowEventIndication (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.select (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.setLocked (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:19Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 58 relationships.
