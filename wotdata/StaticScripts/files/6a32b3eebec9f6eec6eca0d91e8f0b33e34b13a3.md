# Static script analysis

- Source: scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/year_model.pyc
- Source type: loose
- Package: 
- SHA-1: edb40b7f51233218c668ca88c2ee31202f6092c5
- Status: **BYTECODE_DECOMPILED**
- Module: year_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- YearState — class (line 5)
  - Bases: IntEnum
- YearState.NOTSTARTED — assignment (line 6)
- YearState.ACTIVE — assignment (line 7)
- YearState.OFFSEASON — assignment (line 8)
- YearState.FINISHED — assignment (line 9)
- YearModel — class (line 12)
  - Bases: ViewModel
- YearModel.__slots__ — assignment (line 13)
- YearModel.__init__ — method (line 15)
  - Arguments: self; properties; commands
  - Defaults: Num(n=1); Num(n=0)
- YearModel.getState — method (line 18)
  - Arguments: self
- YearModel.setState — method (line 21)
  - Arguments: self; value
- YearModel._initialize — method (line 24)
  - Arguments: self

## Imports and inheritance

- year_model -> enum (IMPORTS, line 2)
- year_model -> frameworks.wulf (IMPORTS, line 3)
- year_model.YearState -> IntEnum (INHERITS, line 5)
- year_model.YearModel -> ViewModel (INHERITS, line 12)

## Function and method calls

- YearModel.__init__ -> super().__init__ (line 16)
- YearModel.__init__ -> super (line 16)
- YearModel.getState -> YearState (line 19)
- YearModel.getState -> self._getNumber (line 19)
- YearModel.setState -> self._setNumber (line 22)
- YearModel._initialize -> super()._initialize (line 25)
- YearModel._initialize -> super (line 25)
- YearModel._initialize -> self._addNumberProperty (line 26)

## Attribute access

- super().__init__ [LOAD] (line 16)
- self._getNumber [LOAD] (line 19)
- self._setNumber [LOAD] (line 22)
- value.value [LOAD] (line 22)
- super()._initialize [LOAD] (line 25)
- self._addNumberProperty [LOAD] (line 26)

## Control flow and exception handling

- RETURN in YearModel.getState (line 19)

## Name references

- super in YearModel.__init__ (line 16)
- YearModel in YearModel.__init__ (line 16)
- self in YearModel.__init__ (line 16)
- properties in YearModel.__init__ (line 16)
- commands in YearModel.__init__ (line 16)
- YearState in YearModel.getState (line 19)
- self in YearModel.getState (line 19)
- self in YearModel.setState (line 22)
- value in YearModel.setState (line 22)
- super in YearModel._initialize (line 25)
- YearModel in YearModel._initialize (line 25)
- self in YearModel._initialize (line 25)
- self in YearModel._initialize (line 26)
