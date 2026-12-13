# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.pyc
- Source type: loose
- Package: 
- SHA-1: 21816e574a1a64be7ea1f098ea3aec6cb0844bd9
- Status: **BYTECODE_DECOMPILED**
- Module: common_congrats_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- CommonCongratsViewModel — class (line 5)
  - Bases: ViewModel
- CommonCongratsViewModel.__slots__ — assignment (line 6)
- CommonCongratsViewModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=8); Num(n=3)
- CommonCongratsViewModel.getBackground — method (line 11)
  - Arguments: self
- CommonCongratsViewModel.setBackground — method (line 14)
  - Arguments: self; value
- CommonCongratsViewModel.getTitle — method (line 17)
  - Arguments: self
- CommonCongratsViewModel.setTitle — method (line 20)
  - Arguments: self; value
- CommonCongratsViewModel.getDescription — method (line 23)
  - Arguments: self
- CommonCongratsViewModel.setDescription — method (line 26)
  - Arguments: self; value
- CommonCongratsViewModel.getImage — method (line 29)
  - Arguments: self
- CommonCongratsViewModel.setImage — method (line 32)
  - Arguments: self; value
- CommonCongratsViewModel.getImageAlt — method (line 35)
  - Arguments: self
- CommonCongratsViewModel.setImageAlt — method (line 38)
  - Arguments: self; value
- CommonCongratsViewModel.getConfirmLbl — method (line 41)
  - Arguments: self
- CommonCongratsViewModel.setConfirmLbl — method (line 44)
  - Arguments: self; value
- CommonCongratsViewModel.getBackLbl — method (line 47)
  - Arguments: self
- CommonCongratsViewModel.setBackLbl — method (line 50)
  - Arguments: self; value
- CommonCongratsViewModel.getNeedReset — method (line 53)
  - Arguments: self
- CommonCongratsViewModel.setNeedReset — method (line 56)
  - Arguments: self; value
- CommonCongratsViewModel._initialize — method (line 59)
  - Arguments: self

## Imports and inheritance

- common_congrats_view_model -> frameworks.wulf (IMPORTS, line 2)
- common_congrats_view_model -> gui.impl.gen (IMPORTS, line 3)
- common_congrats_view_model.CommonCongratsViewModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- CommonCongratsViewModel.__init__ -> super().__init__ (line 9)
- CommonCongratsViewModel.__init__ -> super (line 9)
- CommonCongratsViewModel.getBackground -> self._getResource (line 12)
- CommonCongratsViewModel.setBackground -> self._setResource (line 15)
- CommonCongratsViewModel.getTitle -> self._getResource (line 18)
- CommonCongratsViewModel.setTitle -> self._setResource (line 21)
- CommonCongratsViewModel.getDescription -> self._getString (line 24)
- CommonCongratsViewModel.setDescription -> self._setString (line 27)
- CommonCongratsViewModel.getImage -> self._getString (line 30)
- CommonCongratsViewModel.setImage -> self._setString (line 33)
- CommonCongratsViewModel.getImageAlt -> self._getString (line 36)
- CommonCongratsViewModel.setImageAlt -> self._setString (line 39)
- CommonCongratsViewModel.getConfirmLbl -> self._getResource (line 42)
- CommonCongratsViewModel.setConfirmLbl -> self._setResource (line 45)
- CommonCongratsViewModel.getBackLbl -> self._getResource (line 48)
- CommonCongratsViewModel.setBackLbl -> self._setResource (line 51)
- CommonCongratsViewModel.getNeedReset -> self._getBool (line 54)
- CommonCongratsViewModel.setNeedReset -> self._setBool (line 57)
- CommonCongratsViewModel._initialize -> super()._initialize (line 60)
- CommonCongratsViewModel._initialize -> super (line 60)
- CommonCongratsViewModel._initialize -> self._addResourceProperty (line 61)
- CommonCongratsViewModel._initialize -> R.invalid (line 61)
- CommonCongratsViewModel._initialize -> self._addResourceProperty (line 62)
- CommonCongratsViewModel._initialize -> R.invalid (line 62)
- CommonCongratsViewModel._initialize -> self._addStringProperty (line 63)
- CommonCongratsViewModel._initialize -> self._addStringProperty (line 64)
- CommonCongratsViewModel._initialize -> self._addStringProperty (line 65)
- CommonCongratsViewModel._initialize -> self._addResourceProperty (line 66)
- CommonCongratsViewModel._initialize -> R.invalid (line 66)
- CommonCongratsViewModel._initialize -> self._addResourceProperty (line 67)
- CommonCongratsViewModel._initialize -> R.invalid (line 67)
- CommonCongratsViewModel._initialize -> self._addBoolProperty (line 68)
- CommonCongratsViewModel._initialize -> self._addCommand (line 69)
- CommonCongratsViewModel._initialize -> self._addCommand (line 70)
- CommonCongratsViewModel._initialize -> self._addCommand (line 71)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getResource [LOAD] (line 12)
- self._setResource [LOAD] (line 15)
- self._getResource [LOAD] (line 18)
- self._setResource [LOAD] (line 21)
- self._getString [LOAD] (line 24)
- self._setString [LOAD] (line 27)
- self._getString [LOAD] (line 30)
- self._setString [LOAD] (line 33)
- self._getString [LOAD] (line 36)
- self._setString [LOAD] (line 39)
- self._getResource [LOAD] (line 42)
- self._setResource [LOAD] (line 45)
- self._getResource [LOAD] (line 48)
- self._setResource [LOAD] (line 51)
- self._getBool [LOAD] (line 54)
- self._setBool [LOAD] (line 57)
- super()._initialize [LOAD] (line 60)
- self._addResourceProperty [LOAD] (line 61)
- R.invalid [LOAD] (line 61)
- self._addResourceProperty [LOAD] (line 62)
- R.invalid [LOAD] (line 62)
- self._addStringProperty [LOAD] (line 63)
- self._addStringProperty [LOAD] (line 64)
- self._addStringProperty [LOAD] (line 65)
- self._addResourceProperty [LOAD] (line 66)
- R.invalid [LOAD] (line 66)
- self._addResourceProperty [LOAD] (line 67)
- R.invalid [LOAD] (line 67)
- self._addBoolProperty [LOAD] (line 68)
- self.onCloseClick [STORE] (line 69)
- self._addCommand [LOAD] (line 69)
- self.onConfirmClick [STORE] (line 70)
- self._addCommand [LOAD] (line 70)
- self.onBackClick [STORE] (line 71)
- self._addCommand [LOAD] (line 71)

## Control flow and exception handling

- RETURN in CommonCongratsViewModel.getBackground (line 12)
- RETURN in CommonCongratsViewModel.getTitle (line 18)
- RETURN in CommonCongratsViewModel.getDescription (line 24)
- RETURN in CommonCongratsViewModel.getImage (line 30)
- RETURN in CommonCongratsViewModel.getImageAlt (line 36)
- RETURN in CommonCongratsViewModel.getConfirmLbl (line 42)
- RETURN in CommonCongratsViewModel.getBackLbl (line 48)
- RETURN in CommonCongratsViewModel.getNeedReset (line 54)
- ATTRIBUTE_ASSIGNMENT in CommonCongratsViewModel._initialize (line 69)
- ATTRIBUTE_ASSIGNMENT in CommonCongratsViewModel._initialize (line 70)
- ATTRIBUTE_ASSIGNMENT in CommonCongratsViewModel._initialize (line 71)

## Name references

- super in CommonCongratsViewModel.__init__ (line 9)
- CommonCongratsViewModel in CommonCongratsViewModel.__init__ (line 9)
- self in CommonCongratsViewModel.__init__ (line 9)
- properties in CommonCongratsViewModel.__init__ (line 9)
- commands in CommonCongratsViewModel.__init__ (line 9)
- self in CommonCongratsViewModel.getBackground (line 12)
- self in CommonCongratsViewModel.setBackground (line 15)
- value in CommonCongratsViewModel.setBackground (line 15)
- self in CommonCongratsViewModel.getTitle (line 18)
- self in CommonCongratsViewModel.setTitle (line 21)
- value in CommonCongratsViewModel.setTitle (line 21)
- self in CommonCongratsViewModel.getDescription (line 24)
- self in CommonCongratsViewModel.setDescription (line 27)
- value in CommonCongratsViewModel.setDescription (line 27)
- self in CommonCongratsViewModel.getImage (line 30)
- self in CommonCongratsViewModel.setImage (line 33)
- value in CommonCongratsViewModel.setImage (line 33)
- self in CommonCongratsViewModel.getImageAlt (line 36)
- self in CommonCongratsViewModel.setImageAlt (line 39)
- value in CommonCongratsViewModel.setImageAlt (line 39)
- self in CommonCongratsViewModel.getConfirmLbl (line 42)
- self in CommonCongratsViewModel.setConfirmLbl (line 45)
- value in CommonCongratsViewModel.setConfirmLbl (line 45)
- self in CommonCongratsViewModel.getBackLbl (line 48)
- self in CommonCongratsViewModel.setBackLbl (line 51)
- value in CommonCongratsViewModel.setBackLbl (line 51)
- self in CommonCongratsViewModel.getNeedReset (line 54)
- self in CommonCongratsViewModel.setNeedReset (line 57)
- value in CommonCongratsViewModel.setNeedReset (line 57)
- super in CommonCongratsViewModel._initialize (line 60)
- CommonCongratsViewModel in CommonCongratsViewModel._initialize (line 60)
- self in CommonCongratsViewModel._initialize (line 60)
- self in CommonCongratsViewModel._initialize (line 61)
- R in CommonCongratsViewModel._initialize (line 61)
- self in CommonCongratsViewModel._initialize (line 62)
- R in CommonCongratsViewModel._initialize (line 62)
- self in CommonCongratsViewModel._initialize (line 63)
- self in CommonCongratsViewModel._initialize (line 64)
- self in CommonCongratsViewModel._initialize (line 65)
- self in CommonCongratsViewModel._initialize (line 66)
- R in CommonCongratsViewModel._initialize (line 66)
- self in CommonCongratsViewModel._initialize (line 67)
- R in CommonCongratsViewModel._initialize (line 67)
- self in CommonCongratsViewModel._initialize (line 68)
- False in CommonCongratsViewModel._initialize (line 68)
- self in CommonCongratsViewModel._initialize (line 69)
- self in CommonCongratsViewModel._initialize (line 69)
- self in CommonCongratsViewModel._initialize (line 70)
- self in CommonCongratsViewModel._initialize (line 70)
- self in CommonCongratsViewModel._initialize (line 71)
- self in CommonCongratsViewModel._initialize (line 71)
