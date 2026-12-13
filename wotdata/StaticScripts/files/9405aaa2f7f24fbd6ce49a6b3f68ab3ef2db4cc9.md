# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/param_value_model.pyc
- Source type: loose
- Package: 
- SHA-1: 6d2e846a60c7c4e5ccabc00bfb514734507e85cb
- Status: **BYTECODE_DECOMPILED**
- Module: param_value_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- MechanicState — class (line 5)
  - Bases: Enum
- MechanicState.DEFAULT — assignment (line 6)
- MechanicState.ON — assignment (line 7)
- MechanicState.OFF — assignment (line 8)
- ParamValueModel — class (line 11)
  - Bases: ViewModel
- ParamValueModel.__slots__ — assignment (line 12)
- ParamValueModel.__init__ — method (line 14)
  - Arguments: self; properties; commands
  - Defaults: Num(n=3); Num(n=0)
- ParamValueModel.getValue — method (line 17)
  - Arguments: self
- ParamValueModel.setValue — method (line 20)
  - Arguments: self; value
- ParamValueModel.getMechanic — method (line 23)
  - Arguments: self
- ParamValueModel.setMechanic — method (line 26)
  - Arguments: self; value
- ParamValueModel.getState — method (line 29)
  - Arguments: self
- ParamValueModel.setState — method (line 32)
  - Arguments: self; value
- ParamValueModel._initialize — method (line 35)
  - Arguments: self

## Imports and inheritance

- param_value_model -> enum (IMPORTS, line 2)
- param_value_model -> frameworks.wulf (IMPORTS, line 3)
- param_value_model.MechanicState -> Enum (INHERITS, line 5)
- param_value_model.ParamValueModel -> ViewModel (INHERITS, line 11)

## Function and method calls

- ParamValueModel.__init__ -> super().__init__ (line 15)
- ParamValueModel.__init__ -> super (line 15)
- ParamValueModel.getValue -> self._getString (line 18)
- ParamValueModel.setValue -> self._setString (line 21)
- ParamValueModel.getMechanic -> self._getString (line 24)
- ParamValueModel.setMechanic -> self._setString (line 27)
- ParamValueModel.getState -> MechanicState (line 30)
- ParamValueModel.getState -> self._getString (line 30)
- ParamValueModel.setState -> self._setString (line 33)
- ParamValueModel._initialize -> super()._initialize (line 36)
- ParamValueModel._initialize -> super (line 36)
- ParamValueModel._initialize -> self._addStringProperty (line 37)
- ParamValueModel._initialize -> self._addStringProperty (line 38)
- ParamValueModel._initialize -> self._addStringProperty (line 39)

## Attribute access

- super().__init__ [LOAD] (line 15)
- self._getString [LOAD] (line 18)
- self._setString [LOAD] (line 21)
- self._getString [LOAD] (line 24)
- self._setString [LOAD] (line 27)
- self._getString [LOAD] (line 30)
- self._setString [LOAD] (line 33)
- value.value [LOAD] (line 33)
- super()._initialize [LOAD] (line 36)
- self._addStringProperty [LOAD] (line 37)
- self._addStringProperty [LOAD] (line 38)
- self._addStringProperty [LOAD] (line 39)

## Control flow and exception handling

- RETURN in ParamValueModel.getValue (line 18)
- RETURN in ParamValueModel.getMechanic (line 24)
- RETURN in ParamValueModel.getState (line 30)

## Name references

- super in ParamValueModel.__init__ (line 15)
- ParamValueModel in ParamValueModel.__init__ (line 15)
- self in ParamValueModel.__init__ (line 15)
- properties in ParamValueModel.__init__ (line 15)
- commands in ParamValueModel.__init__ (line 15)
- self in ParamValueModel.getValue (line 18)
- self in ParamValueModel.setValue (line 21)
- value in ParamValueModel.setValue (line 21)
- self in ParamValueModel.getMechanic (line 24)
- self in ParamValueModel.setMechanic (line 27)
- value in ParamValueModel.setMechanic (line 27)
- MechanicState in ParamValueModel.getState (line 30)
- self in ParamValueModel.getState (line 30)
- self in ParamValueModel.setState (line 33)
- value in ParamValueModel.setState (line 33)
- super in ParamValueModel._initialize (line 36)
- ParamValueModel in ParamValueModel._initialize (line 36)
- self in ParamValueModel._initialize (line 36)
- self in ParamValueModel._initialize (line 37)
- self in ParamValueModel._initialize (line 38)
- self in ParamValueModel._initialize (line 39)
