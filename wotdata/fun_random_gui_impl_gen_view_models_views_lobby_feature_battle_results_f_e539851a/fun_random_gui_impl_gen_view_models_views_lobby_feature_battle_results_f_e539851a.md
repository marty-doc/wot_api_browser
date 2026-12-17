# fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model runtime API

- Module: fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:39Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Enum", 
    "FunRandomRewardItemModel", 
    "FunRewardTypes", 
    "RewardItemModel"
  ]
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.FunRandomRewardItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_initialize"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.reward_item_model.RewardItemModel"
  ]
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.FunRandomRewardItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.FunRandomRewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_reward_item_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.FunRewardTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTALS", 
    "FREE_XP", 
    "GOLD", 
    "TANKMEN_XP", 
    "XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getType", 
    "getValue", 
    "setType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/reward_item_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/reward_item_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/reward_item_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/reward_item_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/reward_item_model.py", 
    "first_line": 42, 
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

- fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.Enum — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.Enum._convert (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.FunRandomRewardItemModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.FunRandomRewardItemModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.FunRandomRewardItemModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_results.reward_item_model.RewardItemModel (Runtime class __bases__)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.FunRewardTypes — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel.getType (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel.getValue (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel.setType (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel — DECLARES_METHOD → fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel.setValue (Runtime class dictionary)
- fun_random.gui.impl.gen.view_models.views.lobby.feature.battle_results.fun_random_reward_item_model.RewardItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:39Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
