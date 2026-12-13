# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/enlarge_barracks_dialog_model.py
- Source type: loose
- Package: 
- SHA-1: d4a115c0f55d69ff0cd9680c68fadff8dfef84a1
- Status: **SOURCE_PARSED**
- Module: enlarge_barracks_dialog_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- EnlargeBarracksDialogModel — class (line 6)
  - Bases: DialogTemplateViewModel
- EnlargeBarracksDialogModel.__slots__ — assignment (line 7)
- EnlargeBarracksDialogModel.__init__ — method (line 9)
  - Arguments: self; properties; commands
  - Defaults: Num(n=10); Num(n=3)
- EnlargeBarracksDialogModel.stepper — property (line 12)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- EnlargeBarracksDialogModel.getStepperType — staticmethod (line 16)
  - Decorators: Name(id='staticmethod', ctx=Load())
- EnlargeBarracksDialogModel.currency — property (line 20)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- EnlargeBarracksDialogModel.getCurrencyType — staticmethod (line 24)
  - Decorators: Name(id='staticmethod', ctx=Load())
- EnlargeBarracksDialogModel.getFreeBunksCount — method (line 28)
  - Arguments: self
- EnlargeBarracksDialogModel.setFreeBunksCount — method (line 31)
  - Arguments: self; value
- EnlargeBarracksDialogModel.getAllBunksCount — method (line 34)
  - Arguments: self
- EnlargeBarracksDialogModel.setAllBunksCount — method (line 37)
  - Arguments: self; value
- EnlargeBarracksDialogModel._initialize — method (line 40)
  - Arguments: self

## Imports and inheritance

- enlarge_barracks_dialog_model -> gui.impl.gen.view_models.views.dialogs.dialog_template_view_model (IMPORTS, line 2)
- enlarge_barracks_dialog_model -> gui.impl.gen.view_models.views.dialogs.sub_views.currency_view_model (IMPORTS, line 3)
- enlarge_barracks_dialog_model -> gui.impl.gen.view_models.views.lobby.crew.dialogs.stepper_view_model (IMPORTS, line 4)
- enlarge_barracks_dialog_model.EnlargeBarracksDialogModel -> DialogTemplateViewModel (INHERITS, line 6)

## Function and method calls

- EnlargeBarracksDialogModel.__init__ -> super().__init__ (line 10)
- EnlargeBarracksDialogModel.__init__ -> super (line 10)
- EnlargeBarracksDialogModel.stepper -> self._getViewModel (line 14)
- EnlargeBarracksDialogModel.currency -> self._getViewModel (line 22)
- EnlargeBarracksDialogModel.getFreeBunksCount -> self._getNumber (line 29)
- EnlargeBarracksDialogModel.setFreeBunksCount -> self._setNumber (line 32)
- EnlargeBarracksDialogModel.getAllBunksCount -> self._getNumber (line 35)
- EnlargeBarracksDialogModel.setAllBunksCount -> self._setNumber (line 38)
- EnlargeBarracksDialogModel._initialize -> super()._initialize (line 41)
- EnlargeBarracksDialogModel._initialize -> super (line 41)
- EnlargeBarracksDialogModel._initialize -> self._addViewModelProperty (line 42)
- EnlargeBarracksDialogModel._initialize -> StepperViewModel (line 42)
- EnlargeBarracksDialogModel._initialize -> self._addViewModelProperty (line 43)
- EnlargeBarracksDialogModel._initialize -> CurrencyViewModel (line 43)
- EnlargeBarracksDialogModel._initialize -> self._addNumberProperty (line 44)
- EnlargeBarracksDialogModel._initialize -> self._addNumberProperty (line 45)
- EnlargeBarracksDialogModel._initialize -> self._addCommand (line 46)

## Attribute access

- super().__init__ [LOAD] (line 10)
- self._getViewModel [LOAD] (line 14)
- self._getViewModel [LOAD] (line 22)
- self._getNumber [LOAD] (line 29)
- self._setNumber [LOAD] (line 32)
- self._getNumber [LOAD] (line 35)
- self._setNumber [LOAD] (line 38)
- super()._initialize [LOAD] (line 41)
- self._addViewModelProperty [LOAD] (line 42)
- self._addViewModelProperty [LOAD] (line 43)
- self._addNumberProperty [LOAD] (line 44)
- self._addNumberProperty [LOAD] (line 45)
- self.onBunksCountChange [STORE] (line 46)
- self._addCommand [LOAD] (line 46)

## Control flow and exception handling

- RETURN in EnlargeBarracksDialogModel.stepper (line 14)
- RETURN in EnlargeBarracksDialogModel.getStepperType (line 18)
- RETURN in EnlargeBarracksDialogModel.currency (line 22)
- RETURN in EnlargeBarracksDialogModel.getCurrencyType (line 26)
- RETURN in EnlargeBarracksDialogModel.getFreeBunksCount (line 29)
- RETURN in EnlargeBarracksDialogModel.getAllBunksCount (line 35)
- ATTRIBUTE_ASSIGNMENT in EnlargeBarracksDialogModel._initialize (line 46)

## Name references

- super in EnlargeBarracksDialogModel.__init__ (line 10)
- EnlargeBarracksDialogModel in EnlargeBarracksDialogModel.__init__ (line 10)
- self in EnlargeBarracksDialogModel.__init__ (line 10)
- properties in EnlargeBarracksDialogModel.__init__ (line 10)
- commands in EnlargeBarracksDialogModel.__init__ (line 10)
- self in EnlargeBarracksDialogModel.stepper (line 14)
- StepperViewModel in EnlargeBarracksDialogModel.getStepperType (line 18)
- self in EnlargeBarracksDialogModel.currency (line 22)
- CurrencyViewModel in EnlargeBarracksDialogModel.getCurrencyType (line 26)
- self in EnlargeBarracksDialogModel.getFreeBunksCount (line 29)
- self in EnlargeBarracksDialogModel.setFreeBunksCount (line 32)
- value in EnlargeBarracksDialogModel.setFreeBunksCount (line 32)
- self in EnlargeBarracksDialogModel.getAllBunksCount (line 35)
- self in EnlargeBarracksDialogModel.setAllBunksCount (line 38)
- value in EnlargeBarracksDialogModel.setAllBunksCount (line 38)
- super in EnlargeBarracksDialogModel._initialize (line 41)
- EnlargeBarracksDialogModel in EnlargeBarracksDialogModel._initialize (line 41)
- self in EnlargeBarracksDialogModel._initialize (line 41)
- self in EnlargeBarracksDialogModel._initialize (line 42)
- StepperViewModel in EnlargeBarracksDialogModel._initialize (line 42)
- self in EnlargeBarracksDialogModel._initialize (line 43)
- CurrencyViewModel in EnlargeBarracksDialogModel._initialize (line 43)
- self in EnlargeBarracksDialogModel._initialize (line 44)
- self in EnlargeBarracksDialogModel._initialize (line 45)
- self in EnlargeBarracksDialogModel._initialize (line 46)
- self in EnlargeBarracksDialogModel._initialize (line 46)
