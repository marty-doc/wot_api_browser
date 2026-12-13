# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/bonuses/compensation_bonus_model.pyc
- Source type: loose
- Package: 
- SHA-1: a579de2cb5ef1a31817616cd33d4998c62ebe603
- Status: **BYTECODE_DECOMPILED**
- Module: compensation_bonus_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- CompensationBonusModel — class (line 4)
  - Bases: BonusModel
- CompensationBonusModel.__slots__ — assignment (line 5)
- CompensationBonusModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=9); Num(n=0)
- CompensationBonusModel.compensatedItem — property (line 10)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- CompensationBonusModel.getCompensatedItemType — staticmethod (line 14)
  - Decorators: Name(id='staticmethod', ctx=Load())
- CompensationBonusModel._initialize — method (line 18)
  - Arguments: self

## Imports and inheritance

- compensation_bonus_model -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model (IMPORTS, line 2)
- compensation_bonus_model.CompensationBonusModel -> BonusModel (INHERITS, line 4)

## Function and method calls

- CompensationBonusModel.__init__ -> super().__init__ (line 8)
- CompensationBonusModel.__init__ -> super (line 8)
- CompensationBonusModel.compensatedItem -> self._getViewModel (line 12)
- CompensationBonusModel._initialize -> super()._initialize (line 19)
- CompensationBonusModel._initialize -> super (line 19)
- CompensationBonusModel._initialize -> self._addViewModelProperty (line 20)
- CompensationBonusModel._initialize -> BonusModel (line 20)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getViewModel [LOAD] (line 12)
- super()._initialize [LOAD] (line 19)
- self._addViewModelProperty [LOAD] (line 20)

## Control flow and exception handling

- RETURN in CompensationBonusModel.compensatedItem (line 12)
- RETURN in CompensationBonusModel.getCompensatedItemType (line 16)

## Name references

- super in CompensationBonusModel.__init__ (line 8)
- CompensationBonusModel in CompensationBonusModel.__init__ (line 8)
- self in CompensationBonusModel.__init__ (line 8)
- properties in CompensationBonusModel.__init__ (line 8)
- commands in CompensationBonusModel.__init__ (line 8)
- self in CompensationBonusModel.compensatedItem (line 12)
- BonusModel in CompensationBonusModel.getCompensatedItemType (line 16)
- super in CompensationBonusModel._initialize (line 19)
- CompensationBonusModel in CompensationBonusModel._initialize (line 19)
- self in CompensationBonusModel._initialize (line 19)
- self in CompensationBonusModel._initialize (line 20)
- BonusModel in CompensationBonusModel._initialize (line 20)
