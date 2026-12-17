# gui.battle_results.presenters.packers.personal_rewards runtime API

- Module: gui.battle_results.presenters.packers.personal_rewards
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:20Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.packers.personal_rewards

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "IBattleResultsPacker", 
    "PersonalRewards", 
    "RewardItemModel", 
    "hasAogasFine"
  ]
}

### gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "packModel", 
    "updateModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/interfaces.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker.updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "ctx", 
      "isFullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/interfaces.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_rewards.PersonalRewards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_AVAILABLE_REWARDS", 
    "_ITEM_MODEL_CLS", 
    "_REWARDS_TO_CONDITION_MAP", 
    "_REWARD_GETTERS", 
    "_getAllRewardValues", 
    "_getShownRewards", 
    "_hasFines", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

### gui.battle_results.presenters.packers.personal_rewards.PersonalRewards._getAllRewardValues

- Kind: method
- Signature: (cls, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.PersonalRewards", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/personal_rewards.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_rewards.PersonalRewards._getShownRewards

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.PersonalRewards", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/personal_rewards.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_rewards.PersonalRewards._hasFines

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.PersonalRewards", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/personal_rewards.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_rewards.PersonalRewards.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.PersonalRewards", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/personal_rewards.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.personal_rewards.RewardItemModel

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

### gui.battle_results.presenters.packers.personal_rewards.RewardItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.RewardItemModel", 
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

### gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.RewardItemModel", 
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

### gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.RewardItemModel", 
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

### gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.RewardItemModel", 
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

### gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.RewardItemModel", 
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

### gui.battle_results.presenters.packers.personal_rewards.hasAogasFine

- Kind: function
- Signature: (battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/economics.py", 
    "first_line": 129, 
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

- gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker.updateModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.personal_rewards.PersonalRewards — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_rewards.PersonalRewards._getAllRewardValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.PersonalRewards — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_rewards.PersonalRewards._getShownRewards (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.PersonalRewards — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_rewards.PersonalRewards._hasFines (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.PersonalRewards — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_rewards.PersonalRewards.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.PersonalRewards — INHERITS → gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.personal_rewards.RewardItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_rewards.RewardItemModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.RewardItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.getType (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.RewardItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.getValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.RewardItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.setType (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.RewardItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.setValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.RewardItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:20Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 14 relationships.
