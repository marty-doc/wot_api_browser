# comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model runtime API

- Module: comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:55:45Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "RewardsSelectionScreenModel", 
    "SelectableRewardBaseModel"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.RewardsSelectionScreenModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_initialize"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.selectable_reward_base_model.SelectableRewardBaseModel"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.RewardsSelectionScreenModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.RewardsSelectionScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_selection_screen_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getSelectableRewardModelType", 
    "selectableRewardModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/selectable_reward_base_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel.getSelectableRewardModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/selectable_reward_base_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel.selectableRewardModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.RewardsSelectionScreenModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.RewardsSelectionScreenModel._initialize (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.RewardsSelectionScreenModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.selectable_reward_base_model.SelectableRewardBaseModel (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel._initialize (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel.getSelectableRewardModelType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel — DECLARES_PROPERTY → comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel.selectableRewardModel (Runtime property descriptor)
- comp7.gui.impl.gen.view_models.views.lobby.rewards_selection_screen_model.SelectableRewardBaseModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:55:45Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
