# story_mode.uilogging.story_mode.loggers runtime API

- Module: story_mode.uilogging.story_mode.loggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:25Z
- Symbols: 99
- Resources: 0

## Runtime symbols

### story_mode.uilogging.story_mode.loggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BaseMetricsLogger", 
    "BaseVideoLogger", 
    "EntryPointLogger", 
    "EventEntryPointTooltipLogger", 
    "EventWelcomeViewLogger", 
    "Features", 
    "IItemsCache", 
    "IStoryModeController", 
    "IntroVideoLogger", 
    "LogActions", 
    "LogBattleResultStats", 
    "LogButtons", 
    "LogWindows", 
    "MetricsLogger", 
    "MissionWindowLogger", 
    "NewbieAdvertisingViewLogger", 
    "NewbieEntryPointLogger", 
    "NewbieEntryPointTooltipLogger", 
    "OutroVideoLogger", 
    "PostBattleWindowLogger", 
    "SelectMissionWindow", 
    "SelectorCardLogger", 
    "TOOLTIP_MIN_VIEW_TIME", 
    "TasksCompletedWarningLogger", 
    "WindowBehindGameLoadingLogger", 
    "WindowLogger", 
    "_getBattlesInfo", 
    "absolute_import", 
    "dependency", 
    "gameLoading", 
    "json", 
    "noexcept", 
    "typing"
  ]
}

### story_mode.uilogging.story_mode.loggers.BaseMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_item", 
    "_storyModeCtrl"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### story_mode.uilogging.story_mode.loggers.BaseVideoLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "logVideoStarted"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.WindowLogger"
  ]
}

### story_mode.uilogging.story_mode.loggers.BaseVideoLogger.logVideoStarted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.BaseVideoLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/uilogging/story_mode/loggers.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.uilogging.story_mode.loggers.EntryPointLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "logClick"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### story_mode.uilogging.story_mode.loggers.EntryPointLogger.logClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.EntryPointLogger", 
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

### story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "start", 
    "stop"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.BaseMetricsLogger"
  ]
}

### story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/uilogging/story_mode/loggers.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger.stop

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger", 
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

### story_mode.uilogging.story_mode.loggers.EventWelcomeViewLogger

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

### story_mode.uilogging.story_mode.loggers.Features

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ONBOARDING", 
    "STORY_MODE", 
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

### story_mode.uilogging.story_mode.loggers.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### story_mode.uilogging.story_mode.loggers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IItemsCache"
}

### story_mode.uilogging.story_mode.loggers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.uilogging.story_mode.loggers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.uilogging.story_mode.loggers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IItemsCache"
}

### story_mode.uilogging.story_mode.loggers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.uilogging.story_mode.loggers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.uilogging.story_mode.loggers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IItemsCache"
}

### story_mode.uilogging.story_mode.loggers.IStoryModeController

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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

### story_mode.uilogging.story_mode.loggers.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

### story_mode.uilogging.story_mode.loggers.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

### story_mode.uilogging.story_mode.loggers.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

### story_mode.uilogging.story_mode.loggers.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

### story_mode.uilogging.story_mode.loggers.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

### story_mode.uilogging.story_mode.loggers.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController", 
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

### story_mode.uilogging.story_mode.loggers.IntroVideoLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.BaseVideoLogger"
  ]
}

### story_mode.uilogging.story_mode.loggers.LogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AUTO_SELECT", 
    "CLICK", 
    "CLOSE", 
    "GAME_LOADING_CLOSE", 
    "OPEN", 
    "PLAY", 
    "SHOW", 
    "WATCHED", 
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

### story_mode.uilogging.story_mode.loggers.LogBattleResultStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LOST", 
    "WIN", 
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

### story_mode.uilogging.story_mode.loggers.LogButtons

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

### story_mode.uilogging.story_mode.loggers.LogWindows

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "COMPLETED_TASKS_WARNING", 
    "CONGRATULATIONS", 
    "ENTRY_POINT", 
    "ENTRY_POINT_EVENT", 
    "ENTRY_POINT_TOOLTIP", 
    "ENTRY_POINT_TOOLTIP_EVENT", 
    "EPILOGUE", 
    "ESCAPE_MENU", 
    "EVENT_WELCOME", 
    "HELP", 
    "INFO_PAGE", 
    "INTRO_VIDEO", 
    "MISSION_SELECTION", 
    "MODE_SELECTOR_CARD", 
    "NEWBIE_ADVERTISING", 
    "OUTRO_VIDEO", 
    "POST_BATTLE", 
    "PRE_BATTLE", 
    "QUEUE", 
    "SETTINGS_MENU", 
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

### story_mode.uilogging.story_mode.loggers.MetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### story_mode.uilogging.story_mode.loggers.MetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.uilogging.story_mode.loggers.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.uilogging.story_mode.loggers.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.MetricsLogger", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel", 
      "timeLimit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20", 
      "0.0"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.uilogging.story_mode.loggers.MissionWindowLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "logOpen"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.WindowLogger"
  ]
}

### story_mode.uilogging.story_mode.loggers.MissionWindowLogger.logOpen

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.MissionWindowLogger", 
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

### story_mode.uilogging.story_mode.loggers.NewbieAdvertisingViewLogger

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

### story_mode.uilogging.story_mode.loggers.NewbieEntryPointLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "logClick"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### story_mode.uilogging.story_mode.loggers.NewbieEntryPointLogger.logClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.NewbieEntryPointLogger", 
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

### story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "start", 
    "stop"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.BaseMetricsLogger"
  ]
}

### story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/uilogging/story_mode/loggers.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger.stop

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger", 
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

### story_mode.uilogging.story_mode.loggers.OutroVideoLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.BaseVideoLogger"
  ]
}

### story_mode.uilogging.story_mode.loggers.PostBattleWindowLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "logOpen"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.MissionWindowLogger"
  ]
}

### story_mode.uilogging.story_mode.loggers.PostBattleWindowLogger.logOpen

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.PostBattleWindowLogger", 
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

### story_mode.uilogging.story_mode.loggers.SelectMissionWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "logAutoSelect", 
    "logMissionSelectClick", 
    "logTabChanged"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.MissionWindowLogger"
  ]
}

### story_mode.uilogging.story_mode.loggers.SelectMissionWindow.logAutoSelect

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.SelectMissionWindow", 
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

### story_mode.uilogging.story_mode.loggers.SelectMissionWindow.logMissionSelectClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.SelectMissionWindow", 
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

### story_mode.uilogging.story_mode.loggers.SelectMissionWindow.logTabChanged

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.SelectMissionWindow", 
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

### story_mode.uilogging.story_mode.loggers.SelectorCardLogger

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

### story_mode.uilogging.story_mode.loggers.SelectorCardLogger.logInfoClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.SelectorCardLogger", 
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

### story_mode.uilogging.story_mode.loggers.SelectorCardLogger.logSelfClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.SelectorCardLogger", 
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

### story_mode.uilogging.story_mode.loggers.TOOLTIP_MIN_VIEW_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### story_mode.uilogging.story_mode.loggers.TasksCompletedWarningLogger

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

### story_mode.uilogging.story_mode.loggers.WindowBehindGameLoadingLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "logGameLoadingClose"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.WindowLogger"
  ]
}

### story_mode.uilogging.story_mode.loggers.WindowBehindGameLoadingLogger.logGameLoadingClose

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.WindowBehindGameLoadingLogger", 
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

### story_mode.uilogging.story_mode.loggers.WindowLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_isOpened", 
    "logButtonShown", 
    "logClick", 
    "logClose", 
    "logOpen"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.BaseMetricsLogger"
  ]
}

### story_mode.uilogging.story_mode.loggers.WindowLogger.logButtonShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.WindowLogger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "button", 
      "once", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/uilogging/story_mode/loggers.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.uilogging.story_mode.loggers.WindowLogger.logClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.WindowLogger", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "button", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/uilogging/story_mode/loggers.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.uilogging.story_mode.loggers.WindowLogger.logClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.WindowLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/uilogging/story_mode/loggers.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.uilogging.story_mode.loggers.WindowLogger.logOpen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.uilogging.story_mode.loggers.WindowLogger", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/uilogging/story_mode/loggers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.uilogging.story_mode.loggers._getBattlesInfo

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
    "filename": "story_mode/scripts/client/story_mode/uilogging/story_mode/loggers.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.uilogging.story_mode.loggers.noexcept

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
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 51, 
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

- story_mode.uilogging.story_mode.loggers.BaseMetricsLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.BaseVideoLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.BaseVideoLogger.logVideoStarted (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.BaseVideoLogger — INHERITS → story_mode.uilogging.story_mode.loggers.WindowLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.EntryPointLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.EntryPointLogger.logClick (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.EntryPointLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger.start (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger.stop (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger — INHERITS → story_mode.uilogging.story_mode.loggers.BaseMetricsLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.EventWelcomeViewLogger — INHERITS → story_mode.uilogging.story_mode.loggers.WindowLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.Features — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.Features — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.IItemsCache — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IItemsCache.fini (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IItemsCache — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IItemsCache.init (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IItemsCache — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IItemsCache.onDisconnected (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IItemsCache — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IItemsCache.update (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IItemsCache — DECLARES_PROPERTY → story_mode.uilogging.story_mode.loggers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IItemsCache — DECLARES_PROPERTY → story_mode.uilogging.story_mode.loggers.IItemsCache.items (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IItemsCache — DECLARES_PROPERTY → story_mode.uilogging.story_mode.loggers.IItemsCache.waitForSync (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_PROPERTY → story_mode.uilogging.story_mode.loggers.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_PROPERTY → story_mode.uilogging.story_mode.loggers.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_PROPERTY → story_mode.uilogging.story_mode.loggers.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_PROPERTY → story_mode.uilogging.story_mode.loggers.IStoryModeController.missions (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_PROPERTY → story_mode.uilogging.story_mode.loggers.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_PROPERTY → story_mode.uilogging.story_mode.loggers.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_PROPERTY → story_mode.uilogging.story_mode.loggers.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_PROPERTY → story_mode.uilogging.story_mode.loggers.IStoryModeController.settings (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — DECLARES_PROPERTY → story_mode.uilogging.story_mode.loggers.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.IntroVideoLogger — INHERITS → story_mode.uilogging.story_mode.loggers.BaseVideoLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.LogActions — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.LogActions — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.LogBattleResultStats — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.LogBattleResultStats — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.LogButtons — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.LogButtons — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.LogWindows — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.LogWindows — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.MetricsLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.MetricsLogger.log (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.MetricsLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.MetricsLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.MetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.MissionWindowLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.MissionWindowLogger.logOpen (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.MissionWindowLogger — INHERITS → story_mode.uilogging.story_mode.loggers.WindowLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.NewbieAdvertisingViewLogger — INHERITS → story_mode.uilogging.story_mode.loggers.WindowLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.NewbieEntryPointLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.NewbieEntryPointLogger.logClick (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.NewbieEntryPointLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger.start (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger.stop (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger — INHERITS → story_mode.uilogging.story_mode.loggers.BaseMetricsLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.OutroVideoLogger — INHERITS → story_mode.uilogging.story_mode.loggers.BaseVideoLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.PostBattleWindowLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.PostBattleWindowLogger.logOpen (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.PostBattleWindowLogger — INHERITS → story_mode.uilogging.story_mode.loggers.MissionWindowLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.SelectMissionWindow — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.SelectMissionWindow.logAutoSelect (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.SelectMissionWindow — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.SelectMissionWindow.logMissionSelectClick (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.SelectMissionWindow — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.SelectMissionWindow.logTabChanged (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.SelectMissionWindow — INHERITS → story_mode.uilogging.story_mode.loggers.MissionWindowLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.SelectorCardLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.SelectorCardLogger.logInfoClick (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.SelectorCardLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.SelectorCardLogger.logSelfClick (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.SelectorCardLogger — INHERITS → story_mode.uilogging.story_mode.loggers.BaseMetricsLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.TasksCompletedWarningLogger — INHERITS → story_mode.uilogging.story_mode.loggers.WindowLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.WindowBehindGameLoadingLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.WindowBehindGameLoadingLogger.logGameLoadingClose (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.WindowBehindGameLoadingLogger — INHERITS → story_mode.uilogging.story_mode.loggers.WindowLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.WindowLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.WindowLogger.logButtonShown (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.WindowLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.WindowLogger.logClick (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.WindowLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.WindowLogger.logClose (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.WindowLogger — DECLARES_METHOD → story_mode.uilogging.story_mode.loggers.WindowLogger.logOpen (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.WindowLogger — INHERITS → story_mode.uilogging.story_mode.loggers.BaseMetricsLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers — IMPORTS → gui.game_loading.loading (Runtime module namespace reference)
- story_mode.uilogging.story_mode.loggers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- story_mode.uilogging.story_mode.loggers — IMPORTS → json (Runtime module namespace reference)
- story_mode.uilogging.story_mode.loggers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:25Z | runtime_introspection | Read-only REPL inventory: 99 symbols and 104 relationships.
