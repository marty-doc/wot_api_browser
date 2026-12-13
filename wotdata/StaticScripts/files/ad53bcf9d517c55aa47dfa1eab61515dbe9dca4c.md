# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_box_intro_model.pyc
- Source type: loose
- Package: 
- SHA-1: ef05dee25db0dba56d02a8c6909da8574aeb6444
- Status: **BYTECODE_DECOMPILED**
- Module: map_box_intro_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- MapBoxIntroModel — class (line 4)
  - Bases: ViewModel
- MapBoxIntroModel.__slots__ — assignment (line 5)
- MapBoxIntroModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=1)
- MapBoxIntroModel.getDate — method (line 10)
  - Arguments: self
- MapBoxIntroModel.setDate — method (line 13)
  - Arguments: self; value
- MapBoxIntroModel.getIsActive — method (line 16)
  - Arguments: self
- MapBoxIntroModel.setIsActive — method (line 19)
  - Arguments: self; value
- MapBoxIntroModel._initialize — method (line 22)
  - Arguments: self

## Imports and inheritance

- map_box_intro_model -> frameworks.wulf (IMPORTS, line 2)
- map_box_intro_model.MapBoxIntroModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- MapBoxIntroModel.__init__ -> super().__init__ (line 8)
- MapBoxIntroModel.__init__ -> super (line 8)
- MapBoxIntroModel.getDate -> self._getNumber (line 11)
- MapBoxIntroModel.setDate -> self._setNumber (line 14)
- MapBoxIntroModel.getIsActive -> self._getBool (line 17)
- MapBoxIntroModel.setIsActive -> self._setBool (line 20)
- MapBoxIntroModel._initialize -> super()._initialize (line 23)
- MapBoxIntroModel._initialize -> super (line 23)
- MapBoxIntroModel._initialize -> self._addNumberProperty (line 24)
- MapBoxIntroModel._initialize -> self._addBoolProperty (line 25)
- MapBoxIntroModel._initialize -> self._addCommand (line 26)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getNumber [LOAD] (line 11)
- self._setNumber [LOAD] (line 14)
- self._getBool [LOAD] (line 17)
- self._setBool [LOAD] (line 20)
- super()._initialize [LOAD] (line 23)
- self._addNumberProperty [LOAD] (line 24)
- self._addBoolProperty [LOAD] (line 25)
- self.onClose [STORE] (line 26)
- self._addCommand [LOAD] (line 26)

## Control flow and exception handling

- RETURN in MapBoxIntroModel.getDate (line 11)
- RETURN in MapBoxIntroModel.getIsActive (line 17)
- ATTRIBUTE_ASSIGNMENT in MapBoxIntroModel._initialize (line 26)

## Name references

- super in MapBoxIntroModel.__init__ (line 8)
- MapBoxIntroModel in MapBoxIntroModel.__init__ (line 8)
- self in MapBoxIntroModel.__init__ (line 8)
- properties in MapBoxIntroModel.__init__ (line 8)
- commands in MapBoxIntroModel.__init__ (line 8)
- self in MapBoxIntroModel.getDate (line 11)
- self in MapBoxIntroModel.setDate (line 14)
- value in MapBoxIntroModel.setDate (line 14)
- self in MapBoxIntroModel.getIsActive (line 17)
- self in MapBoxIntroModel.setIsActive (line 20)
- value in MapBoxIntroModel.setIsActive (line 20)
- super in MapBoxIntroModel._initialize (line 23)
- MapBoxIntroModel in MapBoxIntroModel._initialize (line 23)
- self in MapBoxIntroModel._initialize (line 23)
- self in MapBoxIntroModel._initialize (line 24)
- self in MapBoxIntroModel._initialize (line 25)
- False in MapBoxIntroModel._initialize (line 25)
- self in MapBoxIntroModel._initialize (line 26)
- self in MapBoxIntroModel._initialize (line 26)
