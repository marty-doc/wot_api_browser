# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_compare/select_slot_spec_compare_dialog_model.py
- Source type: loose
- Package: 
- SHA-1: f94376fd47cb4c9bad84534e83b479bd4d113886
- Status: **SOURCE_PARSED**
- Module: select_slot_spec_compare_dialog_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SelectSlotSpecCompareDialogModel — class (line 5)
  - Bases: FullScreenDialogWindowModel
- SelectSlotSpecCompareDialogModel.__slots__ — assignment (line 6)
- SelectSlotSpecCompareDialogModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=12); Num(n=3)
- SelectSlotSpecCompareDialogModel.mainContent — property (line 11)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- SelectSlotSpecCompareDialogModel.getMainContentType — staticmethod (line 15)
  - Decorators: Name(id='staticmethod', ctx=Load())
- SelectSlotSpecCompareDialogModel._initialize — method (line 19)
  - Arguments: self

## Imports and inheritance

- select_slot_spec_compare_dialog_model -> gui.impl.gen.view_models.views.lobby.common.select_slot_spec_dialog_content_model (IMPORTS, line 2)
- select_slot_spec_compare_dialog_model -> gui.impl.gen.view_models.windows.full_screen_dialog_window_model (IMPORTS, line 3)
- select_slot_spec_compare_dialog_model.SelectSlotSpecCompareDialogModel -> FullScreenDialogWindowModel (INHERITS, line 5)

## Function and method calls

- SelectSlotSpecCompareDialogModel.__init__ -> super().__init__ (line 9)
- SelectSlotSpecCompareDialogModel.__init__ -> super (line 9)
- SelectSlotSpecCompareDialogModel.mainContent -> self._getViewModel (line 13)
- SelectSlotSpecCompareDialogModel._initialize -> super()._initialize (line 20)
- SelectSlotSpecCompareDialogModel._initialize -> super (line 20)
- SelectSlotSpecCompareDialogModel._initialize -> self._addViewModelProperty (line 21)
- SelectSlotSpecCompareDialogModel._initialize -> SelectSlotSpecDialogContentModel (line 21)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getViewModel [LOAD] (line 13)
- super()._initialize [LOAD] (line 20)
- self._addViewModelProperty [LOAD] (line 21)

## Control flow and exception handling

- RETURN in SelectSlotSpecCompareDialogModel.mainContent (line 13)
- RETURN in SelectSlotSpecCompareDialogModel.getMainContentType (line 17)

## Name references

- super in SelectSlotSpecCompareDialogModel.__init__ (line 9)
- SelectSlotSpecCompareDialogModel in SelectSlotSpecCompareDialogModel.__init__ (line 9)
- self in SelectSlotSpecCompareDialogModel.__init__ (line 9)
- properties in SelectSlotSpecCompareDialogModel.__init__ (line 9)
- commands in SelectSlotSpecCompareDialogModel.__init__ (line 9)
- self in SelectSlotSpecCompareDialogModel.mainContent (line 13)
- SelectSlotSpecDialogContentModel in SelectSlotSpecCompareDialogModel.getMainContentType (line 17)
- super in SelectSlotSpecCompareDialogModel._initialize (line 20)
- SelectSlotSpecCompareDialogModel in SelectSlotSpecCompareDialogModel._initialize (line 20)
- self in SelectSlotSpecCompareDialogModel._initialize (line 20)
- self in SelectSlotSpecCompareDialogModel._initialize (line 21)
- SelectSlotSpecDialogContentModel in SelectSlotSpecCompareDialogModel._initialize (line 21)
