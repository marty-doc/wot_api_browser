# advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip runtime API

- Module: advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:58Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AdventCalendarAllRewardsTooltip", 
    "AllRewardsTooltipViewModel", 
    "BonusItemViewModel", 
    "IAdventCalendarController", 
    "PROGRESSION_REWARD_TYPE_TO_ICON", 
    "QuestRewardsGroups", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_QUEST_REWARDS_GROUPS_ORDER", 
    "_rewardsGroupsSortOrder", 
    "absolute_import", 
    "dependency", 
    "fillStringsArray"
  ]
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip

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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip._AdventCalendarAllRewardsTooltip__processRewardGroups

- Kind: method
- Signature: (rewardGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_initialize", 
    "getRewards", 
    "getRewardsType", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/tooltips/all_rewards_tooltip_view_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/tooltips/all_rewards_tooltip_view_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/tooltips/all_rewards_tooltip_view_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/tooltips/all_rewards_tooltip_view_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getIconName", 
    "getType", 
    "getValue", 
    "getValueType", 
    "setIconName", 
    "setType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/tooltips/bonus_item_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/tooltips/bonus_item_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/tooltips/bonus_item_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/tooltips/bonus_item_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.getValueType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/tooltips/bonus_item_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.setIconName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/tooltips/bonus_item_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/tooltips/bonus_item_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/tooltips/bonus_item_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController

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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Kind: method
- Signature: (self, dayID, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.completedAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getCurrentDayNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getCurrentTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getDoorOpenQuestName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getDoorOpenTimeUI

- Kind: method
- Signature: (self, doorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getDoorOpenTokenName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getQuestByDayId

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getRewardsLootBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isAvailableAndActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isAvailableAndPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isDoorOpened

- Kind: method
- Signature: (self, dayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isFirstEventDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isInActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isInPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.lootBoxesTooltipConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.postEventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.postEventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.progressionQuestMayBeCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.progressionRewardQuestsOrdered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.startDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.QuestRewardsGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BOOSTERS", 
    "CREW_BONUSES_OR_X5", 
    "CURRENCIES_AND_PREMIUM", 
    "CUSTOMIZATIONS", 
    "EXPERIMENTAL_EQUIPMENT_AND_COMPONENTS", 
    "PROGRESSION_REWARDS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip._rewardsGroupsSortOrder

- Kind: function
- Signature: (bonusGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusGroup"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/tooltips/advent_calendar_all_rewards_tooltip.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.fillStringsArray

- Kind: function
- Signature: (strings, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "strings", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 326, 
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

- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip._AdventCalendarAllRewardsTooltip__processRewardGroups (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip.viewModel (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel.getRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel.getRewardsType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel.setRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.getIconName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.getType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.getValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.getValueType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.setIconName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.setType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.setValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.QuestRewardsGroups — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewFlags — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewFlags.getViewType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._finalize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.clear (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.flags (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.model (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.proxy (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:58Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 73 relationships.
