# gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view runtime API

- Module: gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:40Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BaseFeatureTooltipView", 
    "R", 
    "SetupFeatureType", 
    "SetupTooltipView", 
    "SetupTooltipViewModel", 
    "absolute_import"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView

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

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView._onLoading

- Kind: method
- Signature: (self, step, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "step"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/base_feature_tooltip_view.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView"
}

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupFeatureType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "OPTDEVBOOSTERSSWITCH", 
    "SHELLSCONSUMABLESSWITCH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView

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
    "gui.impl.lobby.veh_post_progression.tooltips.base_feature_tooltip_view.BaseFeatureTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView._onLoading

- Kind: method
- Signature: (self, step, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "step"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/veh_post_progression/tooltips/setup_tooltip_view.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView"
}

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIconName", 
    "getIsLevelShown", 
    "getType", 
    "setIconName", 
    "setIsLevelShown", 
    "setType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.tooltip.feature_tooltip_view_model.FeatureTooltipViewModel"
  ]
}

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/setup_tooltip_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/setup_tooltip_view_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.getIsLevelShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/setup_tooltip_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/setup_tooltip_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.setIconName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/setup_tooltip_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.setIsLevelShown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/setup_tooltip_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/setup_tooltip_view_model.py", 
    "first_line": 39, 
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

- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupFeatureType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.getIconName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.getIsLevelShown (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.getType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.setIconName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.setIsLevelShown (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.setType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.post_progression.tooltip.feature_tooltip_view_model.FeatureTooltipViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView — INHERITS → gui.impl.lobby.veh_post_progression.tooltips.base_feature_tooltip_view.BaseFeatureTooltipView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:40Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
