# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_base_focus_view_model.py
- Source type: loose
- Package: 
- SHA-1: 3e253c3cd4e2a8b77ac6e964b18de2969d2b4af5
- Status: **SOURCE_PARSED**
- Module: dialog_base_focus_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- DialogBaseFocusViewModel — class (line 4)
  - Bases: ViewModel
- DialogBaseFocusViewModel.__slots__ — assignment (line 5)
- DialogBaseFocusViewModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=1); Num(n=0)
- DialogBaseFocusViewModel.getFocusedIndex — method (line 10)
  - Arguments: self
- DialogBaseFocusViewModel.setFocusedIndex — method (line 13)
  - Arguments: self; value
- DialogBaseFocusViewModel._initialize — method (line 16)
  - Arguments: self

## Imports and inheritance

- dialog_base_focus_view_model -> frameworks.wulf (IMPORTS, line 2)
- dialog_base_focus_view_model.DialogBaseFocusViewModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- DialogBaseFocusViewModel.__init__ -> super().__init__ (line 8)
- DialogBaseFocusViewModel.__init__ -> super (line 8)
- DialogBaseFocusViewModel.getFocusedIndex -> self._getNumber (line 11)
- DialogBaseFocusViewModel.setFocusedIndex -> self._setNumber (line 14)
- DialogBaseFocusViewModel._initialize -> super()._initialize (line 17)
- DialogBaseFocusViewModel._initialize -> super (line 17)
- DialogBaseFocusViewModel._initialize -> self._addNumberProperty (line 18)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getNumber [LOAD] (line 11)
- self._setNumber [LOAD] (line 14)
- super()._initialize [LOAD] (line 17)
- self._addNumberProperty [LOAD] (line 18)

## Control flow and exception handling

- RETURN in DialogBaseFocusViewModel.getFocusedIndex (line 11)

## Name references

- super in DialogBaseFocusViewModel.__init__ (line 8)
- DialogBaseFocusViewModel in DialogBaseFocusViewModel.__init__ (line 8)
- self in DialogBaseFocusViewModel.__init__ (line 8)
- properties in DialogBaseFocusViewModel.__init__ (line 8)
- commands in DialogBaseFocusViewModel.__init__ (line 8)
- self in DialogBaseFocusViewModel.getFocusedIndex (line 11)
- self in DialogBaseFocusViewModel.setFocusedIndex (line 14)
- value in DialogBaseFocusViewModel.setFocusedIndex (line 14)
- super in DialogBaseFocusViewModel._initialize (line 17)
- DialogBaseFocusViewModel in DialogBaseFocusViewModel._initialize (line 17)
- self in DialogBaseFocusViewModel._initialize (line 17)
- self in DialogBaseFocusViewModel._initialize (line 18)
