# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/bunks_confirm_discount_tooltip_view_model.pyc
- Source type: loose
- Package: 
- SHA-1: a3a5bb76f43ca01de765a7f996d8f465f910a4c4
- Status: **BYTECODE_DECOMPILED**
- Module: bunks_confirm_discount_tooltip_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BunksConfirmDiscountTooltipViewModel — class (line 4)
  - Bases: ViewModel
- BunksConfirmDiscountTooltipViewModel.__slots__ — assignment (line 5)
- BunksConfirmDiscountTooltipViewModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=4); Num(n=0)
- BunksConfirmDiscountTooltipViewModel.getBunksCount — method (line 10)
  - Arguments: self
- BunksConfirmDiscountTooltipViewModel.setBunksCount — method (line 13)
  - Arguments: self; value
- BunksConfirmDiscountTooltipViewModel.getOldCost — method (line 16)
  - Arguments: self
- BunksConfirmDiscountTooltipViewModel.setOldCost — method (line 19)
  - Arguments: self; value
- BunksConfirmDiscountTooltipViewModel.getNewCost — method (line 22)
  - Arguments: self
- BunksConfirmDiscountTooltipViewModel.setNewCost — method (line 25)
  - Arguments: self; value
- BunksConfirmDiscountTooltipViewModel.getIsEnough — method (line 28)
  - Arguments: self
- BunksConfirmDiscountTooltipViewModel.setIsEnough — method (line 31)
  - Arguments: self; value
- BunksConfirmDiscountTooltipViewModel._initialize — method (line 34)
  - Arguments: self

## Imports and inheritance

- bunks_confirm_discount_tooltip_view_model -> frameworks.wulf (IMPORTS, line 2)
- bunks_confirm_discount_tooltip_view_model.BunksConfirmDiscountTooltipViewModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- BunksConfirmDiscountTooltipViewModel.__init__ -> super().__init__ (line 8)
- BunksConfirmDiscountTooltipViewModel.__init__ -> super (line 8)
- BunksConfirmDiscountTooltipViewModel.getBunksCount -> self._getNumber (line 11)
- BunksConfirmDiscountTooltipViewModel.setBunksCount -> self._setNumber (line 14)
- BunksConfirmDiscountTooltipViewModel.getOldCost -> self._getNumber (line 17)
- BunksConfirmDiscountTooltipViewModel.setOldCost -> self._setNumber (line 20)
- BunksConfirmDiscountTooltipViewModel.getNewCost -> self._getNumber (line 23)
- BunksConfirmDiscountTooltipViewModel.setNewCost -> self._setNumber (line 26)
- BunksConfirmDiscountTooltipViewModel.getIsEnough -> self._getBool (line 29)
- BunksConfirmDiscountTooltipViewModel.setIsEnough -> self._setBool (line 32)
- BunksConfirmDiscountTooltipViewModel._initialize -> super()._initialize (line 35)
- BunksConfirmDiscountTooltipViewModel._initialize -> super (line 35)
- BunksConfirmDiscountTooltipViewModel._initialize -> self._addNumberProperty (line 36)
- BunksConfirmDiscountTooltipViewModel._initialize -> self._addNumberProperty (line 37)
- BunksConfirmDiscountTooltipViewModel._initialize -> self._addNumberProperty (line 38)
- BunksConfirmDiscountTooltipViewModel._initialize -> self._addBoolProperty (line 39)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getNumber [LOAD] (line 11)
- self._setNumber [LOAD] (line 14)
- self._getNumber [LOAD] (line 17)
- self._setNumber [LOAD] (line 20)
- self._getNumber [LOAD] (line 23)
- self._setNumber [LOAD] (line 26)
- self._getBool [LOAD] (line 29)
- self._setBool [LOAD] (line 32)
- super()._initialize [LOAD] (line 35)
- self._addNumberProperty [LOAD] (line 36)
- self._addNumberProperty [LOAD] (line 37)
- self._addNumberProperty [LOAD] (line 38)
- self._addBoolProperty [LOAD] (line 39)

## Control flow and exception handling

- RETURN in BunksConfirmDiscountTooltipViewModel.getBunksCount (line 11)
- RETURN in BunksConfirmDiscountTooltipViewModel.getOldCost (line 17)
- RETURN in BunksConfirmDiscountTooltipViewModel.getNewCost (line 23)
- RETURN in BunksConfirmDiscountTooltipViewModel.getIsEnough (line 29)

## Name references

- super in BunksConfirmDiscountTooltipViewModel.__init__ (line 8)
- BunksConfirmDiscountTooltipViewModel in BunksConfirmDiscountTooltipViewModel.__init__ (line 8)
- self in BunksConfirmDiscountTooltipViewModel.__init__ (line 8)
- properties in BunksConfirmDiscountTooltipViewModel.__init__ (line 8)
- commands in BunksConfirmDiscountTooltipViewModel.__init__ (line 8)
- self in BunksConfirmDiscountTooltipViewModel.getBunksCount (line 11)
- self in BunksConfirmDiscountTooltipViewModel.setBunksCount (line 14)
- value in BunksConfirmDiscountTooltipViewModel.setBunksCount (line 14)
- self in BunksConfirmDiscountTooltipViewModel.getOldCost (line 17)
- self in BunksConfirmDiscountTooltipViewModel.setOldCost (line 20)
- value in BunksConfirmDiscountTooltipViewModel.setOldCost (line 20)
- self in BunksConfirmDiscountTooltipViewModel.getNewCost (line 23)
- self in BunksConfirmDiscountTooltipViewModel.setNewCost (line 26)
- value in BunksConfirmDiscountTooltipViewModel.setNewCost (line 26)
- self in BunksConfirmDiscountTooltipViewModel.getIsEnough (line 29)
- self in BunksConfirmDiscountTooltipViewModel.setIsEnough (line 32)
- value in BunksConfirmDiscountTooltipViewModel.setIsEnough (line 32)
- super in BunksConfirmDiscountTooltipViewModel._initialize (line 35)
- BunksConfirmDiscountTooltipViewModel in BunksConfirmDiscountTooltipViewModel._initialize (line 35)
- self in BunksConfirmDiscountTooltipViewModel._initialize (line 35)
- self in BunksConfirmDiscountTooltipViewModel._initialize (line 36)
- self in BunksConfirmDiscountTooltipViewModel._initialize (line 37)
- self in BunksConfirmDiscountTooltipViewModel._initialize (line 38)
- self in BunksConfirmDiscountTooltipViewModel._initialize (line 39)
- False in BunksConfirmDiscountTooltipViewModel._initialize (line 39)
