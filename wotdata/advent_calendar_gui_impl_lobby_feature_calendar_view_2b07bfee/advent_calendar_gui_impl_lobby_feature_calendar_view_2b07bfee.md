# advent_calendar.gui.impl.lobby.feature.calendar_view runtime API

- Module: advent_calendar.gui.impl.lobby.feature.calendar_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:53Z
- Symbols: 297
- Resources: 0

## Runtime symbols

### advent_calendar.gui.impl.lobby.feature.calendar_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "ADVENT_CALENDAR_MAIN_WINDOW_SOUND", 
    "ADVENT_CALENDAR_TOKEN", 
    "AdventCalendar", 
    "AdventCalendarAllRewardsTooltip", 
    "AdventCalendarEvent", 
    "AdventCalendarSimpleTooltip", 
    "AsyncEvent", 
    "AsyncScope", 
    "BigWorld", 
    "BrokenPromiseError", 
    "CONFIG_TO_MODEL_MARK_MAP", 
    "CalendarView", 
    "CalendarWindow", 
    "DoorMarkType", 
    "DoorState", 
    "DoorViewModel", 
    "EVENT_BUS_SCOPE", 
    "EventType", 
    "FADE_IN_ANIMATION_TIME", 
    "IAdventCalendarController", 
    "IEventsCache", 
    "IWalletController", 
    "LobbyWindow", 
    "MainViewModel", 
    "Mark", 
    "ProgressionState", 
    "QUEST_COMPLETED_TIMEOUT", 
    "R", 
    "StandardCurrencyProvider", 
    "StatePhase", 
    "TimeoutError", 
    "TooltipConstants", 
    "TooltipData", 
    "URLMacros", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowLayer", 
    "_INVALID_IDX", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "args2params", 
    "backport", 
    "createAdventCalendarSimpleTooltip", 
    "createBackportTooltipDecorator", 
    "decimal_round", 
    "delay", 
    "dependency", 
    "first", 
    "getAccountTokensAmount", 
    "getAdventCalendarSetting", 
    "getDoorState", 
    "getFirstClosedDayID", 
    "getProgressionBonusPacker", 
    "getQuestNeededTokensCount", 
    "isAdventAnimationEnabled", 
    "json", 
    "logging", 
    "nextTick", 
    "pushOpenDoorFailedError", 
    "setAdventCalendarSetting", 
    "showAdventCalendarIntroWindow", 
    "showPurchaseDialogWindow", 
    "showRewardWindow", 
    "time", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ADVENT_CALENDAR_MAIN_WINDOW_SOUND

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

### advent_calendar.gui.impl.lobby.feature.calendar_view.ADVENT_CALENDAR_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FIRST_ENTRY_NOTIFICATION_SHOWING_DAY", 
    "INTRO_SHOWN", 
    "LAST_DAY_POPUP_SEEN", 
    "LAST_HIGHLIGHTED_DOOR", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_AdventCalendarAllRewardsTooltip__adventCalendarController", 
    "_AdventCalendarAllRewardsTooltip__processRewardGroups", 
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

### advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip._AdventCalendarAllRewardsTooltip__processRewardGroups

- Kind: method
- Signature: (rewardGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewardGroups"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/tooltips/advent_calendar_all_rewards_tooltip.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/tooltips/advent_calendar_all_rewards_tooltip.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CHANGE_BLUR_STATUS", 
    "INTRO_CLOSE_STARTED", 
    "PROGRESSION_REWARD_VIEWED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarSimpleTooltip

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
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarSimpleTooltip._onLoading

- Kind: method
- Signature: (self, payload)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarSimpleTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "payload"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/tooltips/advent_calendar_simple_tooltip_view.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent._cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "promise"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.is_set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "destroy", 
    "registerObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope.registerObject

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.BrokenPromiseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_CalendarView__OPEN_DOOR_ANIM_TIME", 
    "_CalendarView__UPDATE_DOOR_ANIMATION_DELTA_TIME", 
    "_CalendarView__adventController", 
    "_CalendarView__blockAdventWindowUpdates", 
    "_CalendarView__changeBlurState", 
    "_CalendarView__createDoorModel", 
    "_CalendarView__createProgressionInfo", 
    "_CalendarView__createProgressionRewardModels", 
    "_CalendarView__eventsCache", 
    "_CalendarView__fillDoors", 
    "_CalendarView__getPhaseState", 
    "_CalendarView__getProgressionRewardInProgressIdx", 
    "_CalendarView__onBalanceUpdated", 
    "_CalendarView__onDoorOpened", 
    "_CalendarView__onDoorsStateChanged", 
    "_CalendarView__onInfoClick", 
    "_CalendarView__onIntroCloseStarted", 
    "_CalendarView__onOpenDoorAnimEnded", 
    "_CalendarView__onOpenDoorAnimStarted", 
    "_CalendarView__onOpenDownloadLink", 
    "_CalendarView__onProgressionAnimationCompleted", 
    "_CalendarView__onSettingsChange", 
    "_CalendarView__onShowPurchaseDialogWindow", 
    "_CalendarView__onWalletChanged", 
    "_CalendarView__openAdventDoor", 
    "_CalendarView__openIntro", 
    "_CalendarView__releaseAdventWindowUpdates", 
    "_CalendarView__showProgressionRewardWindow", 
    "_CalendarView__showPurchaseDialogWindow", 
    "_CalendarView__showRewardScreen", 
    "_CalendarView__updateModel", 
    "_CalendarView__updateProgressionRewards", 
    "_CalendarView__worldDrawCallback", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_getPostActivePhaseSubTitle", 
    "_getProgressionBonusPacker", 
    "_initialize", 
    "_onClose", 
    "_onLoading", 
    "_wallet", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__blockAdventWindowUpdates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__changeBlurState

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__createDoorModel

- Kind: method
- Signature: (self, dayID, firstClosedDayID, isHighlightDoorAnimationAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dayID", 
      "firstClosedDayID", 
      "isHighlightDoorAnimationAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__createProgressionInfo

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__createProgressionRewardModels

- Kind: method
- Signature: (self, quest, prevState, prevRequiredTokensAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "quest", 
      "prevState", 
      "prevRequiredTokensAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__fillDoors

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__getPhaseState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__getProgressionRewardInProgressIdx

- Kind: method
- Signature: (self, progressionRewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressionRewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onBalanceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onDoorOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onDoorsStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onInfoClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onIntroCloseStarted

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onOpenDoorAnimEnded

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onOpenDoorAnimStarted

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onOpenDownloadLink

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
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

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onProgressionAnimationCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onSettingsChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onShowPurchaseDialogWindow

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onWalletChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__openAdventDoor

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dayId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__openIntro

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFirstTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__releaseAdventWindowUpdates

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__showProgressionRewardWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__showPurchaseDialogWindow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__showRewardScreen

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__updateProgressionRewards

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__worldDrawCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._getPostActivePhaseSubTitle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._getProgressionBonusPacker

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._onClose

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorMarkType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "NONE", 
    "NY_MODE", 
    "NY_START", 
    "RANGE", 
    "WDR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CLOSED", 
    "EXPIRED", 
    "OPENED", 
    "READY_TO_OPEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getDayId", 
    "getDoorState", 
    "getIsEnoughResources", 
    "getMark", 
    "getOpenAnimationRequired", 
    "getOpenTimeStamp", 
    "getPrice", 
    "setDayId", 
    "setDoorState", 
    "setIsEnoughResources", 
    "setMark", 
    "setOpenAnimationRequired", 
    "setOpenTimeStamp", 
    "setPrice"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getDayId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getDoorState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getIsEnoughResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getMark

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getOpenAnimationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getOpenTimeStamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setDayId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setDoorState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setIsEnoughResources

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setMark

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setOpenAnimationRequired

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setOpenTimeStamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/door_view_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.EventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "OPEN_DOOR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.FADE_IN_ANIMATION_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "awaitDoorOpenQuestCompletion", 
    "completedAwardsQuests", 
    "config", 
    "getAdventCalendarGroupedQuestsRewards", 
    "getCurrentDayNumber", 
    "getCurrentTime", 
    "getDoorOpenQuestName", 
    "getDoorOpenTimeUI", 
    "getDoorOpenTokenName", 
    "getQuestByDayId", 
    "getRewardsLootBox", 
    "isActive", 
    "isAvailable", 
    "isAvailableAndActivePhase", 
    "isAvailableAndPostActivePhase", 
    "isDoorOpened", 
    "isEnabled", 
    "isFirstEventDay", 
    "isInActivePhase", 
    "isInPostActivePhase", 
    "lootBoxesTooltipConfig", 
    "onConfigChanged", 
    "onDoorOpened", 
    "onDoorsStateChanged", 
    "onLootBoxesConfigChanged", 
    "postEventEndDate", 
    "postEventStartDate", 
    "progressionQuestMayBeCompleted", 
    "progressionRewardQuestsOrdered", 
    "startDate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Kind: method
- Signature: (self, dayID, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dayID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.completedAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getCurrentDayNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getCurrentTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getDoorOpenQuestName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "day"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getDoorOpenTimeUI

- Kind: method
- Signature: (self, doorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doorId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getDoorOpenTokenName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "day"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getQuestByDayId

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dayId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getRewardsLootBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isAvailableAndActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isAvailableAndPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isDoorOpened

- Kind: method
- Signature: (self, dayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dayID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isFirstEventDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isInActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isInPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.lootBoxesTooltipConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.postEventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.postEventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.progressionQuestMayBeCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "openedDoorsAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.progressionRewardQuestsOrdered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.startDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LobbyWindow__appLoader", 
    "_LobbyWindow__gui", 
    "_LobbyWindow__loadedWindowPredicate", 
    "_getParent", 
    "getInstances"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Kind: method
- Signature: (cls, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "parent", 
      "content"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow.getInstances

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "_initialize", 
    "event", 
    "getBalanceCurrencyValue", 
    "getBalancePluginPath", 
    "getCurrencyIcon", 
    "getCurrencyName", 
    "getCurrencyTooltipId", 
    "getDoorOpenBlocked", 
    "getDoors", 
    "getDoorsType", 
    "getEventType", 
    "getIsAnimationEnabled", 
    "getIsBalancePanelVisible", 
    "getIsCalendarCompleted", 
    "getIsIntroScreenVisible", 
    "getIsWalletAvailable", 
    "getPostEventEndDate", 
    "getPostEventStartDate", 
    "getProgressionRewardsType", 
    "getShowBlur", 
    "getStartTime", 
    "getStatePhase", 
    "getSubTitle", 
    "onAnimationCompleted", 
    "onClose", 
    "onInfoClick", 
    "onOpenDoorAnimEnded", 
    "onOpenDoorAnimStarted", 
    "onOpenDownloadLink", 
    "onShowPurchaseDialog", 
    "progressionRewards", 
    "setBalanceCurrencyValue", 
    "setBalancePluginPath", 
    "setCurrencyIcon", 
    "setCurrencyName", 
    "setCurrencyTooltipId", 
    "setDoorOpenBlocked", 
    "setDoors", 
    "setIsAnimationEnabled", 
    "setIsBalancePanelVisible", 
    "setIsCalendarCompleted", 
    "setIsIntroScreenVisible", 
    "setIsWalletAvailable", 
    "setPostEventEndDate", 
    "setPostEventStartDate", 
    "setShowBlur", 
    "setStartTime", 
    "setStatePhase", 
    "setSubTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.event

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getBalanceCurrencyValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getBalancePluginPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getCurrencyIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getCurrencyName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getCurrencyTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getDoorOpenBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getDoors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getDoorsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getEventType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsAnimationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsBalancePanelVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsCalendarCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsIntroScreenVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsWalletAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getPostEventEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getPostEventStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getProgressionRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getShowBlur

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getStatePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getSubTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.progressionRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setBalanceCurrencyValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setBalancePluginPath

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setCurrencyIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setCurrencyName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setCurrencyTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setDoorOpenBlocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setDoors

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsAnimationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsBalancePanelVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsCalendarCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsIntroScreenVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsWalletAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setPostEventEndDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setPostEventStartDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setShowBlur

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setStartTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setStatePhase

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setSubTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.Mark

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "NONE", 
    "NY", 
    "NY_EVENT", 
    "WDR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ProgressionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "REWARD_IN_PROGRESS", 
    "REWARD_LOCKED", 
    "REWARD_RECEIVED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.QUEST_COMPLETED_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_StandardCurrencyProvider__DYNAMIC_CURRENCIES_KEY", 
    "_StandardCurrencyProvider__onBalanceChanged", 
    "_itemsCache", 
    "fini", 
    "getBalance", 
    "init"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider._StandardCurrencyProvider__onBalanceChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/currency_provider.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/currency_provider.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider.getBalance

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/currency_provider.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/currency_provider.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.StatePhase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE_PHASE", 
    "POST_ACTIVE_PHASE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.TimeoutError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LOOTBOX", 
    "NOT_ENOUGH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros._getUserMacrosName

- Kind: method
- Signature: (self, macros)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "macros"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros._replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros", 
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

### advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros.hasMarcos

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros.parse

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros", 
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

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.WindowLayer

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

### advent_calendar.gui.impl.lobby.feature.calendar_view._INVALID_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### advent_calendar.gui.impl.lobby.feature.calendar_view._logger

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

### advent_calendar.gui.impl.lobby.feature.calendar_view.adisp_process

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

### advent_calendar.gui.impl.lobby.feature.calendar_view.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.createAdventCalendarSimpleTooltip

- Kind: function
- Signature: (header, body)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "header", 
      "body"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/tooltips/advent_calendar_simple_tooltip_view.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "number", 
      "precision", 
      "rounding"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "ROUND_HALF_UP"
    ], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.delay

- Kind: function
- Signature: (timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timeout"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.first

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

### advent_calendar.gui.impl.lobby.feature.calendar_view.getAccountTokensAmount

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.getAdventCalendarSetting

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settingName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/advent_helper.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.getDoorState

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.getFirstClosedDayID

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.getProgressionBonusPacker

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
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/progression_reward_packers.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.getQuestNeededTokensCount

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/advent_helper.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.isAdventAnimationEnabled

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
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/advent_helper.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.nextTick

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
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.pushOpenDoorFailedError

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
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/advent_helper.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.setAdventCalendarSetting

- Kind: function
- Signature: (settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "settingName", 
      "settingValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/advent_helper.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.showAdventCalendarIntroWindow

- Kind: function
- Signature: (**kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/shared/event_dispatcher.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.showPurchaseDialogWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.showRewardWindow

- Kind: function
- Signature: (**kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/shared/event_dispatcher.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.wg_async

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
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.calendar_view.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip._AdventCalendarAllRewardsTooltip__processRewardGroups (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip.viewModel (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarAllRewardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarSimpleTooltip — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarSimpleTooltip._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendarSimpleTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AdventCalendar — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent._cancel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.clear (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.destroy (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.is_set (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.set (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent.wait (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncEvent — INHERITS → wg_async.AsyncObject (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope.destroy (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope.registerObject (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.AsyncScope — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__blockAdventWindowUpdates (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__changeBlurState (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__createDoorModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__createProgressionInfo (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__createProgressionRewardModels (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__fillDoors (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__getPhaseState (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__getProgressionRewardInProgressIdx (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onBalanceUpdated (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onDoorOpened (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onDoorsStateChanged (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onInfoClick (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onIntroCloseStarted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onOpenDoorAnimEnded (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onOpenDoorAnimStarted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onOpenDownloadLink (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onProgressionAnimationCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onSettingsChange (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onShowPurchaseDialogWindow (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__onWalletChanged (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__openAdventDoor (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__openIntro (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__releaseAdventWindowUpdates (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__showProgressionRewardWindow (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__showPurchaseDialogWindow (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__showRewardScreen (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__updateModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__updateProgressionRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__worldDrawCallback (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._finalize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._getEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._getListeners (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._getPostActivePhaseSubTitle (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._getProgressionBonusPacker (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._onClose (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView.createToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView.createToolTipContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView.getTooltipData (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView.viewModel (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorMarkType — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorState — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getDoorState (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getIsEnoughResources (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getMark (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getOpenAnimationRequired (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getOpenTimeStamp (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.getPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setDoorState (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setIsEnoughResources (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setMark (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setOpenAnimationRequired (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setOpenTimeStamp (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel.setPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.DoorViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.EventType — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IAdventCalendarController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.clear (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.fini (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getActionEntities (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getActions (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAllEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAllQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getCompensation (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getGroups (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getItemAction (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestByID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getRentAction (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.init (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.start (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.stop (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.update (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.dailyQuests (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.isStarted (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.prefetcher (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.questsProgress (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache.waitForSync (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.componentsStatuses (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.isAvailable (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.isNotAvailable (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.isSyncing (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController.status (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow._getParent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow.getInstances (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.LobbyWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getBalanceCurrencyValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getBalancePluginPath (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getCurrencyIcon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getCurrencyName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getCurrencyTooltipId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getDoorOpenBlocked (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getDoors (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getDoorsType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getEventType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsAnimationEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsBalancePanelVisible (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsCalendarCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsIntroScreenVisible (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getIsWalletAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getPostEventEndDate (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getPostEventStartDate (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getProgressionRewardsType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getShowBlur (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getStartTime (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getStatePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.getSubTitle (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setBalanceCurrencyValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setBalancePluginPath (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setCurrencyIcon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setCurrencyName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setCurrencyTooltipId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setDoorOpenBlocked (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setDoors (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsAnimationEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsBalancePanelVisible (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsCalendarCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsIntroScreenVisible (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setIsWalletAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setPostEventEndDate (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setPostEventStartDate (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setShowBlur (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setStartTime (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setStatePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.setSubTitle (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.event (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel.progressionRewards (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.MainViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.Mark — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ProgressionState — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider._StandardCurrencyProvider__onBalanceChanged (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider.fini (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider.getBalance (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider.init (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.StandardCurrencyProvider — INHERITS → advent_calendar.gui.impl.lobby.feature.currency_provider.CurrencyProvider (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.StatePhase — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TimeoutError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipConstants — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData._asdict (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData._make (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData._replace (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.isSpecial (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.isWulfTooltip (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.specialAlias (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.specialArgs (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData.tooltip (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros._getUserMacrosName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros._replace (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros.clear (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros.hasMarcos (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros.parse (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.URLMacros — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._constructChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._finalize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._getChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._getChildComponents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._getRoot (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._initChildren (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._prepareChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._prepareChildren (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._registerChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._removeChildren (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._setChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent._unregisterChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.isEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.prepare (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.setEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.dependencies (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent.dependents (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.calendar_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.calendar_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar.gui.impl.lobby.feature.calendar_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- advent_calendar.gui.impl.lobby.feature.calendar_view — IMPORTS → BigWorld (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.calendar_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.calendar_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.calendar_view — IMPORTS → json (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.calendar_view — IMPORTS → logging (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.calendar_view — IMPORTS → time (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.calendar_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:53Z | runtime_introspection | Read-only REPL inventory: 297 symbols and 277 relationships.
