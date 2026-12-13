# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_model.pyc
- Source type: loose
- Package: 
- SHA-1: f63704ef4fa883743009793ed20ab55d1f064fa8
- Status: **BYTECODE_DECOMPILED**
- Module: loot_box_compensation_tooltip_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- LootBoxCompensationTooltipModel — class (line 4)
  - Bases: ViewModel
- LootBoxCompensationTooltipModel.__slots__ — assignment (line 5)
- LootBoxCompensationTooltipModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=7); Num(n=0)
- LootBoxCompensationTooltipModel.getIconBefore — method (line 10)
  - Arguments: self
- LootBoxCompensationTooltipModel.setIconBefore — method (line 13)
  - Arguments: self; value
- LootBoxCompensationTooltipModel.getIconAfter — method (line 16)
  - Arguments: self
- LootBoxCompensationTooltipModel.setIconAfter — method (line 19)
  - Arguments: self; value
- LootBoxCompensationTooltipModel.getLabelBefore — method (line 22)
  - Arguments: self
- LootBoxCompensationTooltipModel.setLabelBefore — method (line 25)
  - Arguments: self; value
- LootBoxCompensationTooltipModel.getLabelAfter — method (line 28)
  - Arguments: self
- LootBoxCompensationTooltipModel.setLabelAfter — method (line 31)
  - Arguments: self; value
- LootBoxCompensationTooltipModel.getBonusName — method (line 34)
  - Arguments: self
- LootBoxCompensationTooltipModel.setBonusName — method (line 37)
  - Arguments: self; value
- LootBoxCompensationTooltipModel.getTooltipType — method (line 40)
  - Arguments: self
- LootBoxCompensationTooltipModel.setTooltipType — method (line 43)
  - Arguments: self; value
- LootBoxCompensationTooltipModel.getCountBefore — method (line 46)
  - Arguments: self
- LootBoxCompensationTooltipModel.setCountBefore — method (line 49)
  - Arguments: self; value
- LootBoxCompensationTooltipModel._initialize — method (line 52)
  - Arguments: self

## Imports and inheritance

- loot_box_compensation_tooltip_model -> frameworks.wulf (IMPORTS, line 2)
- loot_box_compensation_tooltip_model.LootBoxCompensationTooltipModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- LootBoxCompensationTooltipModel.__init__ -> super().__init__ (line 8)
- LootBoxCompensationTooltipModel.__init__ -> super (line 8)
- LootBoxCompensationTooltipModel.getIconBefore -> self._getString (line 11)
- LootBoxCompensationTooltipModel.setIconBefore -> self._setString (line 14)
- LootBoxCompensationTooltipModel.getIconAfter -> self._getString (line 17)
- LootBoxCompensationTooltipModel.setIconAfter -> self._setString (line 20)
- LootBoxCompensationTooltipModel.getLabelBefore -> self._getString (line 23)
- LootBoxCompensationTooltipModel.setLabelBefore -> self._setString (line 26)
- LootBoxCompensationTooltipModel.getLabelAfter -> self._getString (line 29)
- LootBoxCompensationTooltipModel.setLabelAfter -> self._setString (line 32)
- LootBoxCompensationTooltipModel.getBonusName -> self._getString (line 35)
- LootBoxCompensationTooltipModel.setBonusName -> self._setString (line 38)
- LootBoxCompensationTooltipModel.getTooltipType -> self._getString (line 41)
- LootBoxCompensationTooltipModel.setTooltipType -> self._setString (line 44)
- LootBoxCompensationTooltipModel.getCountBefore -> self._getNumber (line 47)
- LootBoxCompensationTooltipModel.setCountBefore -> self._setNumber (line 50)
- LootBoxCompensationTooltipModel._initialize -> super()._initialize (line 53)
- LootBoxCompensationTooltipModel._initialize -> super (line 53)
- LootBoxCompensationTooltipModel._initialize -> self._addStringProperty (line 54)
- LootBoxCompensationTooltipModel._initialize -> self._addStringProperty (line 55)
- LootBoxCompensationTooltipModel._initialize -> self._addStringProperty (line 56)
- LootBoxCompensationTooltipModel._initialize -> self._addStringProperty (line 57)
- LootBoxCompensationTooltipModel._initialize -> self._addStringProperty (line 58)
- LootBoxCompensationTooltipModel._initialize -> self._addStringProperty (line 59)
- LootBoxCompensationTooltipModel._initialize -> self._addNumberProperty (line 60)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- self._getString [LOAD] (line 17)
- self._setString [LOAD] (line 20)
- self._getString [LOAD] (line 23)
- self._setString [LOAD] (line 26)
- self._getString [LOAD] (line 29)
- self._setString [LOAD] (line 32)
- self._getString [LOAD] (line 35)
- self._setString [LOAD] (line 38)
- self._getString [LOAD] (line 41)
- self._setString [LOAD] (line 44)
- self._getNumber [LOAD] (line 47)
- self._setNumber [LOAD] (line 50)
- super()._initialize [LOAD] (line 53)
- self._addStringProperty [LOAD] (line 54)
- self._addStringProperty [LOAD] (line 55)
- self._addStringProperty [LOAD] (line 56)
- self._addStringProperty [LOAD] (line 57)
- self._addStringProperty [LOAD] (line 58)
- self._addStringProperty [LOAD] (line 59)
- self._addNumberProperty [LOAD] (line 60)

## Control flow and exception handling

- RETURN in LootBoxCompensationTooltipModel.getIconBefore (line 11)
- RETURN in LootBoxCompensationTooltipModel.getIconAfter (line 17)
- RETURN in LootBoxCompensationTooltipModel.getLabelBefore (line 23)
- RETURN in LootBoxCompensationTooltipModel.getLabelAfter (line 29)
- RETURN in LootBoxCompensationTooltipModel.getBonusName (line 35)
- RETURN in LootBoxCompensationTooltipModel.getTooltipType (line 41)
- RETURN in LootBoxCompensationTooltipModel.getCountBefore (line 47)

## Name references

- super in LootBoxCompensationTooltipModel.__init__ (line 8)
- LootBoxCompensationTooltipModel in LootBoxCompensationTooltipModel.__init__ (line 8)
- self in LootBoxCompensationTooltipModel.__init__ (line 8)
- properties in LootBoxCompensationTooltipModel.__init__ (line 8)
- commands in LootBoxCompensationTooltipModel.__init__ (line 8)
- self in LootBoxCompensationTooltipModel.getIconBefore (line 11)
- self in LootBoxCompensationTooltipModel.setIconBefore (line 14)
- value in LootBoxCompensationTooltipModel.setIconBefore (line 14)
- self in LootBoxCompensationTooltipModel.getIconAfter (line 17)
- self in LootBoxCompensationTooltipModel.setIconAfter (line 20)
- value in LootBoxCompensationTooltipModel.setIconAfter (line 20)
- self in LootBoxCompensationTooltipModel.getLabelBefore (line 23)
- self in LootBoxCompensationTooltipModel.setLabelBefore (line 26)
- value in LootBoxCompensationTooltipModel.setLabelBefore (line 26)
- self in LootBoxCompensationTooltipModel.getLabelAfter (line 29)
- self in LootBoxCompensationTooltipModel.setLabelAfter (line 32)
- value in LootBoxCompensationTooltipModel.setLabelAfter (line 32)
- self in LootBoxCompensationTooltipModel.getBonusName (line 35)
- self in LootBoxCompensationTooltipModel.setBonusName (line 38)
- value in LootBoxCompensationTooltipModel.setBonusName (line 38)
- self in LootBoxCompensationTooltipModel.getTooltipType (line 41)
- self in LootBoxCompensationTooltipModel.setTooltipType (line 44)
- value in LootBoxCompensationTooltipModel.setTooltipType (line 44)
- self in LootBoxCompensationTooltipModel.getCountBefore (line 47)
- self in LootBoxCompensationTooltipModel.setCountBefore (line 50)
- value in LootBoxCompensationTooltipModel.setCountBefore (line 50)
- super in LootBoxCompensationTooltipModel._initialize (line 53)
- LootBoxCompensationTooltipModel in LootBoxCompensationTooltipModel._initialize (line 53)
- self in LootBoxCompensationTooltipModel._initialize (line 53)
- self in LootBoxCompensationTooltipModel._initialize (line 54)
- self in LootBoxCompensationTooltipModel._initialize (line 55)
- self in LootBoxCompensationTooltipModel._initialize (line 56)
- self in LootBoxCompensationTooltipModel._initialize (line 57)
- self in LootBoxCompensationTooltipModel._initialize (line 58)
- self in LootBoxCompensationTooltipModel._initialize (line 59)
- self in LootBoxCompensationTooltipModel._initialize (line 60)
