# gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view runtime API

- Module: gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:38Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BaseProgressionLevelTooltipView", 
    "BonusModel", 
    "BonusValueModel", 
    "CfgProgressionLevelTooltipView", 
    "CmpProgressionLevelTooltipView", 
    "ModificationType", 
    "PostProgressionLevelTooltipViewModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "typing"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BaseProgressionLevelTooltipView__fillModifiers", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsUnlocked", 
    "_getModificationType", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView._BaseProgressionLevelTooltipView__fillModifiers

- Kind: method
- Signature: (self, vehicle, modifiers, modification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "modifiers", 
      "modification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/level_tooltip_view.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView._getIsUnlocked

- Kind: method
- Signature: (self, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "step"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/level_tooltip_view.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView._getModificationType

- Kind: method
- Signature: (self, postProgression, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "postProgression", 
      "step"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/level_tooltip_view.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView._onLoading

- Kind: method
- Signature: (self, vehicle, stepID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "stepID"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/level_tooltip_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView"
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getLocaleName", 
    "getValues", 
    "getValuesType", 
    "setLocaleName", 
    "setValues"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.getLocaleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.getValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.getValuesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.setLocaleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.setValues

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "MUL_VALUE", 
    "_initialize", 
    "getIsDebuff", 
    "getValue", 
    "getValueKey", 
    "getValueType", 
    "setIsDebuff", 
    "setValue", 
    "setValueKey", 
    "setValueType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.getIsDebuff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.getValueKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.getValueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.setIsDebuff

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.setValueKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.setValueType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView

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
    "_getIsUnlocked", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView._getIsUnlocked

- Kind: method
- Signature: (self, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "step"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/level_tooltip_view.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView"
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView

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
    "_getModificationType"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView._getModificationType

- Kind: method
- Signature: (self, postProgression, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "postProgression", 
      "step"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/level_tooltip_view.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ModificationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FEATURE", 
    "NONE", 
    "PAIRMODIFICATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIsUnlocked", 
    "getLevel", 
    "getModifierType", 
    "getNameRes", 
    "getType", 
    "modifier", 
    "setIsUnlocked", 
    "setLevel", 
    "setNameRes", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/post_progression_level_tooltip_view_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getIsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/post_progression_level_tooltip_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/post_progression_level_tooltip_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getModifierType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/post_progression_level_tooltip_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getNameRes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/post_progression_level_tooltip_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/post_progression_level_tooltip_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.modifier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel"
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.setIsUnlocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/post_progression_level_tooltip_view_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/post_progression_level_tooltip_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.setNameRes

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/post_progression_level_tooltip_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/post_progression_level_tooltip_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl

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

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings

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

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings", 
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

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView._BaseProgressionLevelTooltipView__fillModifiers (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView._getIsUnlocked (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView._getModificationType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.getLocaleName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.getValues (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.getValuesType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.setLocaleName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.setValues (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.getIsDebuff (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.getValue (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.getValueKey (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.getValueType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.setIsDebuff (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.setValue (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.setValueKey (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.setValueType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView._getIsUnlocked (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView — INHERITS → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView._getModificationType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView — INHERITS → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ModificationType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getIsUnlocked (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getModifierType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getNameRes (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.setIsUnlocked (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.setNameRes (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.setType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.modifier (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:38Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 66 relationships.
