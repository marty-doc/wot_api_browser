# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/pet_name_model.py
- Source type: loose
- Package: 
- SHA-1: f34ea304eabd4e993ed0de4641ba9b035cc038cb
- Status: **SOURCE_PARSED**
- Module: pet_name_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PetNameModel — class (line 4)
  - Bases: ViewModel
- PetNameModel.__slots__ — assignment (line 5)
- PetNameModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- PetNameModel.getPetNameID — method (line 10)
  - Arguments: self
- PetNameModel.setPetNameID — method (line 13)
  - Arguments: self; value
- PetNameModel.getIsNew — method (line 16)
  - Arguments: self
- PetNameModel.setIsNew — method (line 19)
  - Arguments: self; value
- PetNameModel._initialize — method (line 22)
  - Arguments: self

## Imports and inheritance

- pet_name_model -> frameworks.wulf (IMPORTS, line 2)
- pet_name_model.PetNameModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- PetNameModel.__init__ -> super().__init__ (line 8)
- PetNameModel.__init__ -> super (line 8)
- PetNameModel.getPetNameID -> self._getNumber (line 11)
- PetNameModel.setPetNameID -> self._setNumber (line 14)
- PetNameModel.getIsNew -> self._getBool (line 17)
- PetNameModel.setIsNew -> self._setBool (line 20)
- PetNameModel._initialize -> super()._initialize (line 23)
- PetNameModel._initialize -> super (line 23)
- PetNameModel._initialize -> self._addNumberProperty (line 24)
- PetNameModel._initialize -> self._addBoolProperty (line 25)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getNumber [LOAD] (line 11)
- self._setNumber [LOAD] (line 14)
- self._getBool [LOAD] (line 17)
- self._setBool [LOAD] (line 20)
- super()._initialize [LOAD] (line 23)
- self._addNumberProperty [LOAD] (line 24)
- self._addBoolProperty [LOAD] (line 25)

## Control flow and exception handling

- RETURN in PetNameModel.getPetNameID (line 11)
- RETURN in PetNameModel.getIsNew (line 17)

## Name references

- super in PetNameModel.__init__ (line 8)
- PetNameModel in PetNameModel.__init__ (line 8)
- self in PetNameModel.__init__ (line 8)
- properties in PetNameModel.__init__ (line 8)
- commands in PetNameModel.__init__ (line 8)
- self in PetNameModel.getPetNameID (line 11)
- self in PetNameModel.setPetNameID (line 14)
- value in PetNameModel.setPetNameID (line 14)
- self in PetNameModel.getIsNew (line 17)
- self in PetNameModel.setIsNew (line 20)
- value in PetNameModel.setIsNew (line 20)
- super in PetNameModel._initialize (line 23)
- PetNameModel in PetNameModel._initialize (line 23)
- self in PetNameModel._initialize (line 23)
- self in PetNameModel._initialize (line 24)
- self in PetNameModel._initialize (line 25)
- False in PetNameModel._initialize (line 25)
