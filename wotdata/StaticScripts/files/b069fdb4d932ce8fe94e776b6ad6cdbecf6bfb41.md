# Static script analysis

- Source: scripts/client/comp7/gui/impl/gen/view_models/views/lobby/rewards_selection_screen_model.py
- Source type: loose
- Package: 
- SHA-1: b8996e22cee1ba30698c7c9a9b3c6adab45a63fd
- Status: **SOURCE_PARSED**
- Module: rewards_selection_screen_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- RewardsSelectionScreenModel — class (line 4)
  - Bases: SelectableRewardBaseModel
- RewardsSelectionScreenModel.__slots__ — assignment (line 5)
- RewardsSelectionScreenModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=1); Num(n=0)
- RewardsSelectionScreenModel._initialize — method (line 10)
  - Arguments: self

## Imports and inheritance

- rewards_selection_screen_model -> gui.impl.gen.view_models.views.lobby.common.selectable_reward_base_model (IMPORTS, line 2)
- rewards_selection_screen_model.RewardsSelectionScreenModel -> SelectableRewardBaseModel (INHERITS, line 4)

## Function and method calls

- RewardsSelectionScreenModel.__init__ -> super().__init__ (line 8)
- RewardsSelectionScreenModel.__init__ -> super (line 8)
- RewardsSelectionScreenModel._initialize -> super()._initialize (line 11)
- RewardsSelectionScreenModel._initialize -> super (line 11)

## Attribute access

- super().__init__ [LOAD] (line 8)
- super()._initialize [LOAD] (line 11)

## Control flow and exception handling


## Name references

- super in RewardsSelectionScreenModel.__init__ (line 8)
- RewardsSelectionScreenModel in RewardsSelectionScreenModel.__init__ (line 8)
- self in RewardsSelectionScreenModel.__init__ (line 8)
- properties in RewardsSelectionScreenModel.__init__ (line 8)
- commands in RewardsSelectionScreenModel.__init__ (line 8)
- super in RewardsSelectionScreenModel._initialize (line 11)
- RewardsSelectionScreenModel in RewardsSelectionScreenModel._initialize (line 11)
- self in RewardsSelectionScreenModel._initialize (line 11)
