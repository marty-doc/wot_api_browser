# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/refill_shells_model.pyc
- Source type: loose
- Package: 
- SHA-1: 57ae88f61e151c66750b5e1e85d1c6a81810e267
- Status: **BYTECODE_DECOMPILED**
- Module: refill_shells_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- RefillShellsModel — class (line 6)
  - Bases: DialogWithExchange
- RefillShellsModel.__slots__ — assignment (line 7)
- RefillShellsModel.__init__ — method (line 9)
  - Arguments: self; properties; commands
  - Defaults: Num(n=18); Num(n=3)
- RefillShellsModel.dealPanel — property (line 12)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- RefillShellsModel.getDealPanelType — staticmethod (line 16)
  - Decorators: Name(id='staticmethod', ctx=Load())
- RefillShellsModel.mainContent — property (line 20)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- RefillShellsModel.getMainContentType — staticmethod (line 24)
  - Decorators: Name(id='staticmethod', ctx=Load())
- RefillShellsModel.getWithRollback — method (line 28)
  - Arguments: self
- RefillShellsModel.setWithRollback — method (line 31)
  - Arguments: self; value
- RefillShellsModel._initialize — method (line 34)
  - Arguments: self

## Imports and inheritance

- refill_shells_model -> gui.impl.gen.view_models.views.lobby.common.dialog_with_exchange (IMPORTS, line 2)
- refill_shells_model -> gui.impl.gen.view_models.views.lobby.common.multiple_items_content_model (IMPORTS, line 3)
- refill_shells_model -> gui.impl.gen.view_models.views.lobby.tank_setup.common.deal_panel_model (IMPORTS, line 4)
- refill_shells_model.RefillShellsModel -> DialogWithExchange (INHERITS, line 6)

## Function and method calls

- RefillShellsModel.__init__ -> super().__init__ (line 10)
- RefillShellsModel.__init__ -> super (line 10)
- RefillShellsModel.dealPanel -> self._getViewModel (line 14)
- RefillShellsModel.mainContent -> self._getViewModel (line 22)
- RefillShellsModel.getWithRollback -> self._getBool (line 29)
- RefillShellsModel.setWithRollback -> self._setBool (line 32)
- RefillShellsModel._initialize -> super()._initialize (line 35)
- RefillShellsModel._initialize -> super (line 35)
- RefillShellsModel._initialize -> self._addViewModelProperty (line 36)
- RefillShellsModel._initialize -> DealPanelModel (line 36)
- RefillShellsModel._initialize -> self._addViewModelProperty (line 37)
- RefillShellsModel._initialize -> MultipleItemsContentModel (line 37)
- RefillShellsModel._initialize -> self._addBoolProperty (line 38)

## Attribute access

- super().__init__ [LOAD] (line 10)
- self._getViewModel [LOAD] (line 14)
- self._getViewModel [LOAD] (line 22)
- self._getBool [LOAD] (line 29)
- self._setBool [LOAD] (line 32)
- super()._initialize [LOAD] (line 35)
- self._addViewModelProperty [LOAD] (line 36)
- self._addViewModelProperty [LOAD] (line 37)
- self._addBoolProperty [LOAD] (line 38)

## Control flow and exception handling

- RETURN in RefillShellsModel.dealPanel (line 14)
- RETURN in RefillShellsModel.getDealPanelType (line 18)
- RETURN in RefillShellsModel.mainContent (line 22)
- RETURN in RefillShellsModel.getMainContentType (line 26)
- RETURN in RefillShellsModel.getWithRollback (line 29)

## Name references

- super in RefillShellsModel.__init__ (line 10)
- RefillShellsModel in RefillShellsModel.__init__ (line 10)
- self in RefillShellsModel.__init__ (line 10)
- properties in RefillShellsModel.__init__ (line 10)
- commands in RefillShellsModel.__init__ (line 10)
- self in RefillShellsModel.dealPanel (line 14)
- DealPanelModel in RefillShellsModel.getDealPanelType (line 18)
- self in RefillShellsModel.mainContent (line 22)
- MultipleItemsContentModel in RefillShellsModel.getMainContentType (line 26)
- self in RefillShellsModel.getWithRollback (line 29)
- self in RefillShellsModel.setWithRollback (line 32)
- value in RefillShellsModel.setWithRollback (line 32)
- super in RefillShellsModel._initialize (line 35)
- RefillShellsModel in RefillShellsModel._initialize (line 35)
- self in RefillShellsModel._initialize (line 35)
- self in RefillShellsModel._initialize (line 36)
- DealPanelModel in RefillShellsModel._initialize (line 36)
- self in RefillShellsModel._initialize (line 37)
- MultipleItemsContentModel in RefillShellsModel._initialize (line 37)
- self in RefillShellsModel._initialize (line 38)
- False in RefillShellsModel._initialize (line 38)
