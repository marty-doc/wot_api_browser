# story_mode.gui.impl.lobby.mission_selection_view runtime API

- Module: story_mode.gui.impl.lobby.mission_selection_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:11Z
- Symbols: 215
- Resources: 0

## Runtime symbols

### story_mode.gui.impl.lobby.mission_selection_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "BasePrbView", 
    "DifficultyTooltip", 
    "ExtendedTextTooltip", 
    "GUI_SETTINGS", 
    "IGuiLoader", 
    "IItemsCache", 
    "INFO_PAGE_STORY_MODE", 
    "IStoryModeController", 
    "LOGGER_NAME", 
    "LogButtons", 
    "MainMenuPresenter", 
    "MissionId", 
    "MissionModel", 
    "MissionSelectionView", 
    "MissionSelectionViewModel", 
    "MissionTooltip", 
    "NOT_UI_CONDITIONS", 
    "PARALLAX_DEFAULT_SCALE", 
    "PATH_TO_CONFIGS", 
    "R", 
    "ResMgr", 
    "STORY_MODE_SOUND_SPACE", 
    "SelectMissionWindow", 
    "SequenceIDGenerator", 
    "TabsEnum", 
    "TaskModel", 
    "TaskStateEnum", 
    "VIEW_ALIAS", 
    "ViewStatus", 
    "WindowLayer", 
    "_getChunks", 
    "_logger", 
    "_readSection", 
    "_toJson", 
    "_totalSeconds", 
    "absolute_import", 
    "backport", 
    "createTooltipData", 
    "datetime", 
    "dependency", 
    "formatAndFillRewards", 
    "g_eventDispatcher", 
    "g_playerEvents", 
    "getEventVisited", 
    "getNonQuestBonuses", 
    "getSharedMenuItems", 
    "i18n", 
    "isLowPreset", 
    "isTaskCompleted", 
    "isUnlockedTaskShown", 
    "isWelcomeScreenSeen", 
    "json", 
    "logging", 
    "navigateTo", 
    "sendViewLoadedEvent", 
    "setEventVisited", 
    "setUnlockedTaskShown", 
    "showBrowserOverlayView", 
    "showEventWelcomeWindow", 
    "typing", 
    "vehicles", 
    "viewitems"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view.BasePrbView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LAYOUT_ID", 
    "MODEL_CLASS", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_appLoader", 
    "_quit", 
    "_storyModeCtrl"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view.BasePrbView._quit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.BasePrbView", 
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

### story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/difficulty_tooltip.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip"
}

### story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ExtendedTextTooltip__stringifyKwargs", 
    "_ExtendedTextTooltip__text", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/tooltips/extended_text_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip"
}

### story_mode.gui.impl.lobby.mission_selection_view.GUI_SETTINGS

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

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

### story_mode.gui.impl.lobby.mission_selection_view.IItemsCache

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

### story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IItemsCache"
}

### story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IItemsCache", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IItemsCache", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IItemsCache"
}

### story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IItemsCache", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IItemsCache", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IItemsCache"
}

### story_mode.gui.impl.lobby.mission_selection_view.INFO_PAGE_STORY_MODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController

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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController", 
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

### story_mode.gui.impl.lobby.mission_selection_view.LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.impl.lobby.mission_selection_view.LogButtons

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

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_MainMenuPresenter__clansMenuItemExists", 
    "_MainMenuPresenter__lobbyContext", 
    "_MainMenuPresenter__onServerSettingsChanged", 
    "_MainMenuPresenter__removeClanIconFromMemory", 
    "_MainMenuPresenter__requestClanEmblem", 
    "_MainMenuPresenter__techTreeEventsListener", 
    "_MainMenuPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_navigateTo", 
    "_onLoading", 
    "onClanEmblem32x32Received", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.shared.view_helpers.emblems.ClanEmblemsHelper", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__requestClanEmblem

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._navigateTo

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter.onClanEmblem32x32Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "emblem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter.onPrbEntitySwitched

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter"
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FIVE", 
    "FOUR", 
    "ONE", 
    "SEVEN", 
    "SIX", 
    "THREE", 
    "TWO", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getDifficulty", 
    "getDisplayName", 
    "getIsCompleted", 
    "getLocked", 
    "getMissionId", 
    "setDifficulty", 
    "setDisplayName", 
    "setIsCompleted", 
    "setLocked", 
    "setMissionId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getDifficulty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getDisplayName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getMissionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setDifficulty

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setDisplayName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setIsCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setMissionId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "LAYOUT_ID", 
    "MODEL_CLASS", 
    "_COMMON_SOUND_SPACE", 
    "_HIDDEN_REWARDS", 
    "_MAX_BONUSES_IN_VIEW", 
    "_MissionSelectionView__getTaskState", 
    "_MissionSelectionView__onChangeTab", 
    "_MissionSelectionView__onDossiersResync", 
    "_MissionSelectionView__onMissionSelect", 
    "_MissionSelectionView__onMissionsDataUpdated", 
    "_MissionSelectionView__onSettingsUpdated", 
    "_MissionSelectionView__onTaskUnlocked", 
    "_MissionSelectionView__onViewStatusChanged", 
    "_MissionSelectionView__openAbout", 
    "_MissionSelectionView__readParallaxConfig", 
    "_MissionSelectionView__selectMission", 
    "_MissionSelectionView__updateMissionsModels", 
    "_MissionSelectionView__updateSelectedMission", 
    "_MissionSelectionView__updateSelectedMissionModel", 
    "_MissionSelectionView__updateTaskRewards", 
    "_MissionSelectionView__updateTasks", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_gui", 
    "_initialize", 
    "_itemsCache", 
    "_onBackgroundLoaded", 
    "_onLoaded", 
    "_onLoading", 
    "_quit", 
    "_setComponents", 
    "_storyModeCtrl", 
    "createToolTip", 
    "createToolTipContent"
  ], 
  "bases": [
    "story_mode.gui.impl.lobby.base_prb_view.BasePrbView"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__getTaskState

- Kind: method
- Signature: (self, missionId, task)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "missionId", 
      "task"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onChangeTab

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onDossiersResync

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onMissionSelect

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onMissionsDataUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onSettingsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onTaskUnlocked

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onViewStatusChanged

- Kind: method
- Signature: (self, uniqueID, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__openAbout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__readParallaxConfig

- Kind: method
- Signature: (self, missionId, model, isParallaxEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "missionId", 
      "model", 
      "isParallaxEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__selectMission

- Kind: method
- Signature: (self, missionId, updateMissions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "missionId", 
      "updateMissions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateMissionsModels

- Kind: method
- Signature: (self, model, currentTab)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "currentTab"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateSelectedMission

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "updateMissions"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateSelectedMissionModel

- Kind: method
- Signature: (self, model, missionConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "missionConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateTaskRewards

- Kind: method
- Signature: (self, task, taskModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "task", 
      "taskModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateTasks

- Kind: method
- Signature: (self, model, missionConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "missionConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._onBackgroundLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._quit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._setComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_initialize", 
    "getIsParallaxEnabled", 
    "getIsTabsVisible", 
    "getMissions", 
    "getMissionsType", 
    "getModeId", 
    "getParallaxType", 
    "getSelectedMissionType", 
    "getSelectedTab", 
    "getTasks", 
    "getTasksType", 
    "onAboutClick", 
    "onChangeTab", 
    "onLoaded", 
    "onMissionSelect", 
    "onNavigate", 
    "onQuit", 
    "onSelectedMissionTaskUnlocked", 
    "parallax", 
    "selectedMission", 
    "setIsParallaxEnabled", 
    "setIsTabsVisible", 
    "setMissions", 
    "setModeId", 
    "setSelectedTab", 
    "setTasks"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_view_model.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getIsParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_view_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getIsTabsVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_view_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_view_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getMissionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_view_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getModeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_view_model.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getParallaxType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_view_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getSelectedMissionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getSelectedTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_view_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getTasks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_view_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getTasksType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_view_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.parallax

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.selectedMission

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setIsParallaxEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_view_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setIsTabsVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_view_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setMissions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_view_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setModeId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_view_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setSelectedTab

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_view_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setTasks

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_view_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_tooltip.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_tooltip.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip"
}

### story_mode.gui.impl.lobby.mission_selection_view.PARALLAX_DEFAULT_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### story_mode.gui.impl.lobby.mission_selection_view.PATH_TO_CONFIGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.impl.lobby.mission_selection_view.STORY_MODE_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow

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

### story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow.logAutoSelect

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow", 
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

### story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow.logMissionSelectClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow", 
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

### story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow.logTabChanged

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow", 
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

### story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator"
}

### story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator"
}

### story_mode.gui.impl.lobby.mission_selection_view.TabsEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "EVENT", 
    "NEWBIES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getAnimationCounter", 
    "getDescription", 
    "getIsCompletedFirstTime", 
    "getIsUnlockedFirstTime", 
    "getRewards", 
    "getRewardsType", 
    "getSecondsBeforeUnlock", 
    "getTaskId", 
    "getTaskState", 
    "setAnimationCounter", 
    "setDescription", 
    "setIsCompletedFirstTime", 
    "setIsUnlockedFirstTime", 
    "setRewards", 
    "setSecondsBeforeUnlock", 
    "setTaskId", 
    "setTaskState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/task_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getAnimationCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/task_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/task_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getIsCompletedFirstTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/task_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getIsUnlockedFirstTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/task_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/task_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/task_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getSecondsBeforeUnlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/task_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getTaskId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/task_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getTaskState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/task_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setAnimationCounter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/task_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/task_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setIsCompletedFirstTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/task_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setIsUnlockedFirstTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/task_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/task_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setSecondsBeforeUnlock

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/task_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setTaskId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/task_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setTaskState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/task_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.TaskStateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMPLETED", 
    "LOCKED", 
    "UNCOMPLETED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view.VIEW_ALIAS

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

### story_mode.gui.impl.lobby.mission_selection_view.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view.WindowLayer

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

### story_mode.gui.impl.lobby.mission_selection_view._getChunks

- Kind: function
- Signature: (count, name, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "count", 
      "name", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view._logger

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

### story_mode.gui.impl.lobby.mission_selection_view._readSection

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view._toJson

- Kind: function
- Signature: (inputData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "inputData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view._totalSeconds

- Kind: function
- Signature: (endDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "endDate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tooltip", 
      "isSpecial", 
      "specialAlias", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.datetime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.


Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view.formatAndFillRewards

- Kind: function
- Signature: (rewards, rewardsModel, idGenerator, bonusCache, maxBonusesInView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "rewards", 
      "rewardsModel", 
      "idGenerator", 
      "bonusCache", 
      "maxBonusesInView"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/utils.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### story_mode.gui.impl.lobby.mission_selection_view.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### story_mode.gui.impl.lobby.mission_selection_view.getEventVisited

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
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "value", 
      "bonusesDict", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.getSharedMenuItems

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
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/utils.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.isLowPreset

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.isTaskCompleted

- Kind: function
- Signature: (progress, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "progress", 
      "missionId", 
      "taskId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/helpers.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.isUnlockedTaskShown

- Kind: function
- Signature: (missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "missionId", 
      "taskId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/account_settings.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.isWelcomeScreenSeen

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

### story_mode.gui.impl.lobby.mission_selection_view.navigateTo

- Kind: function
- Signature: (args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/utils.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.sendViewLoadedEvent

- Kind: function
- Signature: (layoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "layoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/event_dispatcher.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.setEventVisited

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
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.setUnlockedTaskShown

- Kind: function
- Signature: (missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "missionId", 
      "taskId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/account_settings.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.showBrowserOverlayView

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

### story_mode.gui.impl.lobby.mission_selection_view.showEventWelcomeWindow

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
    "filename": "story_mode/scripts/client/story_mode/gui/shared/event_dispatcher.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_selection_view.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.impl.lobby.mission_selection_view.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.BasePrbView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.BasePrbView._quit (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.BasePrbView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip.viewModel (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.fini (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.init (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.formatters (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.layoutManager (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.resourceManager (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.scale (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.systemLocale (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.tutorial (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.uiLogger (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.windowsManager (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.IItemsCache — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.fini (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IItemsCache — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.init (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IItemsCache — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.onDisconnected (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IItemsCache — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.update (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IItemsCache — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IItemsCache — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.items (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IItemsCache — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.waitForSync (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.LogButtons — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.LogButtons — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__requestClanEmblem (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__updateModel (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._getCallbacks (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._getEvents (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._navigateTo (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter.onClanEmblem32x32Received (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter.onPrbEntitySwitched (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter.viewModel (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter — INHERITS → gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.MissionId — INHERITS → enum.IntEnum (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionModel._initialize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getDifficulty (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getDisplayName (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getIsCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getMissionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setDifficulty (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setDisplayName (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setIsCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setMissionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel._initialize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getIsParallaxEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getIsTabsVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getMissions (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getMissionsType (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getModeId (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getParallaxType (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getSelectedMissionType (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getSelectedTab (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getTasks (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getTasksType (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setIsParallaxEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setIsTabsVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setMissions (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setModeId (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setSelectedTab (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setTasks (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.parallax (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.selectedMission (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__getTaskState (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onChangeTab (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onDossiersResync (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onMissionSelect (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onMissionsDataUpdated (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onSettingsUpdated (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onTaskUnlocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onViewStatusChanged (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__openAbout (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__readParallaxConfig (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__selectMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateMissionsModels (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateSelectedMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateSelectedMissionModel (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateTaskRewards (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateTasks (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._getEvents (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._initialize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._onBackgroundLoaded (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._onLoaded (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._quit (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._setComponents (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView.createToolTip (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView.createToolTipContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView — INHERITS → story_mode.gui.impl.lobby.base_prb_view.BasePrbView (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip.viewModel (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow.logAutoSelect (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow.logMissionSelectClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow.logTabChanged (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow — INHERITS → story_mode.uilogging.story_mode.loggers.MissionWindowLogger (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.clear (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.max (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.next (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.TabsEnum — INHERITS → enum.IntEnum (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.TaskModel._initialize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getAnimationCounter (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getDescription (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getIsCompletedFirstTime (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getIsUnlockedFirstTime (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getRewards (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getRewardsType (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getSecondsBeforeUnlock (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getTaskId (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getTaskState (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setAnimationCounter (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setDescription (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setIsCompletedFirstTime (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setIsUnlockedFirstTime (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setRewards (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setSecondsBeforeUnlock (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setTaskId (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setTaskState (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.TaskStateEnum — INHERITS → enum.IntEnum (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.VIEW_ALIAS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.VIEW_ALIAS — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.datetime — INHERITS → datetime.date (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- story_mode.gui.impl.lobby.mission_selection_view — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- story_mode.gui.impl.lobby.mission_selection_view — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- story_mode.gui.impl.lobby.mission_selection_view — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- story_mode.gui.impl.lobby.mission_selection_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- story_mode.gui.impl.lobby.mission_selection_view — IMPORTS → ResMgr (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mission_selection_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mission_selection_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mission_selection_view — IMPORTS → helpers.i18n (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mission_selection_view — IMPORTS → items.vehicles (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mission_selection_view — IMPORTS → json (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mission_selection_view — IMPORTS → logging (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mission_selection_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:11Z | runtime_introspection | Read-only REPL inventory: 215 symbols and 202 relationships.
