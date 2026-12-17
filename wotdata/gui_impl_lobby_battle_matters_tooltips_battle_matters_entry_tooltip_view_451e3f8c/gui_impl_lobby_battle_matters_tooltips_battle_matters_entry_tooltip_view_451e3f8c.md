# gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view runtime API

- Module: gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:27Z
- Symbols: 104
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleMattersEntitlementsBonusUIPacker", 
    "BattleMattersEntryTooltipView", 
    "BattleMattersEntryTooltipViewModel", 
    "ExtendedItemBonusUIPacker", 
    "IBattleMattersController", 
    "IItemsCache", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "battleMattersSortKey", 
    "bonusesSortKey", 
    "dependency", 
    "getDefaultBonusPacker"
  ]
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntitlementsBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_ITEMS_TO_SKIP", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntitlementsBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntitlementsBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BattleMattersEntryTooltipView__battleMattersController", 
    "_BattleMattersEntryTooltipView__getBonusBacker", 
    "_BattleMattersEntryTooltipView__itemsCache", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipView._BattleMattersEntryTooltipView__getBonusBacker

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipView"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_initialize", 
    "getCondition", 
    "getCurrentProgress", 
    "getCurrentQuest", 
    "getEndDate", 
    "getHasToken", 
    "getIsPaused", 
    "getMaxProgress", 
    "getQuestsCount", 
    "getRewards", 
    "getRewardsType", 
    "getTitle", 
    "setCondition", 
    "setCurrentProgress", 
    "setCurrentQuest", 
    "setEndDate", 
    "setHasToken", 
    "setIsPaused", 
    "setMaxProgress", 
    "setQuestsCount", 
    "setRewards", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getHasToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getIsPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getMaxProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setCondition

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setCurrentQuest

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setEndDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setHasToken

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setIsPaused

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setMaxProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setQuestsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/tooltips/battle_matters_entry_tooltip_view_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ExtendedItemBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
  ]
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ExtendedItemBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ExtendedItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ExtendedItemBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ExtendedItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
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
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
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
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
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
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questsData", 
      "clientCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache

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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl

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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings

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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings", 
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

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.battleMattersSortKey

- Kind: function
- Signature: (rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewardType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.bonusesSortKey

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.getDefaultBonusPacker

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
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1506, 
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

- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntitlementsBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntitlementsBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntitlementsBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getCondition (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getCurrentQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getEndDate (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getHasToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getIsPaused (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getMaxProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getQuestsCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setCondition (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setCurrentQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setEndDate (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setHasToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setIsPaused (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setMaxProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setQuestsCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipView._BattleMattersEntryTooltipView__getBonusBacker (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipView — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.BattleMattersEntryTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ExtendedItemBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ExtendedItemBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ExtendedItemBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ExtendedItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ExtendedItemBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.ItemBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_entry_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:27Z | runtime_introspection | Read-only REPL inventory: 104 symbols and 103 relationships.
