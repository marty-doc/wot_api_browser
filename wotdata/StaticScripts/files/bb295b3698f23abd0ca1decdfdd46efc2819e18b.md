# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/common/reward_item_model.pyc
- Source type: loose
- Package: 
- SHA-1: 097166be5740720753b1a7e8a79fa4a24b5859fe
- Status: **BYTECODE_DECOMPILED**
- Module: reward_item_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- RewardItemModel — class (line 4)
  - Bases: ItemBonusModel
- RewardItemModel.__slots__ — assignment (line 5)
- RewardItemModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=12); Num(n=0)
- RewardItemModel.getIcon — method (line 10)
  - Arguments: self
- RewardItemModel.setIcon — method (line 13)
  - Arguments: self; value
- RewardItemModel.getType — method (line 16)
  - Arguments: self
- RewardItemModel.setType — method (line 19)
  - Arguments: self; value
- RewardItemModel._initialize — method (line 22)
  - Arguments: self

## Imports and inheritance

- reward_item_model -> gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model (IMPORTS, line 2)
- reward_item_model.RewardItemModel -> ItemBonusModel (INHERITS, line 4)

## Function and method calls

- RewardItemModel.__init__ -> super().__init__ (line 8)
- RewardItemModel.__init__ -> super (line 8)
- RewardItemModel.getIcon -> self._getString (line 11)
- RewardItemModel.setIcon -> self._setString (line 14)
- RewardItemModel.getType -> self._getString (line 17)
- RewardItemModel.setType -> self._setString (line 20)
- RewardItemModel._initialize -> super()._initialize (line 23)
- RewardItemModel._initialize -> super (line 23)
- RewardItemModel._initialize -> self._addStringProperty (line 24)
- RewardItemModel._initialize -> self._addStringProperty (line 25)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- self._getString [LOAD] (line 17)
- self._setString [LOAD] (line 20)
- super()._initialize [LOAD] (line 23)
- self._addStringProperty [LOAD] (line 24)
- self._addStringProperty [LOAD] (line 25)

## Control flow and exception handling

- RETURN in RewardItemModel.getIcon (line 11)
- RETURN in RewardItemModel.getType (line 17)

## Name references

- super in RewardItemModel.__init__ (line 8)
- RewardItemModel in RewardItemModel.__init__ (line 8)
- self in RewardItemModel.__init__ (line 8)
- properties in RewardItemModel.__init__ (line 8)
- commands in RewardItemModel.__init__ (line 8)
- self in RewardItemModel.getIcon (line 11)
- self in RewardItemModel.setIcon (line 14)
- value in RewardItemModel.setIcon (line 14)
- self in RewardItemModel.getType (line 17)
- self in RewardItemModel.setType (line 20)
- value in RewardItemModel.setType (line 20)
- super in RewardItemModel._initialize (line 23)
- RewardItemModel in RewardItemModel._initialize (line 23)
- self in RewardItemModel._initialize (line 23)
- self in RewardItemModel._initialize (line 24)
- self in RewardItemModel._initialize (line 25)
