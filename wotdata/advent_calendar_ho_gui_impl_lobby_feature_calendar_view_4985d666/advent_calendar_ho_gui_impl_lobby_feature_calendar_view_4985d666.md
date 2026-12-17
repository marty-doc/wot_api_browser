# advent_calendar_ho.gui.impl.lobby.feature.calendar_view runtime API

- Module: advent_calendar_ho.gui.impl.lobby.feature.calendar_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:10Z
- Symbols: 89
- Resources: 0

## Runtime symbols

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AdventCalendarBigLootBoxTooltip", 
    "BaseCalendarView", 
    "CalendarView", 
    "CalendarWindow", 
    "HOCurrencyProvider", 
    "LobbyWindow", 
    "R", 
    "ResourceBalancePanel", 
    "TooltipConstants", 
    "WindowFlags", 
    "WindowLayer", 
    "absolute_import", 
    "backport", 
    "createAdventCalendarSimpleTooltip", 
    "getProgressionBonusPacker", 
    "typing"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_AdventCalendarBigLootBoxTooltip__adventController", 
    "_AdventCalendarBigLootBoxTooltip__fillBonusModelItems", 
    "_AdventCalendarBigLootBoxTooltip__fillViewModel", 
    "_AdventCalendarBigLootBoxTooltip__getModelInfo", 
    "_AdventCalendarBigLootBoxTooltip__onLootBoxesConfigChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillBonusModelItems

- Kind: method
- Signature: (groupModel, groupName, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "groupModel", 
      "groupName", 
      "bonuses"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/tooltips/advent_calendar_big_lootbox_tooltip.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillViewModel

- Kind: method
- Signature: (self, viewModel, lootBoxInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "lootBoxInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/tooltips/advent_calendar_big_lootbox_tooltip.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__getModelInfo

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/tooltips/advent_calendar_big_lootbox_tooltip.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__onLootBoxesConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/tooltips/advent_calendar_big_lootbox_tooltip.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/tooltips/advent_calendar_big_lootbox_tooltip.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16463, 
    "defaults": [
      ""
    ], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/tooltips/advent_calendar_big_lootbox_tooltip.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView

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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__blockAdventWindowUpdates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__changeBlurState

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__createDoorModel

- Kind: method
- Signature: (self, dayID, firstClosedDayID, isHighlightDoorAnimationAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__createProgressionInfo

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__createProgressionRewardModels

- Kind: method
- Signature: (self, quest, prevState, prevRequiredTokensAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__fillDoors

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__getPhaseState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__getProgressionRewardInProgressIdx

- Kind: method
- Signature: (self, progressionRewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onBalanceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onDoorOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onDoorsStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onInfoClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onIntroCloseStarted

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onOpenDoorAnimEnded

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onOpenDoorAnimStarted

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onOpenDownloadLink

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onProgressionAnimationCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onSettingsChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onShowPurchaseDialogWindow

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onWalletChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__openAdventDoor

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__openIntro

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__releaseAdventWindowUpdates

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__showProgressionRewardWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__showPurchaseDialogWindow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__showRewardScreen

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__updateProgressionRewards

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__worldDrawCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._getPostActivePhaseSubTitle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._getProgressionBonusPacker

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._onClose

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BALANCE_PANEL_RESOURCE", 
    "_CalendarView__isConvertPopoverAvailable", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents", 
    "_getPostActivePhaseSubTitle", 
    "_getProgressionBonusPacker", 
    "_onLoading", 
    "createToolTipContent"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__isConvertPopoverAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._getPostActivePhaseSubTitle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._getProgressionBonusPacker

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/calendar_view.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarWindow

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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOCurrencyProvider__onBalanceUpdated", 
    "_hoController", 
    "fini", 
    "getBalance", 
    "icon", 
    "init", 
    "name"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider._HOCurrencyProvider__onBalanceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/currency_provider.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/currency_provider.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.getBalance

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/currency_provider.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/currency_provider.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow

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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Kind: method
- Signature: (cls, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow.getInstances

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow", 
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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ResourceBalancePanel__getCollectState", 
    "_ResourceBalancePanel__hoController", 
    "_ResourceBalancePanel__onBalanceUpdated", 
    "_ResourceBalancePanel__onCollectResources", 
    "_ResourceBalancePanel__onGoToResources", 
    "_ResourceBalancePanel__onWalletChanged", 
    "_ResourceBalancePanel__updateCollecting", 
    "_ResourceBalancePanel__updateResources", 
    "_ResourceBalancePanel__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createPopOverContent", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__getCollectState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__onBalanceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__onCollectResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__onGoToResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__onWalletChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__updateCollecting

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__updateResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.TooltipConstants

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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.WindowFlags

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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.WindowLayer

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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.createAdventCalendarSimpleTooltip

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

### advent_calendar_ho.gui.impl.lobby.feature.calendar_view.getProgressionBonusPacker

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
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/progression_reward_packers.py", 
    "first_line": 17, 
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

- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillBonusModelItems (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillViewModel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__getModelInfo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__onLootBoxesConfigChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.AdventCalendarBigLootBoxTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__blockAdventWindowUpdates (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__changeBlurState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__createDoorModel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__createProgressionInfo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__createProgressionRewardModels (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__fillDoors (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__getPhaseState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__getProgressionRewardInProgressIdx (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onBalanceUpdated (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onDoorOpened (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onDoorsStateChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onInfoClick (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onIntroCloseStarted (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onOpenDoorAnimEnded (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onOpenDoorAnimStarted (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onOpenDownloadLink (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onProgressionAnimationCompleted (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onSettingsChange (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onShowPurchaseDialogWindow (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__onWalletChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__openAdventDoor (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__openIntro (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__releaseAdventWindowUpdates (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__showProgressionRewardWindow (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__showPurchaseDialogWindow (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__showRewardScreen (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__updateModel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__updateProgressionRewards (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._CalendarView__worldDrawCallback (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._getListeners (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._getPostActivePhaseSubTitle (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._getProgressionBonusPacker (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._onClose (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView.createToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView.getTooltipData (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.BaseCalendarView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._CalendarView__isConvertPopoverAvailable (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._getChildComponents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._getPostActivePhaseSubTitle (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._getProgressionBonusPacker (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarView — INHERITS → advent_calendar.gui.impl.lobby.feature.calendar_view.CalendarView (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.CalendarWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider._HOCurrencyProvider__onBalanceUpdated (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.fini (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.getBalance (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.init (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.icon (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider.name (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.HOCurrencyProvider — INHERITS → advent_calendar.gui.impl.lobby.feature.currency_provider.CurrencyProvider (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow._getParent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow.getInstances (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.LobbyWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__getCollectState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__onBalanceUpdated (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__onCollectResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__onGoToResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__onWalletChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__updateCollecting (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._ResourceBalancePanel__updateResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel.createPopOverContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.ResourceBalancePanel — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.TooltipConstants — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.calendar_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:10Z | runtime_introspection | Read-only REPL inventory: 89 symbols and 88 relationships.
