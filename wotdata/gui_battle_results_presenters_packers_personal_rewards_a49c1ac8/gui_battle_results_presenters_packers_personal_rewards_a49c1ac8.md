# gui.battle_results.presenters.packers.personal_rewards runtime API

- Module: gui.battle_results.presenters.packers.personal_rewards
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:44:01Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.packers.personal_rewards

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "attribute_count": 6, 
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
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker"
}

### gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker.updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker"
}

### gui.battle_results.presenters.packers.personal_rewards.PersonalRewards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.PersonalRewards"
}

### gui.battle_results.presenters.packers.personal_rewards.PersonalRewards._getShownRewards

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.PersonalRewards"
}

### gui.battle_results.presenters.packers.personal_rewards.PersonalRewards._hasFines

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.PersonalRewards"
}

### gui.battle_results.presenters.packers.personal_rewards.PersonalRewards.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.PersonalRewards"
}

### gui.battle_results.presenters.packers.personal_rewards.RewardItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.RewardItemModel"
}

### gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.RewardItemModel"
}

### gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.RewardItemModel"
}

### gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.RewardItemModel"
}

### gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.RewardItemModel"
}

### gui.battle_results.presenters.packers.personal_rewards.hasAogasFine

- Kind: function
- Signature: (battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-12T22:44:01Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 14 relationships.
