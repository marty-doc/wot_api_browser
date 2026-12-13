# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree/node_model.pyc
- Source type: loose
- Package: 
- SHA-1: c6b47a30ec3ced7ce1f5a188c25f5d0c58aac61b
- Status: **BYTECODE_DECOMPILED**
- Module: node_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- Status — class (line 5)
  - Bases: Enum
- Status.RESEARCHED — assignment (line 6)
- Status.SELECTED — assignment (line 7)
- Status.DEFAULT — assignment (line 8)
- Type — class (line 11)
  - Bases: Enum
- Type.MAJOR — assignment (line 12)
- Type.SPECIAL — assignment (line 13)
- Type.FINAL — assignment (line 14)
- Type.COMMON — assignment (line 15)
- Type.GHOST — assignment (line 16)
- NodeModel — class (line 19)
  - Bases: ViewModel
- NodeModel.__slots__ — assignment (line 20)
- NodeModel.__init__ — method (line 22)
  - Arguments: self; properties; commands
  - Defaults: Num(n=11); Num(n=0)
- NodeModel.getId — method (line 25)
  - Arguments: self
- NodeModel.setId — method (line 28)
  - Arguments: self; value
- NodeModel.getX — method (line 31)
  - Arguments: self
- NodeModel.setX — method (line 34)
  - Arguments: self; value
- NodeModel.getY — method (line 37)
  - Arguments: self
- NodeModel.setY — method (line 40)
  - Arguments: self; value
- NodeModel.getStatus — method (line 43)
  - Arguments: self
- NodeModel.setStatus — method (line 46)
  - Arguments: self; value
- NodeModel.getIsHintRequired — method (line 49)
  - Arguments: self
- NodeModel.setIsHintRequired — method (line 52)
  - Arguments: self; value
- NodeModel.getType — method (line 55)
  - Arguments: self
- NodeModel.setType — method (line 58)
  - Arguments: self; value
- NodeModel.getPrice — method (line 61)
  - Arguments: self
- NodeModel.setPrice — method (line 64)
  - Arguments: self; value
- NodeModel.getIconName — method (line 67)
  - Arguments: self
- NodeModel.setIconName — method (line 70)
  - Arguments: self; value
- NodeModel.getLocalizationName — method (line 73)
  - Arguments: self
- NodeModel.setLocalizationName — method (line 76)
  - Arguments: self; value
- NodeModel.getVehicleName — method (line 79)
  - Arguments: self
- NodeModel.setVehicleName — method (line 82)
  - Arguments: self; value
- NodeModel.getCategories — method (line 85)
  - Arguments: self
- NodeModel.setCategories — method (line 88)
  - Arguments: self; value
- NodeModel.getCategoriesType — staticmethod (line 91)
  - Decorators: Name(id='staticmethod', ctx=Load())
- NodeModel._initialize — method (line 95)
  - Arguments: self

## Imports and inheritance

- node_model -> enum (IMPORTS, line 2)
- node_model -> frameworks.wulf (IMPORTS, line 3)
- node_model.Status -> Enum (INHERITS, line 5)
- node_model.Type -> Enum (INHERITS, line 11)
- node_model.NodeModel -> ViewModel (INHERITS, line 19)

## Function and method calls

- NodeModel.__init__ -> super().__init__ (line 23)
- NodeModel.__init__ -> super (line 23)
- NodeModel.getId -> self._getNumber (line 26)
- NodeModel.setId -> self._setNumber (line 29)
- NodeModel.getX -> self._getNumber (line 32)
- NodeModel.setX -> self._setNumber (line 35)
- NodeModel.getY -> self._getNumber (line 38)
- NodeModel.setY -> self._setNumber (line 41)
- NodeModel.getStatus -> Status (line 44)
- NodeModel.getStatus -> self._getString (line 44)
- NodeModel.setStatus -> self._setString (line 47)
- NodeModel.getIsHintRequired -> self._getBool (line 50)
- NodeModel.setIsHintRequired -> self._setBool (line 53)
- NodeModel.getType -> Type (line 56)
- NodeModel.getType -> self._getString (line 56)
- NodeModel.setType -> self._setString (line 59)
- NodeModel.getPrice -> self._getReal (line 62)
- NodeModel.setPrice -> self._setReal (line 65)
- NodeModel.getIconName -> self._getString (line 68)
- NodeModel.setIconName -> self._setString (line 71)
- NodeModel.getLocalizationName -> self._getString (line 74)
- NodeModel.setLocalizationName -> self._setString (line 77)
- NodeModel.getVehicleName -> self._getString (line 80)
- NodeModel.setVehicleName -> self._setString (line 83)
- NodeModel.getCategories -> self._getArray (line 86)
- NodeModel.setCategories -> self._setArray (line 89)
- NodeModel._initialize -> super()._initialize (line 96)
- NodeModel._initialize -> super (line 96)
- NodeModel._initialize -> self._addNumberProperty (line 97)
- NodeModel._initialize -> self._addNumberProperty (line 98)
- NodeModel._initialize -> self._addNumberProperty (line 99)
- NodeModel._initialize -> self._addStringProperty (line 100)
- NodeModel._initialize -> self._addBoolProperty (line 101)
- NodeModel._initialize -> self._addStringProperty (line 102)
- NodeModel._initialize -> self._addRealProperty (line 103)
- NodeModel._initialize -> self._addStringProperty (line 104)
- NodeModel._initialize -> self._addStringProperty (line 105)
- NodeModel._initialize -> self._addStringProperty (line 106)
- NodeModel._initialize -> self._addArrayProperty (line 107)
- NodeModel._initialize -> Array (line 107)

## Attribute access

- super().__init__ [LOAD] (line 23)
- self._getNumber [LOAD] (line 26)
- self._setNumber [LOAD] (line 29)
- self._getNumber [LOAD] (line 32)
- self._setNumber [LOAD] (line 35)
- self._getNumber [LOAD] (line 38)
- self._setNumber [LOAD] (line 41)
- self._getString [LOAD] (line 44)
- self._setString [LOAD] (line 47)
- value.value [LOAD] (line 47)
- self._getBool [LOAD] (line 50)
- self._setBool [LOAD] (line 53)
- self._getString [LOAD] (line 56)
- self._setString [LOAD] (line 59)
- value.value [LOAD] (line 59)
- self._getReal [LOAD] (line 62)
- self._setReal [LOAD] (line 65)
- self._getString [LOAD] (line 68)
- self._setString [LOAD] (line 71)
- self._getString [LOAD] (line 74)
- self._setString [LOAD] (line 77)
- self._getString [LOAD] (line 80)
- self._setString [LOAD] (line 83)
- self._getArray [LOAD] (line 86)
- self._setArray [LOAD] (line 89)
- super()._initialize [LOAD] (line 96)
- self._addNumberProperty [LOAD] (line 97)
- self._addNumberProperty [LOAD] (line 98)
- self._addNumberProperty [LOAD] (line 99)
- self._addStringProperty [LOAD] (line 100)
- self._addBoolProperty [LOAD] (line 101)
- self._addStringProperty [LOAD] (line 102)
- self._addRealProperty [LOAD] (line 103)
- self._addStringProperty [LOAD] (line 104)
- self._addStringProperty [LOAD] (line 105)
- self._addStringProperty [LOAD] (line 106)
- self._addArrayProperty [LOAD] (line 107)

## Control flow and exception handling

- RETURN in NodeModel.getId (line 26)
- RETURN in NodeModel.getX (line 32)
- RETURN in NodeModel.getY (line 38)
- RETURN in NodeModel.getStatus (line 44)
- RETURN in NodeModel.getIsHintRequired (line 50)
- RETURN in NodeModel.getType (line 56)
- RETURN in NodeModel.getPrice (line 62)
- RETURN in NodeModel.getIconName (line 68)
- RETURN in NodeModel.getLocalizationName (line 74)
- RETURN in NodeModel.getVehicleName (line 80)
- RETURN in NodeModel.getCategories (line 86)
- RETURN in NodeModel.getCategoriesType (line 93)

## Name references

- super in NodeModel.__init__ (line 23)
- NodeModel in NodeModel.__init__ (line 23)
- self in NodeModel.__init__ (line 23)
- properties in NodeModel.__init__ (line 23)
- commands in NodeModel.__init__ (line 23)
- self in NodeModel.getId (line 26)
- self in NodeModel.setId (line 29)
- value in NodeModel.setId (line 29)
- self in NodeModel.getX (line 32)
- self in NodeModel.setX (line 35)
- value in NodeModel.setX (line 35)
- self in NodeModel.getY (line 38)
- self in NodeModel.setY (line 41)
- value in NodeModel.setY (line 41)
- Status in NodeModel.getStatus (line 44)
- self in NodeModel.getStatus (line 44)
- self in NodeModel.setStatus (line 47)
- value in NodeModel.setStatus (line 47)
- self in NodeModel.getIsHintRequired (line 50)
- self in NodeModel.setIsHintRequired (line 53)
- value in NodeModel.setIsHintRequired (line 53)
- Type in NodeModel.getType (line 56)
- self in NodeModel.getType (line 56)
- self in NodeModel.setType (line 59)
- value in NodeModel.setType (line 59)
- self in NodeModel.getPrice (line 62)
- self in NodeModel.setPrice (line 65)
- value in NodeModel.setPrice (line 65)
- self in NodeModel.getIconName (line 68)
- self in NodeModel.setIconName (line 71)
- value in NodeModel.setIconName (line 71)
- self in NodeModel.getLocalizationName (line 74)
- self in NodeModel.setLocalizationName (line 77)
- value in NodeModel.setLocalizationName (line 77)
- self in NodeModel.getVehicleName (line 80)
- self in NodeModel.setVehicleName (line 83)
- value in NodeModel.setVehicleName (line 83)
- self in NodeModel.getCategories (line 86)
- self in NodeModel.setCategories (line 89)
- value in NodeModel.setCategories (line 89)
- unicode in NodeModel.getCategoriesType (line 93)
- super in NodeModel._initialize (line 96)
- NodeModel in NodeModel._initialize (line 96)
- self in NodeModel._initialize (line 96)
- self in NodeModel._initialize (line 97)
- self in NodeModel._initialize (line 98)
- self in NodeModel._initialize (line 99)
- self in NodeModel._initialize (line 100)
- self in NodeModel._initialize (line 101)
- False in NodeModel._initialize (line 101)
- self in NodeModel._initialize (line 102)
- self in NodeModel._initialize (line 103)
- self in NodeModel._initialize (line 104)
- self in NodeModel._initialize (line 105)
- self in NodeModel._initialize (line 106)
- self in NodeModel._initialize (line 107)
- Array in NodeModel._initialize (line 107)
