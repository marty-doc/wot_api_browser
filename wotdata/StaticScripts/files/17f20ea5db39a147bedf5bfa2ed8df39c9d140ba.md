# Static script analysis

- Source: scripts/client/gui/impl/lobby/dialogs/full_screen_param_dialog_view.pyc
- Source type: loose
- Package: 
- SHA-1: d5f8b26e2d97243240a21d112d8753e4b4ae9f31
- Status: **BYTECODE_DECOMPILED**
- Module: full_screen_param_dialog_view

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _logger — assignment (line 7)
- FullScreenParamDialogView — class (line 9)
  - Bases: FullScreenDialogBaseView
- FullScreenParamDialogView.__slots__ — assignment (line 10)
- FullScreenParamDialogView.VIEW_MODEL — assignment (line 11)
- FullScreenParamDialogView.__init__ — method (line 13)
  - Arguments: self
- FullScreenParamDialogView.__init__.layoutID — assignment (line 14)
- FullScreenParamDialogView.__init__.settings — assignment (line 18)
- FullScreenParamDialogView.viewModel — property (line 25)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- FullScreenParamDialogView._onLoading — method (line 29)
  - Arguments: self
- FullScreenParamDialogView._finalize — method (line 37)
  - Arguments: self
- FullScreenParamDialogView._getAdditionalData — method (line 44)
  - Arguments: self
- FullScreenParamDialogView._actionHandler — method (line 47)
  - Arguments: self; args
- FullScreenParamDialogView._actionHandler.actionID — assignment (line 49)
- FullScreenParamDialogView._closeHandler — method (line 54)
  - Arguments: self; _
  - Defaults: Name(id='None', ctx=Load())

## Imports and inheritance

- full_screen_param_dialog_view -> logging (IMPORTS, line 2)
- full_screen_param_dialog_view -> frameworks.wulf (IMPORTS, line 3)
- full_screen_param_dialog_view -> gui.impl.gen.view_models.views.dialogs.dialog_template_param_view_model (IMPORTS, line 4)
- full_screen_param_dialog_view -> gui.impl.lobby.dialogs.full_screen_dialog_view (IMPORTS, line 5)
- full_screen_param_dialog_view -> gui.impl.pub.dialog_window (IMPORTS, line 6)
- full_screen_param_dialog_view.FullScreenParamDialogView -> FullScreenDialogBaseView (INHERITS, line 9)

## Function and method calls

- full_screen_param_dialog_view -> logging.getLogger (line 7)
- FullScreenParamDialogView.__init__ -> kwargs.pop (line 14)
- FullScreenParamDialogView.__init__ -> kwargs.pop (line 15)
- FullScreenParamDialogView.__init__ -> kwargs.pop (line 16)
- FullScreenParamDialogView.__init__ -> ViewSettings (line 18)
- FullScreenParamDialogView.__init__ -> self.VIEW_MODEL (line 19)
- FullScreenParamDialogView.__init__ -> super().__init__ (line 22)
- FullScreenParamDialogView.__init__ -> super (line 22)
- FullScreenParamDialogView.viewModel -> self.getViewModel (line 27)
- FullScreenParamDialogView._onLoading -> self.viewModel.transaction (line 32)
- FullScreenParamDialogView._onLoading -> model.setType (line 33)
- FullScreenParamDialogView._onLoading -> model.setParams (line 34)
- FullScreenParamDialogView._onLoading -> super()._onLoading (line 35)
- FullScreenParamDialogView._onLoading -> super (line 35)
- FullScreenParamDialogView._finalize -> super()._finalize (line 41)
- FullScreenParamDialogView._finalize -> super (line 41)
- FullScreenParamDialogView._actionHandler -> args.get (line 49)
- FullScreenParamDialogView._actionHandler -> _logger.warning (line 51)
- FullScreenParamDialogView._actionHandler -> self._setResult (line 52)
- FullScreenParamDialogView._closeHandler -> self._setResult (line 55)

## Attribute access

- logging.getLogger [LOAD] (line 7)
- kwargs.pop [LOAD] (line 14)
- self.__type [STORE] (line 15)
- kwargs.pop [LOAD] (line 15)
- self.__params [STORE] (line 16)
- kwargs.pop [LOAD] (line 16)
- self.__additionalData [STORE] (line 17)
- settings.model [STORE] (line 19)
- self.VIEW_MODEL [LOAD] (line 19)
- settings.args [STORE] (line 20)
- settings.kwargs [STORE] (line 21)
- super().__init__ [LOAD] (line 22)
- self.getViewModel [LOAD] (line 27)
- self.viewModel.onAction [STORE] (line 30)
- self.viewModel [LOAD] (line 30)
- self._actionHandler [LOAD] (line 30)
- self.viewModel.onClose [STORE] (line 31)
- self.viewModel [LOAD] (line 31)
- self._closeHandler [LOAD] (line 31)
- self.viewModel.transaction [LOAD] (line 32)
- self.viewModel [LOAD] (line 32)
- model.setType [LOAD] (line 33)
- self.__type [LOAD] (line 33)
- model.setParams [LOAD] (line 34)
- self.__params [LOAD] (line 34)
- super()._onLoading [LOAD] (line 35)
- self.viewModel.onAction [STORE] (line 38)
- self.viewModel [LOAD] (line 38)
- self._actionHandler [LOAD] (line 38)
- self.viewModel.onClose [STORE] (line 39)
- self.viewModel [LOAD] (line 39)
- self._closeHandler [LOAD] (line 39)
- self.__additionalData [STORE] (line 40)
- super()._finalize [LOAD] (line 41)
- self.__additionalData [LOAD] (line 45)
- self.__additionalData [STORE] (line 48)
- args.get [LOAD] (line 49)
- _logger.warning [LOAD] (line 51)
- self._setResult [LOAD] (line 52)
- DialogButtons.SUBMIT [LOAD] (line 52)
- self._setResult [LOAD] (line 55)
- DialogButtons.CANCEL [LOAD] (line 55)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in FullScreenParamDialogView.__init__ (line 15)
- ATTRIBUTE_ASSIGNMENT in FullScreenParamDialogView.__init__ (line 16)
- ATTRIBUTE_ASSIGNMENT in FullScreenParamDialogView.__init__ (line 17)
- ATTRIBUTE_ASSIGNMENT in FullScreenParamDialogView.__init__ (line 19)
- ATTRIBUTE_ASSIGNMENT in FullScreenParamDialogView.__init__ (line 20)
- ATTRIBUTE_ASSIGNMENT in FullScreenParamDialogView.__init__ (line 21)
- RETURN in FullScreenParamDialogView.__init__ (line 23)
- RETURN in FullScreenParamDialogView.viewModel (line 27)
- AUGMENTED_ASSIGNMENT in FullScreenParamDialogView._onLoading (line 30)
- AUGMENTED_ASSIGNMENT in FullScreenParamDialogView._onLoading (line 31)
- WITH in FullScreenParamDialogView._onLoading (line 32)
- AUGMENTED_ASSIGNMENT in FullScreenParamDialogView._finalize (line 38)
- AUGMENTED_ASSIGNMENT in FullScreenParamDialogView._finalize (line 39)
- ATTRIBUTE_ASSIGNMENT in FullScreenParamDialogView._finalize (line 40)
- RETURN in FullScreenParamDialogView._finalize (line 42)
- RETURN in FullScreenParamDialogView._getAdditionalData (line 45)
- ATTRIBUTE_ASSIGNMENT in FullScreenParamDialogView._actionHandler (line 48)
- IF in FullScreenParamDialogView._actionHandler (line 50)

## Name references

- logging in full_screen_param_dialog_view (line 7)
- __name__ in full_screen_param_dialog_view (line 7)
- DialogTemplateParamViewModel in FullScreenParamDialogView (line 11)
- kwargs in FullScreenParamDialogView.__init__ (line 14)
- None in FullScreenParamDialogView.__init__ (line 14)
- self in FullScreenParamDialogView.__init__ (line 15)
- kwargs in FullScreenParamDialogView.__init__ (line 15)
- None in FullScreenParamDialogView.__init__ (line 15)
- self in FullScreenParamDialogView.__init__ (line 16)
- kwargs in FullScreenParamDialogView.__init__ (line 16)
- None in FullScreenParamDialogView.__init__ (line 16)
- self in FullScreenParamDialogView.__init__ (line 17)
- None in FullScreenParamDialogView.__init__ (line 17)
- ViewSettings in FullScreenParamDialogView.__init__ (line 18)
- layoutID in FullScreenParamDialogView.__init__ (line 18)
- settings in FullScreenParamDialogView.__init__ (line 19)
- self in FullScreenParamDialogView.__init__ (line 19)
- settings in FullScreenParamDialogView.__init__ (line 20)
- args in FullScreenParamDialogView.__init__ (line 20)
- settings in FullScreenParamDialogView.__init__ (line 21)
- kwargs in FullScreenParamDialogView.__init__ (line 21)
- super in FullScreenParamDialogView.__init__ (line 22)
- FullScreenParamDialogView in FullScreenParamDialogView.__init__ (line 22)
- self in FullScreenParamDialogView.__init__ (line 22)
- settings in FullScreenParamDialogView.__init__ (line 22)
- args in FullScreenParamDialogView.__init__ (line 22)
- kwargs in FullScreenParamDialogView.__init__ (line 22)
- self in FullScreenParamDialogView.viewModel (line 27)
- self in FullScreenParamDialogView._onLoading (line 30)
- self in FullScreenParamDialogView._onLoading (line 30)
- self in FullScreenParamDialogView._onLoading (line 31)
- self in FullScreenParamDialogView._onLoading (line 31)
- self in FullScreenParamDialogView._onLoading (line 32)
- model in FullScreenParamDialogView._onLoading (line 33)
- self in FullScreenParamDialogView._onLoading (line 33)
- model in FullScreenParamDialogView._onLoading (line 34)
- self in FullScreenParamDialogView._onLoading (line 34)
- super in FullScreenParamDialogView._onLoading (line 35)
- FullScreenParamDialogView in FullScreenParamDialogView._onLoading (line 35)
- self in FullScreenParamDialogView._onLoading (line 35)
- args in FullScreenParamDialogView._onLoading (line 35)
- kwargs in FullScreenParamDialogView._onLoading (line 35)
- self in FullScreenParamDialogView._finalize (line 38)
- self in FullScreenParamDialogView._finalize (line 38)
- self in FullScreenParamDialogView._finalize (line 39)
- self in FullScreenParamDialogView._finalize (line 39)
- self in FullScreenParamDialogView._finalize (line 40)
- None in FullScreenParamDialogView._finalize (line 40)
- super in FullScreenParamDialogView._finalize (line 41)
- FullScreenParamDialogView in FullScreenParamDialogView._finalize (line 41)
- self in FullScreenParamDialogView._finalize (line 41)
- self in FullScreenParamDialogView._getAdditionalData (line 45)
- self in FullScreenParamDialogView._actionHandler (line 48)
- args in FullScreenParamDialogView._actionHandler (line 48)
- args in FullScreenParamDialogView._actionHandler (line 49)
- actionID in FullScreenParamDialogView._actionHandler (line 50)
- _logger in FullScreenParamDialogView._actionHandler (line 51)
- self in FullScreenParamDialogView._actionHandler (line 52)
- DialogButtons in FullScreenParamDialogView._actionHandler (line 52)
- self in FullScreenParamDialogView._closeHandler (line 55)
- DialogButtons in FullScreenParamDialogView._closeHandler (line 55)
