# story_mode.gui.impl.lobby.story_mode_event_banner runtime API

- Module: story_mode.gui.impl.lobby.story_mode_event_banner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:13Z
- Symbols: 109
- Resources: 0

## Runtime symbols

### story_mode.gui.impl.lobby.story_mode_event_banner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "EntryPointLogger", 
    "EventBannerState", 
    "EventBannerTooltip", 
    "EventBannersContainer", 
    "IStoryModeController", 
    "NewbieBannerTooltip", 
    "NewbieEntryPointLogger", 
    "ONE_DAY", 
    "ONE_MINUTE", 
    "R", 
    "StandardEventBanner", 
    "StoryModeEventBanner", 
    "StoryModeNewbieBanner", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getEventEntryPointShown", 
    "getEventVisited", 
    "getNewbieEntryPointAnimationSeenId", 
    "getServerUTCTime", 
    "getTimestampFromUTC", 
    "setEventEntryPointShown", 
    "setNewbieEntryPointAnimationSeenId", 
    "settingsSchema", 
    "typing"
  ]
}

### story_mode.gui.impl.lobby.story_mode_event_banner.EntryPointLogger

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

### story_mode.gui.impl.lobby.story_mode_event_banner.EntryPointLogger.logClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EntryPointLogger", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/constants/event_banner_state.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip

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

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/event_banner_tooltip.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/event_banner_tooltip.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_instance", 
    "events", 
    "getEventBanner", 
    "registerEventBanner", 
    "startPersistentListening", 
    "unregisterEventBanner"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventBannerCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventBannerCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController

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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.NewbieBannerTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### story_mode.gui.impl.lobby.story_mode_event_banner.NewbieBannerTooltip._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.NewbieBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/newbie_banner_tooltip.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.NewbieEntryPointLogger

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

### story_mode.gui.impl.lobby.story_mode_event_banner.NewbieEntryPointLogger.logClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.NewbieEntryPointLogger", 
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

### story_mode.gui.impl.lobby.story_mode_event_banner.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.ONE_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "bannerState", 
    "borderColor", 
    "eventEndDate", 
    "eventStartDate", 
    "fillModel", 
    "hasRewards", 
    "iconsPath", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "playAppearAnim", 
    "timerText", 
    "timerValue", 
    "title", 
    "videosPath"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner"
  ]
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/standard_event_banner.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.hasRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.iconsPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.videosPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "NAME", 
    "_controller", 
    "_onSettingsUpdated", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "showTimerBeforeEventEnd", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner._onSettingsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/story_mode_event_banner.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/story_mode_event_banner.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/story_mode_event_banner.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/story_mode_event_banner.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/story_mode_event_banner.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.showTimerBeforeEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "NAME", 
    "_controller", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "onClick", 
    "playAppearAnim"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/story_mode_event_banner.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/story_mode_event_banner.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner"
}

### story_mode.gui.impl.lobby.story_mode_event_banner.getEventEntryPointShown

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
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.getEventVisited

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

### story_mode.gui.impl.lobby.story_mode_event_banner.getNewbieEntryPointAnimationSeenId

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
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.getServerUTCTime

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
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.getTimestampFromUTC

- Kind: function
- Signature: (timeStructInUTC)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timeStructInUTC"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.setEventEntryPointShown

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
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.story_mode_event_banner.setNewbieEntryPointAnimationSeenId

- Kind: function
- Signature: (missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/account_settings.py", 
    "first_line": 64, 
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

- story_mode.gui.impl.lobby.story_mode_event_banner.EntryPointLogger — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.EntryPointLogger.logClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.EntryPointLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerState — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerState._initialize (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip.viewModel (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.events (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.NewbieBannerTooltip — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.NewbieBannerTooltip._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.NewbieBannerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.NewbieEntryPointLogger — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.NewbieEntryPointLogger.logClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.NewbieEntryPointLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.title (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner._onSettingsUpdated (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.createToolTipContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.onAppear (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.onClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.onDisappear (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.bannerState (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.borderColor (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.inProgressDescription (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.introDescription (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.isMode (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.playAppearAnim (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.timerValue (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.createToolTipContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner — DECLARES_METHOD → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.onClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.bannerState (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.borderColor (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.inProgressDescription (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.introDescription (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.isMode (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner — DECLARES_PROPERTY → story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.playAppearAnim (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- story_mode.gui.impl.lobby.story_mode_event_banner — IMPORTS → helpers.dependency (Runtime module namespace reference)
- story_mode.gui.impl.lobby.story_mode_event_banner — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:13Z | runtime_introspection | Read-only REPL inventory: 109 symbols and 102 relationships.
