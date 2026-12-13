# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_sack_random_reward_tooltip_model.pyc
- Source type: loose
- Package: 
- SHA-1: ed89c0f17094b600ba685c9c558389b80a5cda57
- Status: **BYTECODE_DECOMPILED**
- Module: ho_sack_random_reward_tooltip_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- HoSackRandomRewardTooltipModel — class (line 4)
  - Bases: ViewModel
- HoSackRandomRewardTooltipModel.__slots__ — assignment (line 5)
- HoSackRandomRewardTooltipModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=1); Num(n=0)
- HoSackRandomRewardTooltipModel.getResourceType — method (line 10)
  - Arguments: self
- HoSackRandomRewardTooltipModel.setResourceType — method (line 13)
  - Arguments: self; value
- HoSackRandomRewardTooltipModel._initialize — method (line 16)
  - Arguments: self

## Imports and inheritance

- ho_sack_random_reward_tooltip_model -> frameworks.wulf (IMPORTS, line 2)
- ho_sack_random_reward_tooltip_model.HoSackRandomRewardTooltipModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- HoSackRandomRewardTooltipModel.__init__ -> super().__init__ (line 8)
- HoSackRandomRewardTooltipModel.__init__ -> super (line 8)
- HoSackRandomRewardTooltipModel.getResourceType -> self._getString (line 11)
- HoSackRandomRewardTooltipModel.setResourceType -> self._setString (line 14)
- HoSackRandomRewardTooltipModel._initialize -> super()._initialize (line 17)
- HoSackRandomRewardTooltipModel._initialize -> super (line 17)
- HoSackRandomRewardTooltipModel._initialize -> self._addStringProperty (line 18)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- super()._initialize [LOAD] (line 17)
- self._addStringProperty [LOAD] (line 18)

## Control flow and exception handling

- RETURN in HoSackRandomRewardTooltipModel.getResourceType (line 11)

## Name references

- super in HoSackRandomRewardTooltipModel.__init__ (line 8)
- HoSackRandomRewardTooltipModel in HoSackRandomRewardTooltipModel.__init__ (line 8)
- self in HoSackRandomRewardTooltipModel.__init__ (line 8)
- properties in HoSackRandomRewardTooltipModel.__init__ (line 8)
- commands in HoSackRandomRewardTooltipModel.__init__ (line 8)
- self in HoSackRandomRewardTooltipModel.getResourceType (line 11)
- self in HoSackRandomRewardTooltipModel.setResourceType (line 14)
- value in HoSackRandomRewardTooltipModel.setResourceType (line 14)
- super in HoSackRandomRewardTooltipModel._initialize (line 17)
- HoSackRandomRewardTooltipModel in HoSackRandomRewardTooltipModel._initialize (line 17)
- self in HoSackRandomRewardTooltipModel._initialize (line 17)
- self in HoSackRandomRewardTooltipModel._initialize (line 18)
