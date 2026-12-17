# story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item runtime API

- Module: story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:12Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "EVENT_SUFFIX", 
    "GUI_SETTINGS", 
    "IStoryModeController", 
    "ModeSelectorLegacyItem", 
    "R", 
    "SelectorCardLogger", 
    "StoryModeSelectorItem", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "_rMode", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "isWelcomeScreenSeen", 
    "missionsSchema", 
    "settingsSchema", 
    "showBrowserOverlayView"
  ]
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.EVENT_SUFFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController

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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem"
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem"
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem.modeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem"
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "logInfoClick", 
    "logSelfClick"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.BaseMetricsLogger"
  ]
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger.logInfoClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger.logSelfClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getModeStringsRoot", 
    "_getPositionByModeName", 
    "_isInfoIconVisible", 
    "_isNewLabelVisible", 
    "_setModeDescription", 
    "_setResourcesFolderName", 
    "_storyModeCtrl", 
    "_uiLogger", 
    "eventSuffix", 
    "handleClick", 
    "handleInfoPageClick"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._getModeStringsRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mode_selector/story_mode_selector_item.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._getPositionByModeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mode_selector/story_mode_selector_item.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._isInfoIconVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mode_selector/story_mode_selector_item.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._isNewLabelVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mode_selector/story_mode_selector_item.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._setModeDescription

- Kind: method
- Signature: (self, modeStrings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modeStrings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mode_selector/story_mode_selector_item.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._setResourcesFolderName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mode_selector/story_mode_selector_item.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem.eventSuffix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem"
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem.handleClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mode_selector/story_mode_selector_item.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem.handleInfoPageClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mode_selector/story_mode_selector_item.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.isWelcomeScreenSeen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/account_settings.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.showBrowserOverlayView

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
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger.logInfoClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger.logSelfClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger — INHERITS → story_mode.uilogging.story_mode.loggers.BaseMetricsLogger (Runtime class __bases__)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._getModeStringsRoot (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._getPositionByModeName (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._isNewLabelVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._setModeDescription (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._setResourcesFolderName (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem.handleClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem — DECLARES_METHOD → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem.handleInfoPageClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem.eventSuffix (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.VIEW_ALIAS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.VIEW_ALIAS — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:12Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 69 relationships.
