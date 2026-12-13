# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/tips_list_component_model.py
- Source type: loose
- Package: 
- SHA-1: 2baf900677030f92bf653598dd8d06e5702848c6
- Status: **SOURCE_PARSED**
- Module: tips_list_component_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- TipsListComponentModel — class (line 6)
  - Bases: ComponentBaseModel
- TipsListComponentModel.__slots__ — assignment (line 7)
- TipsListComponentModel.__init__ — method (line 9)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- TipsListComponentModel.getItems — method (line 12)
  - Arguments: self
- TipsListComponentModel.setItems — method (line 15)
  - Arguments: self; value
- TipsListComponentModel.getItemsType — staticmethod (line 18)
  - Decorators: Name(id='staticmethod', ctx=Load())
- TipsListComponentModel._initialize — method (line 22)
  - Arguments: self

## Imports and inheritance

- tips_list_component_model -> frameworks.wulf (IMPORTS, line 2)
- tips_list_component_model -> gui.impl.gen.view_models.views.lobby.crew.common.info_tip_model (IMPORTS, line 3)
- tips_list_component_model -> gui.impl.gen.view_models.views.lobby.crew.components.component_base_model (IMPORTS, line 4)
- tips_list_component_model.TipsListComponentModel -> ComponentBaseModel (INHERITS, line 6)

## Function and method calls

- TipsListComponentModel.__init__ -> super().__init__ (line 10)
- TipsListComponentModel.__init__ -> super (line 10)
- TipsListComponentModel.getItems -> self._getArray (line 13)
- TipsListComponentModel.setItems -> self._setArray (line 16)
- TipsListComponentModel._initialize -> super()._initialize (line 23)
- TipsListComponentModel._initialize -> super (line 23)
- TipsListComponentModel._initialize -> self._addArrayProperty (line 24)
- TipsListComponentModel._initialize -> Array (line 24)

## Attribute access

- super().__init__ [LOAD] (line 10)
- self._getArray [LOAD] (line 13)
- self._setArray [LOAD] (line 16)
- super()._initialize [LOAD] (line 23)
- self._addArrayProperty [LOAD] (line 24)

## Control flow and exception handling

- RETURN in TipsListComponentModel.getItems (line 13)
- RETURN in TipsListComponentModel.getItemsType (line 20)

## Name references

- super in TipsListComponentModel.__init__ (line 10)
- TipsListComponentModel in TipsListComponentModel.__init__ (line 10)
- self in TipsListComponentModel.__init__ (line 10)
- properties in TipsListComponentModel.__init__ (line 10)
- commands in TipsListComponentModel.__init__ (line 10)
- self in TipsListComponentModel.getItems (line 13)
- self in TipsListComponentModel.setItems (line 16)
- value in TipsListComponentModel.setItems (line 16)
- InfoTipModel in TipsListComponentModel.getItemsType (line 20)
- super in TipsListComponentModel._initialize (line 23)
- TipsListComponentModel in TipsListComponentModel._initialize (line 23)
- self in TipsListComponentModel._initialize (line 23)
- self in TipsListComponentModel._initialize (line 24)
- Array in TipsListComponentModel._initialize (line 24)
