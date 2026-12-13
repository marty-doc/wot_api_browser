# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_compare/compare_modification_model.py
- Source type: loose
- Package: 
- SHA-1: 34544d538eb2e2d50d0a43e35f4baaa184945ed6
- Status: **SOURCE_PARSED**
- Module: compare_modification_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- CompareModificationModel — class (line 4)
  - Bases: BaseModificationModel
- CompareModificationModel.__slots__ — assignment (line 5)
- CompareModificationModel.UNDEFINED — assignment (line 6)
- CompareModificationModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=5); Num(n=0)
- CompareModificationModel.getParentStepId — method (line 11)
  - Arguments: self
- CompareModificationModel.setParentStepId — method (line 14)
  - Arguments: self; value
- CompareModificationModel._initialize — method (line 17)
  - Arguments: self

## Imports and inheritance

- compare_modification_model -> gui.impl.gen.view_models.views.lobby.post_progression.base_modification_model (IMPORTS, line 2)
- compare_modification_model.CompareModificationModel -> BaseModificationModel (INHERITS, line 4)

## Function and method calls

- CompareModificationModel.__init__ -> super().__init__ (line 9)
- CompareModificationModel.__init__ -> super (line 9)
- CompareModificationModel.getParentStepId -> self._getNumber (line 12)
- CompareModificationModel.setParentStepId -> self._setNumber (line 15)
- CompareModificationModel._initialize -> super()._initialize (line 18)
- CompareModificationModel._initialize -> super (line 18)
- CompareModificationModel._initialize -> self._addNumberProperty (line 19)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getNumber [LOAD] (line 12)
- self._setNumber [LOAD] (line 15)
- super()._initialize [LOAD] (line 18)
- self._addNumberProperty [LOAD] (line 19)

## Control flow and exception handling

- RETURN in CompareModificationModel.getParentStepId (line 12)

## Name references

- super in CompareModificationModel.__init__ (line 9)
- CompareModificationModel in CompareModificationModel.__init__ (line 9)
- self in CompareModificationModel.__init__ (line 9)
- properties in CompareModificationModel.__init__ (line 9)
- commands in CompareModificationModel.__init__ (line 9)
- self in CompareModificationModel.getParentStepId (line 12)
- self in CompareModificationModel.setParentStepId (line 15)
- value in CompareModificationModel.setParentStepId (line 15)
- super in CompareModificationModel._initialize (line 18)
- CompareModificationModel in CompareModificationModel._initialize (line 18)
- self in CompareModificationModel._initialize (line 18)
- self in CompareModificationModel._initialize (line 19)
