# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/tooltips/rewards_slot_tooltip_model.pyc
- Source type: loose
- Package: 
- SHA-1: 12e69aba38b25296f90e3767b68fba9b9ca8c213
- Status: **BYTECODE_DECOMPILED**
- Module: rewards_slot_tooltip_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- RewardsSlotTooltipModel — class (line 4)
  - Bases: IconBonusModel
- RewardsSlotTooltipModel.__slots__ — assignment (line 5)
- RewardsSlotTooltipModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=13); Num(n=0)
- RewardsSlotTooltipModel.getTitle — method (line 10)
  - Arguments: self
- RewardsSlotTooltipModel.setTitle — method (line 13)
  - Arguments: self; value
- RewardsSlotTooltipModel.getSubtitle — method (line 16)
  - Arguments: self
- RewardsSlotTooltipModel.setSubtitle — method (line 19)
  - Arguments: self; value
- RewardsSlotTooltipModel.getDescription — method (line 22)
  - Arguments: self
- RewardsSlotTooltipModel.setDescription — method (line 25)
  - Arguments: self; value
- RewardsSlotTooltipModel.getRarity — method (line 28)
  - Arguments: self
- RewardsSlotTooltipModel.setRarity — method (line 31)
  - Arguments: self; value
- RewardsSlotTooltipModel._initialize — method (line 34)
  - Arguments: self

## Imports and inheritance

- rewards_slot_tooltip_model -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model (IMPORTS, line 2)
- rewards_slot_tooltip_model.RewardsSlotTooltipModel -> IconBonusModel (INHERITS, line 4)

## Function and method calls

- RewardsSlotTooltipModel.__init__ -> super().__init__ (line 8)
- RewardsSlotTooltipModel.__init__ -> super (line 8)
- RewardsSlotTooltipModel.getTitle -> self._getString (line 11)
- RewardsSlotTooltipModel.setTitle -> self._setString (line 14)
- RewardsSlotTooltipModel.getSubtitle -> self._getString (line 17)
- RewardsSlotTooltipModel.setSubtitle -> self._setString (line 20)
- RewardsSlotTooltipModel.getDescription -> self._getString (line 23)
- RewardsSlotTooltipModel.setDescription -> self._setString (line 26)
- RewardsSlotTooltipModel.getRarity -> self._getString (line 29)
- RewardsSlotTooltipModel.setRarity -> self._setString (line 32)
- RewardsSlotTooltipModel._initialize -> super()._initialize (line 35)
- RewardsSlotTooltipModel._initialize -> super (line 35)
- RewardsSlotTooltipModel._initialize -> self._addStringProperty (line 36)
- RewardsSlotTooltipModel._initialize -> self._addStringProperty (line 37)
- RewardsSlotTooltipModel._initialize -> self._addStringProperty (line 38)
- RewardsSlotTooltipModel._initialize -> self._addStringProperty (line 39)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- self._getString [LOAD] (line 17)
- self._setString [LOAD] (line 20)
- self._getString [LOAD] (line 23)
- self._setString [LOAD] (line 26)
- self._getString [LOAD] (line 29)
- self._setString [LOAD] (line 32)
- super()._initialize [LOAD] (line 35)
- self._addStringProperty [LOAD] (line 36)
- self._addStringProperty [LOAD] (line 37)
- self._addStringProperty [LOAD] (line 38)
- self._addStringProperty [LOAD] (line 39)

## Control flow and exception handling

- RETURN in RewardsSlotTooltipModel.getTitle (line 11)
- RETURN in RewardsSlotTooltipModel.getSubtitle (line 17)
- RETURN in RewardsSlotTooltipModel.getDescription (line 23)
- RETURN in RewardsSlotTooltipModel.getRarity (line 29)

## Name references

- super in RewardsSlotTooltipModel.__init__ (line 8)
- RewardsSlotTooltipModel in RewardsSlotTooltipModel.__init__ (line 8)
- self in RewardsSlotTooltipModel.__init__ (line 8)
- properties in RewardsSlotTooltipModel.__init__ (line 8)
- commands in RewardsSlotTooltipModel.__init__ (line 8)
- self in RewardsSlotTooltipModel.getTitle (line 11)
- self in RewardsSlotTooltipModel.setTitle (line 14)
- value in RewardsSlotTooltipModel.setTitle (line 14)
- self in RewardsSlotTooltipModel.getSubtitle (line 17)
- self in RewardsSlotTooltipModel.setSubtitle (line 20)
- value in RewardsSlotTooltipModel.setSubtitle (line 20)
- self in RewardsSlotTooltipModel.getDescription (line 23)
- self in RewardsSlotTooltipModel.setDescription (line 26)
- value in RewardsSlotTooltipModel.setDescription (line 26)
- self in RewardsSlotTooltipModel.getRarity (line 29)
- self in RewardsSlotTooltipModel.setRarity (line 32)
- value in RewardsSlotTooltipModel.setRarity (line 32)
- super in RewardsSlotTooltipModel._initialize (line 35)
- RewardsSlotTooltipModel in RewardsSlotTooltipModel._initialize (line 35)
- self in RewardsSlotTooltipModel._initialize (line 35)
- self in RewardsSlotTooltipModel._initialize (line 36)
- self in RewardsSlotTooltipModel._initialize (line 37)
- self in RewardsSlotTooltipModel._initialize (line 38)
- self in RewardsSlotTooltipModel._initialize (line 39)
