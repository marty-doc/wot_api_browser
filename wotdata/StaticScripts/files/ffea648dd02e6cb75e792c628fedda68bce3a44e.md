# Static script analysis

- Source: scripts/client/one_time_gift/gui/impl/gen/view_models/views/lobby/branch_selection_view_model.pyc
- Source type: loose
- Package: 
- SHA-1: 0cd4e6c9312b35162133d69b2890ce9ea631e7f7
- Status: **BYTECODE_DECOMPILED**
- Module: branch_selection_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BranchSelectionViewModel — class (line 5)
  - Bases: ViewModel
- BranchSelectionViewModel.__slots__ — assignment (line 6)
- BranchSelectionViewModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=3); Num(n=3)
- BranchSelectionViewModel.getBranches — method (line 11)
  - Arguments: self
- BranchSelectionViewModel.setBranches — method (line 14)
  - Arguments: self; value
- BranchSelectionViewModel.getBranchesType — staticmethod (line 17)
  - Decorators: Name(id='staticmethod', ctx=Load())
- BranchSelectionViewModel.getSelectionStep — method (line 21)
  - Arguments: self
- BranchSelectionViewModel.setSelectionStep — method (line 24)
  - Arguments: self; value
- BranchSelectionViewModel.getMaxSelectionSteps — method (line 27)
  - Arguments: self
- BranchSelectionViewModel.setMaxSelectionSteps — method (line 30)
  - Arguments: self; value
- BranchSelectionViewModel._initialize — method (line 33)
  - Arguments: self

## Imports and inheritance

- branch_selection_view_model -> frameworks.wulf (IMPORTS, line 2)
- branch_selection_view_model -> one_time_gift.gui.impl.gen.view_models.views.lobby.nation_view_model (IMPORTS, line 3)
- branch_selection_view_model.BranchSelectionViewModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- BranchSelectionViewModel.__init__ -> super().__init__ (line 9)
- BranchSelectionViewModel.__init__ -> super (line 9)
- BranchSelectionViewModel.getBranches -> self._getArray (line 12)
- BranchSelectionViewModel.setBranches -> self._setArray (line 15)
- BranchSelectionViewModel.getSelectionStep -> self._getNumber (line 22)
- BranchSelectionViewModel.setSelectionStep -> self._setNumber (line 25)
- BranchSelectionViewModel.getMaxSelectionSteps -> self._getNumber (line 28)
- BranchSelectionViewModel.setMaxSelectionSteps -> self._setNumber (line 31)
- BranchSelectionViewModel._initialize -> super()._initialize (line 34)
- BranchSelectionViewModel._initialize -> super (line 34)
- BranchSelectionViewModel._initialize -> self._addArrayProperty (line 35)
- BranchSelectionViewModel._initialize -> Array (line 35)
- BranchSelectionViewModel._initialize -> self._addNumberProperty (line 36)
- BranchSelectionViewModel._initialize -> self._addNumberProperty (line 37)
- BranchSelectionViewModel._initialize -> self._addCommand (line 38)
- BranchSelectionViewModel._initialize -> self._addCommand (line 39)
- BranchSelectionViewModel._initialize -> self._addCommand (line 40)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getArray [LOAD] (line 12)
- self._setArray [LOAD] (line 15)
- self._getNumber [LOAD] (line 22)
- self._setNumber [LOAD] (line 25)
- self._getNumber [LOAD] (line 28)
- self._setNumber [LOAD] (line 31)
- super()._initialize [LOAD] (line 34)
- self._addArrayProperty [LOAD] (line 35)
- self._addNumberProperty [LOAD] (line 36)
- self._addNumberProperty [LOAD] (line 37)
- self.onConfirm [STORE] (line 38)
- self._addCommand [LOAD] (line 38)
- self.onClose [STORE] (line 39)
- self._addCommand [LOAD] (line 39)
- self.onShowInfo [STORE] (line 40)
- self._addCommand [LOAD] (line 40)

## Control flow and exception handling

- RETURN in BranchSelectionViewModel.getBranches (line 12)
- RETURN in BranchSelectionViewModel.getBranchesType (line 19)
- RETURN in BranchSelectionViewModel.getSelectionStep (line 22)
- RETURN in BranchSelectionViewModel.getMaxSelectionSteps (line 28)
- ATTRIBUTE_ASSIGNMENT in BranchSelectionViewModel._initialize (line 38)
- ATTRIBUTE_ASSIGNMENT in BranchSelectionViewModel._initialize (line 39)
- ATTRIBUTE_ASSIGNMENT in BranchSelectionViewModel._initialize (line 40)

## Name references

- super in BranchSelectionViewModel.__init__ (line 9)
- BranchSelectionViewModel in BranchSelectionViewModel.__init__ (line 9)
- self in BranchSelectionViewModel.__init__ (line 9)
- properties in BranchSelectionViewModel.__init__ (line 9)
- commands in BranchSelectionViewModel.__init__ (line 9)
- self in BranchSelectionViewModel.getBranches (line 12)
- self in BranchSelectionViewModel.setBranches (line 15)
- value in BranchSelectionViewModel.setBranches (line 15)
- NationViewModel in BranchSelectionViewModel.getBranchesType (line 19)
- self in BranchSelectionViewModel.getSelectionStep (line 22)
- self in BranchSelectionViewModel.setSelectionStep (line 25)
- value in BranchSelectionViewModel.setSelectionStep (line 25)
- self in BranchSelectionViewModel.getMaxSelectionSteps (line 28)
- self in BranchSelectionViewModel.setMaxSelectionSteps (line 31)
- value in BranchSelectionViewModel.setMaxSelectionSteps (line 31)
- super in BranchSelectionViewModel._initialize (line 34)
- BranchSelectionViewModel in BranchSelectionViewModel._initialize (line 34)
- self in BranchSelectionViewModel._initialize (line 34)
- self in BranchSelectionViewModel._initialize (line 35)
- Array in BranchSelectionViewModel._initialize (line 35)
- self in BranchSelectionViewModel._initialize (line 36)
- self in BranchSelectionViewModel._initialize (line 37)
- self in BranchSelectionViewModel._initialize (line 38)
- self in BranchSelectionViewModel._initialize (line 38)
- self in BranchSelectionViewModel._initialize (line 39)
- self in BranchSelectionViewModel._initialize (line 39)
- self in BranchSelectionViewModel._initialize (line 40)
- self in BranchSelectionViewModel._initialize (line 40)
