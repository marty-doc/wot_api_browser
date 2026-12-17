# advent_calendar_ho.gui.impl.lobby.feature.reward_view runtime API

- Module: advent_calendar_ho.gui.impl.lobby.feature.reward_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:14Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### advent_calendar_ho.gui.impl.lobby.feature.reward_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AdventCalendarBigLootBoxTooltip", 
    "BaseRewardView", 
    "LobbyWindow", 
    "NyGiftMachineTokenTooltip", 
    "R", 
    "RewardBonusGrouper", 
    "RewardView", 
    "RewardWindow", 
    "RewardsBonusGroups", 
    "WindowFlags", 
    "WindowLayer", 
    "_BONUSES_ORDER", 
    "absolute_import", 
    "getRewardBonusPacker", 
    "showLootBoxEntry", 
    "sortBonuses", 
    "typing"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip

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

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillBonusModelItems

- Kind: method
- Signature: (groupModel, groupName, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip", 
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

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillViewModel

- Kind: method
- Signature: (self, viewModel, lootBoxInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip", 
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

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__getModelInfo

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip", 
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

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__onLootBoxesConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip", 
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

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip", 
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

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip", 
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

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip"
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_adventController", 
    "_finalize", 
    "_getEvents", 
    "_getRewardBonusPacker", 
    "_getSortedBonuses", 
    "_isLootBoxInBonuses", 
    "_onClose", 
    "_onLoading", 
    "_onOpenBoxes", 
    "_onRequestOpenDoor", 
    "_onSetBlur", 
    "_processServerDoorOpen", 
    "_requestOpenDoor", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._getRewardBonusPacker

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._getSortedBonuses

- Kind: method
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._isLootBoxInBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onClose

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onLoading

- Kind: method
- Signature: (self, dayId, isProgressionReward, bonuses, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dayId", 
      "isProgressionReward", 
      "bonuses"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onOpenBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onRequestOpenDoor

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onSetBlur

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._processServerDoorOpen

- Kind: method
- Signature: (self, dayId, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dayId", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._requestOpenDoor

- Kind: method
- Signature: (self, doorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doorId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView"
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow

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

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Kind: method
- Signature: (cls, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow", 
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

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow", 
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

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow.getInstances

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow", 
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

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip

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
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_gift_machine_token_tooltip.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip"
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_extractBattleTokens", 
    "_extractCurrencies", 
    "_extractToy", 
    "_itemsCache"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractBattleTokens

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractCurrencies

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractToy

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_REWARD_INFO_RESOURCE", 
    "_REWARD_RESOURCE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getRewardBonusPacker", 
    "_getSortedBonuses", 
    "_onLoading", 
    "_onOpenBoxes", 
    "createToolTipContent"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.reward_view.RewardView"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView._getRewardBonusPacker

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView._getSortedBonuses

- Kind: method
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView._onLoading

- Kind: method
- Signature: (self, dayId, isProgressionReward, bonuses, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dayId", 
      "isProgressionReward", 
      "bonuses"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView._onOpenBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardWindow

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

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardsBonusGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BATTLE_BONUS_5X", 
    "COMPONENTS", 
    "CREDITS", 
    "CREW_BONUSES", 
    "CREW_MEMBER", 
    "DECAL", 
    "EXPERIMENTAL_EQUIPMENT", 
    "FREEXP", 
    "HO_COIN", 
    "LOOTBOX", 
    "MENTORING_LICENSE", 
    "NONE", 
    "NY_CURRENCY", 
    "NY_GP_TOKEN", 
    "NY_TOY", 
    "PREMIUM", 
    "RECERTIFICATION_FORM", 
    "RESERVE_COMBINED_EXP", 
    "RESERVE_CREDITS", 
    "RESERVE_EXP", 
    "STYLE_2D", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.WindowFlags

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

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.WindowLayer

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

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.getRewardBonusPacker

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
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.showLootBoxEntry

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
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.sortBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "groupedBonuses", 
      "excluded", 
      "excludedCls", 
      "bonusesOrder"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/reward_view.py", 
    "first_line": 61, 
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

- advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillBonusModelItems (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillViewModel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__getModelInfo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__onLootBoxesConfigChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._getRewardBonusPacker (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._getSortedBonuses (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._isLootBoxInBonuses (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onClose (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onOpenBoxes (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onRequestOpenDoor (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onSetBlur (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._processServerDoorOpen (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._requestOpenDoor (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView.createToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView.getTooltipData (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow._getParent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow.getInstances (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractBattleTokens (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractCurrencies (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractToy (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper — INHERITS → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView._getRewardBonusPacker (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView._getSortedBonuses (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView._onOpenBoxes (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView — INHERITS → advent_calendar.gui.impl.lobby.feature.reward_view.RewardView (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardsBonusGroups — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:14Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 47 relationships.
