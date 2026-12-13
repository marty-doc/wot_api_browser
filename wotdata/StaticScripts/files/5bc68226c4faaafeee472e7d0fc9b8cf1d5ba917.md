# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_reward_item_model.py
- Source type: loose
- Package: 
- SHA-1: 682bdf545d9784f29cb481e60353e5347f58ceb3
- Status: **SOURCE_PARSED**
- Module: random_reward_item_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- RandomRewardTypes — class (line 5)
  - Bases: Enum
- RandomRewardTypes.CREDITS — assignment (line 6)
- RandomRewardTypes.GOLD — assignment (line 7)
- RandomRewardTypes.CRYSTALS — assignment (line 8)
- RandomRewardTypes.XP — assignment (line 9)
- RandomRewardItemModel — class (line 12)
  - Bases: RewardItemModel
- RandomRewardItemModel.__slots__ — assignment (line 13)
- RandomRewardItemModel.__init__ — method (line 15)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- RandomRewardItemModel._initialize — method (line 18)
  - Arguments: self

## Imports and inheritance

- random_reward_item_model -> enum (IMPORTS, line 2)
- random_reward_item_model -> gui.impl.gen.view_models.views.lobby.battle_results.reward_item_model (IMPORTS, line 3)
- random_reward_item_model.RandomRewardTypes -> Enum (INHERITS, line 5)
- random_reward_item_model.RandomRewardItemModel -> RewardItemModel (INHERITS, line 12)

## Function and method calls

- RandomRewardItemModel.__init__ -> super().__init__ (line 16)
- RandomRewardItemModel.__init__ -> super (line 16)
- RandomRewardItemModel._initialize -> super()._initialize (line 19)
- RandomRewardItemModel._initialize -> super (line 19)

## Attribute access

- super().__init__ [LOAD] (line 16)
- super()._initialize [LOAD] (line 19)

## Control flow and exception handling


## Name references

- super in RandomRewardItemModel.__init__ (line 16)
- RandomRewardItemModel in RandomRewardItemModel.__init__ (line 16)
- self in RandomRewardItemModel.__init__ (line 16)
- properties in RandomRewardItemModel.__init__ (line 16)
- commands in RandomRewardItemModel.__init__ (line 16)
- super in RandomRewardItemModel._initialize (line 19)
- RandomRewardItemModel in RandomRewardItemModel._initialize (line 19)
- self in RandomRewardItemModel._initialize (line 19)
