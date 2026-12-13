# Static script analysis

- Source: scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/header_model.py
- Source type: loose
- Package: 
- SHA-1: 5e9cc98b9a28bf685288f9768847094be6b8f99e
- Status: **SOURCE_PARSED**
- Module: header_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ModeStatus — class (line 5)
  - Bases: Enum
- ModeStatus.ALERT — assignment (line 6)
- ModeStatus.BATTLESELECTOR — assignment (line 7)
- HeaderModel — class (line 10)
  - Bases: ViewModel
- HeaderModel.__slots__ — assignment (line 11)
- HeaderModel.__init__ — method (line 13)
  - Arguments: self; properties; commands
  - Defaults: Num(n=1); Num(n=0)
- HeaderModel.getModeStatus — method (line 16)
  - Arguments: self
- HeaderModel.setModeStatus — method (line 19)
  - Arguments: self; value
- HeaderModel._initialize — method (line 22)
  - Arguments: self

## Imports and inheritance

- header_model -> enum (IMPORTS, line 2)
- header_model -> frameworks.wulf (IMPORTS, line 3)
- header_model.ModeStatus -> Enum (INHERITS, line 5)
- header_model.HeaderModel -> ViewModel (INHERITS, line 10)

## Function and method calls

- HeaderModel.__init__ -> super().__init__ (line 14)
- HeaderModel.__init__ -> super (line 14)
- HeaderModel.getModeStatus -> ModeStatus (line 17)
- HeaderModel.getModeStatus -> self._getString (line 17)
- HeaderModel.setModeStatus -> self._setString (line 20)
- HeaderModel._initialize -> super()._initialize (line 23)
- HeaderModel._initialize -> super (line 23)
- HeaderModel._initialize -> self._addStringProperty (line 24)

## Attribute access

- super().__init__ [LOAD] (line 14)
- self._getString [LOAD] (line 17)
- self._setString [LOAD] (line 20)
- value.value [LOAD] (line 20)
- super()._initialize [LOAD] (line 23)
- self._addStringProperty [LOAD] (line 24)
- ModeStatus.BATTLESELECTOR.value [LOAD] (line 24)
- ModeStatus.BATTLESELECTOR [LOAD] (line 24)

## Control flow and exception handling

- RETURN in HeaderModel.getModeStatus (line 17)

## Name references

- super in HeaderModel.__init__ (line 14)
- HeaderModel in HeaderModel.__init__ (line 14)
- self in HeaderModel.__init__ (line 14)
- properties in HeaderModel.__init__ (line 14)
- commands in HeaderModel.__init__ (line 14)
- ModeStatus in HeaderModel.getModeStatus (line 17)
- self in HeaderModel.getModeStatus (line 17)
- self in HeaderModel.setModeStatus (line 20)
- value in HeaderModel.setModeStatus (line 20)
- super in HeaderModel._initialize (line 23)
- HeaderModel in HeaderModel._initialize (line 23)
- self in HeaderModel._initialize (line 23)
- self in HeaderModel._initialize (line 24)
- ModeStatus in HeaderModel._initialize (line 24)
