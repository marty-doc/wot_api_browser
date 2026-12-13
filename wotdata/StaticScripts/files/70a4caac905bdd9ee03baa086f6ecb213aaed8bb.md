# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_slot_model.pyc
- Source type: loose
- Package: 
- SHA-1: 6a67376b306845cef6c6056199e5c45e230e84ff
- Status: **BYTECODE_DECOMPILED**
- Module: crew_widget_slot_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- CrewWidgetSlotModel — class (line 5)
  - Bases: ViewModel
- CrewWidgetSlotModel.__slots__ — assignment (line 6)
- CrewWidgetSlotModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=3); Num(n=0)
- CrewWidgetSlotModel.tankman — property (line 11)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- CrewWidgetSlotModel.getTankmanType — staticmethod (line 15)
  - Decorators: Name(id='staticmethod', ctx=Load())
- CrewWidgetSlotModel.getSlotIdx — method (line 19)
  - Arguments: self
- CrewWidgetSlotModel.setSlotIdx — method (line 22)
  - Arguments: self; value
- CrewWidgetSlotModel.getRoles — method (line 25)
  - Arguments: self
- CrewWidgetSlotModel.setRoles — method (line 28)
  - Arguments: self; value
- CrewWidgetSlotModel.getRolesType — staticmethod (line 31)
  - Decorators: Name(id='staticmethod', ctx=Load())
- CrewWidgetSlotModel._initialize — method (line 35)
  - Arguments: self

## Imports and inheritance

- crew_widget_slot_model -> frameworks.wulf (IMPORTS, line 2)
- crew_widget_slot_model -> gui.impl.gen.view_models.views.lobby.crew.common.crew_widget_tankman_model (IMPORTS, line 3)
- crew_widget_slot_model.CrewWidgetSlotModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- CrewWidgetSlotModel.__init__ -> super().__init__ (line 9)
- CrewWidgetSlotModel.__init__ -> super (line 9)
- CrewWidgetSlotModel.tankman -> self._getViewModel (line 13)
- CrewWidgetSlotModel.getSlotIdx -> self._getNumber (line 20)
- CrewWidgetSlotModel.setSlotIdx -> self._setNumber (line 23)
- CrewWidgetSlotModel.getRoles -> self._getArray (line 26)
- CrewWidgetSlotModel.setRoles -> self._setArray (line 29)
- CrewWidgetSlotModel._initialize -> super()._initialize (line 36)
- CrewWidgetSlotModel._initialize -> super (line 36)
- CrewWidgetSlotModel._initialize -> self._addViewModelProperty (line 37)
- CrewWidgetSlotModel._initialize -> CrewWidgetTankmanModel (line 37)
- CrewWidgetSlotModel._initialize -> self._addNumberProperty (line 38)
- CrewWidgetSlotModel._initialize -> self._addArrayProperty (line 39)
- CrewWidgetSlotModel._initialize -> Array (line 39)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getViewModel [LOAD] (line 13)
- self._getNumber [LOAD] (line 20)
- self._setNumber [LOAD] (line 23)
- self._getArray [LOAD] (line 26)
- self._setArray [LOAD] (line 29)
- super()._initialize [LOAD] (line 36)
- self._addViewModelProperty [LOAD] (line 37)
- self._addNumberProperty [LOAD] (line 38)
- self._addArrayProperty [LOAD] (line 39)

## Control flow and exception handling

- RETURN in CrewWidgetSlotModel.tankman (line 13)
- RETURN in CrewWidgetSlotModel.getTankmanType (line 17)
- RETURN in CrewWidgetSlotModel.getSlotIdx (line 20)
- RETURN in CrewWidgetSlotModel.getRoles (line 26)
- RETURN in CrewWidgetSlotModel.getRolesType (line 33)

## Name references

- super in CrewWidgetSlotModel.__init__ (line 9)
- CrewWidgetSlotModel in CrewWidgetSlotModel.__init__ (line 9)
- self in CrewWidgetSlotModel.__init__ (line 9)
- properties in CrewWidgetSlotModel.__init__ (line 9)
- commands in CrewWidgetSlotModel.__init__ (line 9)
- self in CrewWidgetSlotModel.tankman (line 13)
- CrewWidgetTankmanModel in CrewWidgetSlotModel.getTankmanType (line 17)
- self in CrewWidgetSlotModel.getSlotIdx (line 20)
- self in CrewWidgetSlotModel.setSlotIdx (line 23)
- value in CrewWidgetSlotModel.setSlotIdx (line 23)
- self in CrewWidgetSlotModel.getRoles (line 26)
- self in CrewWidgetSlotModel.setRoles (line 29)
- value in CrewWidgetSlotModel.setRoles (line 29)
- unicode in CrewWidgetSlotModel.getRolesType (line 33)
- super in CrewWidgetSlotModel._initialize (line 36)
- CrewWidgetSlotModel in CrewWidgetSlotModel._initialize (line 36)
- self in CrewWidgetSlotModel._initialize (line 36)
- self in CrewWidgetSlotModel._initialize (line 37)
- CrewWidgetTankmanModel in CrewWidgetSlotModel._initialize (line 37)
- self in CrewWidgetSlotModel._initialize (line 38)
- self in CrewWidgetSlotModel._initialize (line 39)
- Array in CrewWidgetSlotModel._initialize (line 39)
