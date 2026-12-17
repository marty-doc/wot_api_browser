# last_stand.gui.impl.lobby.tooltips.difficulty_tooltip runtime API

- Module: last_stand.gui.impl.lobby.tooltips.difficulty_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:01Z
- Symbols: 110
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "BonusItemViewModel", 
    "DEFAULT_DIFFICULTY_MODIFIER", 
    "DifficultyTooltipView", 
    "DifficultyTooltipViewModel", 
    "DifficultyWaveRewardsModel", 
    "ILSController", 
    "ILSDifficultyMissionsController", 
    "LSBonusesAwardsComposer", 
    "R", 
    "StateEnum", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "getBonusPriority", 
    "getImgName", 
    "getLSMetaAwardFormatter"
  ]
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.AWARDS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getLabel", 
    "getName", 
    "getOverlayType", 
    "getTooltipContentId", 
    "getTooltipId", 
    "getUserName", 
    "getValue", 
    "setIcon", 
    "setLabel", 
    "setName", 
    "setOverlayType", 
    "setTooltipContentId", 
    "setTooltipId", 
    "setUserName", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.getTooltipContentId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.setTooltipContentId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DEFAULT_DIFFICULTY_MODIFIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_DifficultyTooltipView__completedMissions", 
    "_DifficultyTooltipView__difficulty", 
    "_DifficultyTooltipView__isHangar", 
    "_DifficultyTooltipView__isLocked", 
    "_DifficultyTooltipView__state", 
    "_MAX_BONUSES_IN_VIEW", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "lsMissionsCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/tooltips/difficulty_tooltip.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipView"
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getIsHangar", 
    "getMaxCompletedMissions", 
    "getModifier", 
    "getRewardsByWave", 
    "getRewardsByWaveType", 
    "setIsHangar", 
    "setMaxCompletedMissions", 
    "setModifier", 
    "setRewardsByWave"
  ], 
  "bases": [
    "last_stand.gui.impl.gen.view_models.views.lobby.widgets.difficulty_item_model.DifficultyItemModel"
  ]
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_tooltip_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel.getIsHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_tooltip_view_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel.getMaxCompletedMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_tooltip_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel.getModifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_tooltip_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel.getRewardsByWave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_tooltip_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel.getRewardsByWaveType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_tooltip_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel.setIsHangar

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_tooltip_view_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel.setMaxCompletedMissions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_tooltip_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel.setModifier

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_tooltip_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel.setRewardsByWave

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_tooltip_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getIndex", 
    "getIsReceived", 
    "getRewards", 
    "getRewardsType", 
    "setId", 
    "setIndex", 
    "setIsReceived", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_wave_rewards_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_wave_rewards_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel.getIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_wave_rewards_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel.getIsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_wave_rewards_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_wave_rewards_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_wave_rewards_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_wave_rewards_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel.setIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_wave_rewards_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel.setIsReceived

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_wave_rewards_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/difficulty_wave_rewards_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController"
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "addArenaIDToCache", 
    "getAggregatedMissionRewards", 
    "getCompletedMissionsIndexByDifficulty", 
    "getIndexes", 
    "getMission", 
    "getMissionByIndex", 
    "getMissionIDByIndex", 
    "getMissionsCount", 
    "isArenaIDInCache", 
    "isEnabled", 
    "isProgressCompleted", 
    "missionsSorted", 
    "onDifficultyMissionsStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.addArenaIDToCache

- Kind: method
- Signature: (self, arenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.getAggregatedMissionRewards

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "difficulty"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "difficulty"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.getIndexes

- Kind: method
- Signature: (self, missionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.getMission

- Kind: method
- Signature: (self, missionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.getMissionByIndex

- Kind: method
- Signature: (self, difficulty, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "difficulty", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.getMissionIDByIndex

- Kind: method
- Signature: (self, difficulty, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "difficulty", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.getMissionsCount

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "difficulty"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.isArenaIDInCache

- Kind: method
- Signature: (self, arenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.isProgressCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.missionsSorted

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "difficulty"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.LSBonusesAwardsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_packBonus", 
    "_packMergedBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer"
  ]
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.LSBonusesAwardsComposer._packBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.LSBonusesAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.LSBonusesAwardsComposer._packMergedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.LSBonusesAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mergedBonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.StateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT", 
    "SELECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl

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

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings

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

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings", 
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

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.getBonusPriority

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
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_artefacts_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.getImgName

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
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.getLSMetaAwardFormatter

- Kind: function
- Signature: (isAwardsScreen=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isAwardsScreen"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 434, 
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

- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.getIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.getName (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.getOverlayType (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.getTooltipContentId (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.getTooltipId (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.getValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.setIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.setLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.setName (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.setOverlayType (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.setTooltipContentId (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.setTooltipId (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.setUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel.setValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.BonusItemViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel.getIsHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel.getMaxCompletedMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel.getModifier (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel.getRewardsByWave (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel.getRewardsByWaveType (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel.setIsHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel.setMaxCompletedMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel.setModifier (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel.setRewardsByWave (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipViewModel — INHERITS → last_stand.gui.impl.gen.view_models.views.lobby.widgets.difficulty_item_model.DifficultyItemModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel.getId (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel.getIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel.getIsReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel.getRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel.getRewardsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel.setId (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel.setIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel.setIsReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel.setRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.DifficultyWaveRewardsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.addArenaIDToCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.getAggregatedMissionRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.getIndexes (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.getMission (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.getMissionByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.getMissionIDByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.getMissionsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.isArenaIDInCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController.missionsSorted (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ILSDifficultyMissionsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.LSBonusesAwardsComposer — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.LSBonusesAwardsComposer._packBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.LSBonusesAwardsComposer — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.LSBonusesAwardsComposer._packMergedBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.LSBonusesAwardsComposer — INHERITS → gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.StateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.difficulty_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:01Z | runtime_introspection | Read-only REPL inventory: 110 symbols and 108 relationships.
