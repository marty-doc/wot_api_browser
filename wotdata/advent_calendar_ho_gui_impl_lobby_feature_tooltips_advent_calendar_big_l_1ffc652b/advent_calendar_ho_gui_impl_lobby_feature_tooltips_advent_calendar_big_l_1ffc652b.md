# advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip runtime API

- Module: advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:15Z
- Symbols: 121
- Resources: 0

## Runtime symbols

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ADVENT_CALENDAR_TOKEN", 
    "AdventCalendarBigLootBoxTooltip", 
    "BONUS_TYPE_TO_ICON_NAME", 
    "BigLootboxTooltipModel", 
    "BonusItemViewModel", 
    "IAdventCalendarController", 
    "LootboxGroupModel", 
    "OrderedDict", 
    "ProgressionState", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "_PROBABILITY_GROUPS_ORDER", 
    "_adjustProbabilityForUi", 
    "_logger", 
    "_sortBonuses", 
    "_sortGroups", 
    "_sortUiValues", 
    "absolute_import", 
    "decimal_round", 
    "dependency", 
    "fillStringsArray", 
    "getAccountTokensAmount", 
    "getLootBoxInfo", 
    "getQuestNeededTokensCount", 
    "logging", 
    "typing"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ADVENT_CALENDAR_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip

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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillBonusModelItems

- Kind: method
- Signature: (groupModel, groupName, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillViewModel

- Kind: method
- Signature: (self, viewModel, lootBoxInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__getModelInfo

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__onLootBoxesConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getBoxCategory", 
    "getBoxName", 
    "getDoorsToOpenAmount", 
    "getGroups", 
    "getGroupsType", 
    "getIsPostEvent", 
    "getIsShowStatus", 
    "getState", 
    "setBoxCategory", 
    "setBoxName", 
    "setDoorsToOpenAmount", 
    "setGroups", 
    "setIsPostEvent", 
    "setIsShowStatus", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/big_lootbox_tooltip_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getBoxCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/big_lootbox_tooltip_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getBoxName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/big_lootbox_tooltip_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getDoorsToOpenAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/big_lootbox_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/big_lootbox_tooltip_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getGroupsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/big_lootbox_tooltip_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getIsPostEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/big_lootbox_tooltip_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getIsShowStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/big_lootbox_tooltip_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/big_lootbox_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setBoxCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/big_lootbox_tooltip_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setBoxName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/big_lootbox_tooltip_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setDoorsToOpenAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/big_lootbox_tooltip_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setGroups

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/big_lootbox_tooltip_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setIsPostEvent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/big_lootbox_tooltip_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setIsShowStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/big_lootbox_tooltip_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/big_lootbox_tooltip_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel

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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/bonus_item_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/bonus_item_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/bonus_item_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/bonus_item_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.getValueType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/bonus_item_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.setIconName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/bonus_item_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/bonus_item_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/bonus_item_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController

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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Kind: method
- Signature: (self, dayID, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.completedAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getCurrentDayNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getCurrentTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getDoorOpenQuestName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getDoorOpenTimeUI

- Kind: method
- Signature: (self, doorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getDoorOpenTokenName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getQuestByDayId

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getRewardsLootBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isAvailableAndActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isAvailableAndPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isDoorOpened

- Kind: method
- Signature: (self, dayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isFirstEventDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isInActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isInPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.lootBoxesTooltipConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.postEventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.postEventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.progressionQuestMayBeCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.progressionRewardQuestsOrdered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.startDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ATTACHMENTS", 
    "CUSTOMIZATIONS", 
    "GUARANTEED", 
    "HIGH_TIER_VEHICLES", 
    "HO_ITEMS", 
    "LOW_TIER_VEHICLES", 
    "RESOURCES", 
    "_initialize", 
    "getBonusItems", 
    "getBonusItemsType", 
    "getGroupName", 
    "getProbability", 
    "setBonusItems", 
    "setGroupName", 
    "setProbability"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/lootbox_group_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.getBonusItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/lootbox_group_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.getBonusItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/lootbox_group_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.getGroupName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/lootbox_group_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.getProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/lootbox_group_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.setBonusItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/lootbox_group_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.setGroupName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/lootbox_group_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.setProbability

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/tooltips/lootbox_group_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ProgressionState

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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl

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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings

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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings", 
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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip._PROBABILITY_GROUPS_ORDER

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OrderedDict__hardroot", 
      "type": "BWAutoImport._Link"
    }, 
    {
      "name": "_OrderedDict__root", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_OrderedDict__map", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "BWAutoImport.OrderedDict"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip._adjustProbabilityForUi

- Kind: function
- Signature: (probability)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "probability"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/tooltips/advent_calendar_big_lootbox_tooltip.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip._logger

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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip._sortBonuses

- Kind: function
- Signature: (bonus, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonus", 
      "groupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/tooltips/advent_calendar_big_lootbox_tooltip.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip._sortGroups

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/tooltips/advent_calendar_big_lootbox_tooltip.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip._sortUiValues

- Kind: function
- Signature: (value, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "value", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/tooltips/advent_calendar_big_lootbox_tooltip.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.decimal_round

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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.fillStringsArray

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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.getAccountTokensAmount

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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.getLootBoxInfo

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

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.getQuestNeededTokensCount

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillBonusModelItems (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillViewModel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__getModelInfo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__onLootBoxesConfigChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getBoxCategory (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getBoxName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getDoorsToOpenAmount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getGroups (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getGroupsType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getIsPostEvent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getIsShowStatus (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setBoxCategory (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setBoxName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setDoorsToOpenAmount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setGroups (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setIsPostEvent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setIsShowStatus (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.getIconName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.getType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.getValue (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.getValueType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.setIconName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.setType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.setValue (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.getBonusItems (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.getBonusItemsType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.getGroupName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.getProbability (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.setBonusItems (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.setGroupName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.setProbability (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.clear (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.copy (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.fromkeys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.items (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.iteritems (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.iterkeys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.itervalues (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.keys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.move_to_end (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.pop (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.popitem (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.setdefault (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.update (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.values (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ProgressionState — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.clear (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.flags (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.model (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.proxy (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip — EXPOSES_RUNTIME_INSTANCE → BWAutoImport.OrderedDict (Instance found in module global namespace)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip — IMPORTS → logging (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:15Z | runtime_introspection | Read-only REPL inventory: 121 symbols and 116 relationships.
