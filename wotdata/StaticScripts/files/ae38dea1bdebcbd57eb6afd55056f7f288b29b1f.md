# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/platoon/button_model.pyc
- Source type: loose
- Package: 
- SHA-1: cb30d2d76bff25eeba5f49586cbb9cad4a33dd39
- Status: **BYTECODE_DECOMPILED**
- Module: button_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ButtonModel — class (line 4)
  - Bases: ViewModel
- ButtonModel.__slots__ — assignment (line 5)
- ButtonModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=6); Num(n=1)
- ButtonModel.getCaption — method (line 10)
  - Arguments: self
- ButtonModel.setCaption — method (line 13)
  - Arguments: self; value
- ButtonModel.getIsEnabled — method (line 16)
  - Arguments: self
- ButtonModel.setIsEnabled — method (line 19)
  - Arguments: self; value
- ButtonModel.getDescription — method (line 22)
  - Arguments: self
- ButtonModel.setDescription — method (line 25)
  - Arguments: self; value
- ButtonModel.getHasTooltip — method (line 28)
  - Arguments: self
- ButtonModel.setHasTooltip — method (line 31)
  - Arguments: self; value
- ButtonModel.getText — method (line 34)
  - Arguments: self
- ButtonModel.setText — method (line 37)
  - Arguments: self; value
- ButtonModel.getTooltipCaption — method (line 40)
  - Arguments: self
- ButtonModel.setTooltipCaption — method (line 43)
  - Arguments: self; value
- ButtonModel._initialize — method (line 46)
  - Arguments: self

## Imports and inheritance

- button_model -> frameworks.wulf (IMPORTS, line 2)
- button_model.ButtonModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- ButtonModel.__init__ -> super().__init__ (line 8)
- ButtonModel.__init__ -> super (line 8)
- ButtonModel.getCaption -> self._getString (line 11)
- ButtonModel.setCaption -> self._setString (line 14)
- ButtonModel.getIsEnabled -> self._getBool (line 17)
- ButtonModel.setIsEnabled -> self._setBool (line 20)
- ButtonModel.getDescription -> self._getString (line 23)
- ButtonModel.setDescription -> self._setString (line 26)
- ButtonModel.getHasTooltip -> self._getBool (line 29)
- ButtonModel.setHasTooltip -> self._setBool (line 32)
- ButtonModel.getText -> self._getString (line 35)
- ButtonModel.setText -> self._setString (line 38)
- ButtonModel.getTooltipCaption -> self._getString (line 41)
- ButtonModel.setTooltipCaption -> self._setString (line 44)
- ButtonModel._initialize -> super()._initialize (line 47)
- ButtonModel._initialize -> super (line 47)
- ButtonModel._initialize -> self._addStringProperty (line 48)
- ButtonModel._initialize -> self._addBoolProperty (line 49)
- ButtonModel._initialize -> self._addStringProperty (line 50)
- ButtonModel._initialize -> self._addBoolProperty (line 51)
- ButtonModel._initialize -> self._addStringProperty (line 52)
- ButtonModel._initialize -> self._addStringProperty (line 53)
- ButtonModel._initialize -> self._addCommand (line 54)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- self._getBool [LOAD] (line 17)
- self._setBool [LOAD] (line 20)
- self._getString [LOAD] (line 23)
- self._setString [LOAD] (line 26)
- self._getBool [LOAD] (line 29)
- self._setBool [LOAD] (line 32)
- self._getString [LOAD] (line 35)
- self._setString [LOAD] (line 38)
- self._getString [LOAD] (line 41)
- self._setString [LOAD] (line 44)
- super()._initialize [LOAD] (line 47)
- self._addStringProperty [LOAD] (line 48)
- self._addBoolProperty [LOAD] (line 49)
- self._addStringProperty [LOAD] (line 50)
- self._addBoolProperty [LOAD] (line 51)
- self._addStringProperty [LOAD] (line 52)
- self._addStringProperty [LOAD] (line 53)
- self.onClick [STORE] (line 54)
- self._addCommand [LOAD] (line 54)

## Control flow and exception handling

- RETURN in ButtonModel.getCaption (line 11)
- RETURN in ButtonModel.getIsEnabled (line 17)
- RETURN in ButtonModel.getDescription (line 23)
- RETURN in ButtonModel.getHasTooltip (line 29)
- RETURN in ButtonModel.getText (line 35)
- RETURN in ButtonModel.getTooltipCaption (line 41)
- ATTRIBUTE_ASSIGNMENT in ButtonModel._initialize (line 54)

## Name references

- super in ButtonModel.__init__ (line 8)
- ButtonModel in ButtonModel.__init__ (line 8)
- self in ButtonModel.__init__ (line 8)
- properties in ButtonModel.__init__ (line 8)
- commands in ButtonModel.__init__ (line 8)
- self in ButtonModel.getCaption (line 11)
- self in ButtonModel.setCaption (line 14)
- value in ButtonModel.setCaption (line 14)
- self in ButtonModel.getIsEnabled (line 17)
- self in ButtonModel.setIsEnabled (line 20)
- value in ButtonModel.setIsEnabled (line 20)
- self in ButtonModel.getDescription (line 23)
- self in ButtonModel.setDescription (line 26)
- value in ButtonModel.setDescription (line 26)
- self in ButtonModel.getHasTooltip (line 29)
- self in ButtonModel.setHasTooltip (line 32)
- value in ButtonModel.setHasTooltip (line 32)
- self in ButtonModel.getText (line 35)
- self in ButtonModel.setText (line 38)
- value in ButtonModel.setText (line 38)
- self in ButtonModel.getTooltipCaption (line 41)
- self in ButtonModel.setTooltipCaption (line 44)
- value in ButtonModel.setTooltipCaption (line 44)
- super in ButtonModel._initialize (line 47)
- ButtonModel in ButtonModel._initialize (line 47)
- self in ButtonModel._initialize (line 47)
- self in ButtonModel._initialize (line 48)
- self in ButtonModel._initialize (line 49)
- True in ButtonModel._initialize (line 49)
- self in ButtonModel._initialize (line 50)
- self in ButtonModel._initialize (line 51)
- True in ButtonModel._initialize (line 51)
- self in ButtonModel._initialize (line 52)
- self in ButtonModel._initialize (line 53)
- self in ButtonModel._initialize (line 54)
- self in ButtonModel._initialize (line 54)
