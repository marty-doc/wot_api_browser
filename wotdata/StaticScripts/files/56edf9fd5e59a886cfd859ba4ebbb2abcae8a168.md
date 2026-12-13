# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/marathon/bonus_model.pyc
- Source type: loose
- Package: 
- SHA-1: 7c0e2cdaf1a35fbd620ca752343b737c99beebd8
- Status: **BYTECODE_DECOMPILED**
- Module: bonus_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BonusModel — class (line 4)
  - Bases: ViewModel
- BonusModel.__slots__ — assignment (line 5)
- BonusModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=6); Num(n=0)
- BonusModel.getName — method (line 10)
  - Arguments: self
- BonusModel.setName — method (line 13)
  - Arguments: self; value
- BonusModel.getIcon — method (line 16)
  - Arguments: self
- BonusModel.setIcon — method (line 19)
  - Arguments: self; value
- BonusModel.getLabel — method (line 22)
  - Arguments: self
- BonusModel.setLabel — method (line 25)
  - Arguments: self; value
- BonusModel.getTooltipId — method (line 28)
  - Arguments: self
- BonusModel.setTooltipId — method (line 31)
  - Arguments: self; value
- BonusModel.getOverlayType — method (line 34)
  - Arguments: self
- BonusModel.setOverlayType — method (line 37)
  - Arguments: self; value
- BonusModel.getDescription — method (line 40)
  - Arguments: self
- BonusModel.setDescription — method (line 43)
  - Arguments: self; value
- BonusModel._initialize — method (line 46)
  - Arguments: self

## Imports and inheritance

- bonus_model -> frameworks.wulf (IMPORTS, line 2)
- bonus_model.BonusModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- BonusModel.__init__ -> super().__init__ (line 8)
- BonusModel.__init__ -> super (line 8)
- BonusModel.getName -> self._getString (line 11)
- BonusModel.setName -> self._setString (line 14)
- BonusModel.getIcon -> self._getString (line 17)
- BonusModel.setIcon -> self._setString (line 20)
- BonusModel.getLabel -> self._getString (line 23)
- BonusModel.setLabel -> self._setString (line 26)
- BonusModel.getTooltipId -> self._getString (line 29)
- BonusModel.setTooltipId -> self._setString (line 32)
- BonusModel.getOverlayType -> self._getString (line 35)
- BonusModel.setOverlayType -> self._setString (line 38)
- BonusModel.getDescription -> self._getString (line 41)
- BonusModel.setDescription -> self._setString (line 44)
- BonusModel._initialize -> super()._initialize (line 47)
- BonusModel._initialize -> super (line 47)
- BonusModel._initialize -> self._addStringProperty (line 48)
- BonusModel._initialize -> self._addStringProperty (line 49)
- BonusModel._initialize -> self._addStringProperty (line 50)
- BonusModel._initialize -> self._addStringProperty (line 51)
- BonusModel._initialize -> self._addStringProperty (line 52)
- BonusModel._initialize -> self._addStringProperty (line 53)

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
- super()._initialize [LOAD] (line 47)
- self._addStringProperty [LOAD] (line 48)
- self._addStringProperty [LOAD] (line 49)
- self._addStringProperty [LOAD] (line 50)
- self._addStringProperty [LOAD] (line 51)
- self._addStringProperty [LOAD] (line 52)
- self._addStringProperty [LOAD] (line 53)

## Control flow and exception handling

- RETURN in BonusModel.getName (line 11)
- RETURN in BonusModel.getIcon (line 17)
- RETURN in BonusModel.getLabel (line 23)
- RETURN in BonusModel.getTooltipId (line 29)
- RETURN in BonusModel.getOverlayType (line 35)
- RETURN in BonusModel.getDescription (line 41)

## Name references

- super in BonusModel.__init__ (line 8)
- BonusModel in BonusModel.__init__ (line 8)
- self in BonusModel.__init__ (line 8)
- properties in BonusModel.__init__ (line 8)
- commands in BonusModel.__init__ (line 8)
- self in BonusModel.getName (line 11)
- self in BonusModel.setName (line 14)
- value in BonusModel.setName (line 14)
- self in BonusModel.getIcon (line 17)
- self in BonusModel.setIcon (line 20)
- value in BonusModel.setIcon (line 20)
- self in BonusModel.getLabel (line 23)
- self in BonusModel.setLabel (line 26)
- value in BonusModel.setLabel (line 26)
- self in BonusModel.getTooltipId (line 29)
- self in BonusModel.setTooltipId (line 32)
- value in BonusModel.setTooltipId (line 32)
- self in BonusModel.getOverlayType (line 35)
- self in BonusModel.setOverlayType (line 38)
- value in BonusModel.setOverlayType (line 38)
- self in BonusModel.getDescription (line 41)
- self in BonusModel.setDescription (line 44)
- value in BonusModel.setDescription (line 44)
- super in BonusModel._initialize (line 47)
- BonusModel in BonusModel._initialize (line 47)
- self in BonusModel._initialize (line 47)
- self in BonusModel._initialize (line 48)
- self in BonusModel._initialize (line 49)
- self in BonusModel._initialize (line 50)
- self in BonusModel._initialize (line 51)
- self in BonusModel._initialize (line 52)
- self in BonusModel._initialize (line 53)
