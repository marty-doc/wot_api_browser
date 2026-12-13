# Static script analysis

- Source: scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/tooltips/ability_tooltip_view_model.py
- Source type: loose
- Package: 
- SHA-1: c5ca4d8ecc5cf854d0c824038dbc0c7c3b7fb203
- Status: **SOURCE_PARSED**
- Module: ability_tooltip_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- AbilityType — class (line 5)
  - Bases: Enum
- AbilityType.ABILITY — assignment (line 6)
- AbilityType.GUN — assignment (line 7)
- AbilityTooltipViewModel — class (line 10)
  - Bases: ViewModel
- AbilityTooltipViewModel.__slots__ — assignment (line 11)
- AbilityTooltipViewModel.__init__ — method (line 13)
  - Arguments: self; properties; commands
  - Defaults: Num(n=7); Num(n=0)
- AbilityTooltipViewModel.getName — method (line 16)
  - Arguments: self
- AbilityTooltipViewModel.setName — method (line 19)
  - Arguments: self; value
- AbilityTooltipViewModel.getDescription — method (line 22)
  - Arguments: self
- AbilityTooltipViewModel.setDescription — method (line 25)
  - Arguments: self; value
- AbilityTooltipViewModel.getAbilityType — method (line 28)
  - Arguments: self
- AbilityTooltipViewModel.setAbilityType — method (line 31)
  - Arguments: self; value
- AbilityTooltipViewModel.getKeyString — method (line 34)
  - Arguments: self
- AbilityTooltipViewModel.setKeyString — method (line 37)
  - Arguments: self; value
- AbilityTooltipViewModel.getRadius — method (line 40)
  - Arguments: self
- AbilityTooltipViewModel.setRadius — method (line 43)
  - Arguments: self; value
- AbilityTooltipViewModel.getDuration — method (line 46)
  - Arguments: self
- AbilityTooltipViewModel.setDuration — method (line 49)
  - Arguments: self; value
- AbilityTooltipViewModel.getDebuffDuration — method (line 52)
  - Arguments: self
- AbilityTooltipViewModel.setDebuffDuration — method (line 55)
  - Arguments: self; value
- AbilityTooltipViewModel._initialize — method (line 58)
  - Arguments: self

## Imports and inheritance

- ability_tooltip_view_model -> enum (IMPORTS, line 2)
- ability_tooltip_view_model -> frameworks.wulf (IMPORTS, line 3)
- ability_tooltip_view_model.AbilityType -> Enum (INHERITS, line 5)
- ability_tooltip_view_model.AbilityTooltipViewModel -> ViewModel (INHERITS, line 10)

## Function and method calls

- AbilityTooltipViewModel.__init__ -> super().__init__ (line 14)
- AbilityTooltipViewModel.__init__ -> super (line 14)
- AbilityTooltipViewModel.getName -> self._getString (line 17)
- AbilityTooltipViewModel.setName -> self._setString (line 20)
- AbilityTooltipViewModel.getDescription -> self._getString (line 23)
- AbilityTooltipViewModel.setDescription -> self._setString (line 26)
- AbilityTooltipViewModel.getAbilityType -> AbilityType (line 29)
- AbilityTooltipViewModel.getAbilityType -> self._getString (line 29)
- AbilityTooltipViewModel.setAbilityType -> self._setString (line 32)
- AbilityTooltipViewModel.getKeyString -> self._getString (line 35)
- AbilityTooltipViewModel.setKeyString -> self._setString (line 38)
- AbilityTooltipViewModel.getRadius -> self._getNumber (line 41)
- AbilityTooltipViewModel.setRadius -> self._setNumber (line 44)
- AbilityTooltipViewModel.getDuration -> self._getNumber (line 47)
- AbilityTooltipViewModel.setDuration -> self._setNumber (line 50)
- AbilityTooltipViewModel.getDebuffDuration -> self._getNumber (line 53)
- AbilityTooltipViewModel.setDebuffDuration -> self._setNumber (line 56)
- AbilityTooltipViewModel._initialize -> super()._initialize (line 59)
- AbilityTooltipViewModel._initialize -> super (line 59)
- AbilityTooltipViewModel._initialize -> self._addStringProperty (line 60)
- AbilityTooltipViewModel._initialize -> self._addStringProperty (line 61)
- AbilityTooltipViewModel._initialize -> self._addStringProperty (line 62)
- AbilityTooltipViewModel._initialize -> self._addStringProperty (line 63)
- AbilityTooltipViewModel._initialize -> self._addNumberProperty (line 64)
- AbilityTooltipViewModel._initialize -> self._addNumberProperty (line 65)
- AbilityTooltipViewModel._initialize -> self._addNumberProperty (line 66)

## Attribute access

- super().__init__ [LOAD] (line 14)
- self._getString [LOAD] (line 17)
- self._setString [LOAD] (line 20)
- self._getString [LOAD] (line 23)
- self._setString [LOAD] (line 26)
- self._getString [LOAD] (line 29)
- self._setString [LOAD] (line 32)
- value.value [LOAD] (line 32)
- self._getString [LOAD] (line 35)
- self._setString [LOAD] (line 38)
- self._getNumber [LOAD] (line 41)
- self._setNumber [LOAD] (line 44)
- self._getNumber [LOAD] (line 47)
- self._setNumber [LOAD] (line 50)
- self._getNumber [LOAD] (line 53)
- self._setNumber [LOAD] (line 56)
- super()._initialize [LOAD] (line 59)
- self._addStringProperty [LOAD] (line 60)
- self._addStringProperty [LOAD] (line 61)
- self._addStringProperty [LOAD] (line 62)
- AbilityType.ABILITY.value [LOAD] (line 62)
- AbilityType.ABILITY [LOAD] (line 62)
- self._addStringProperty [LOAD] (line 63)
- self._addNumberProperty [LOAD] (line 64)
- self._addNumberProperty [LOAD] (line 65)
- self._addNumberProperty [LOAD] (line 66)

## Control flow and exception handling

- RETURN in AbilityTooltipViewModel.getName (line 17)
- RETURN in AbilityTooltipViewModel.getDescription (line 23)
- RETURN in AbilityTooltipViewModel.getAbilityType (line 29)
- RETURN in AbilityTooltipViewModel.getKeyString (line 35)
- RETURN in AbilityTooltipViewModel.getRadius (line 41)
- RETURN in AbilityTooltipViewModel.getDuration (line 47)
- RETURN in AbilityTooltipViewModel.getDebuffDuration (line 53)

## Name references

- super in AbilityTooltipViewModel.__init__ (line 14)
- AbilityTooltipViewModel in AbilityTooltipViewModel.__init__ (line 14)
- self in AbilityTooltipViewModel.__init__ (line 14)
- properties in AbilityTooltipViewModel.__init__ (line 14)
- commands in AbilityTooltipViewModel.__init__ (line 14)
- self in AbilityTooltipViewModel.getName (line 17)
- self in AbilityTooltipViewModel.setName (line 20)
- value in AbilityTooltipViewModel.setName (line 20)
- self in AbilityTooltipViewModel.getDescription (line 23)
- self in AbilityTooltipViewModel.setDescription (line 26)
- value in AbilityTooltipViewModel.setDescription (line 26)
- AbilityType in AbilityTooltipViewModel.getAbilityType (line 29)
- self in AbilityTooltipViewModel.getAbilityType (line 29)
- self in AbilityTooltipViewModel.setAbilityType (line 32)
- value in AbilityTooltipViewModel.setAbilityType (line 32)
- self in AbilityTooltipViewModel.getKeyString (line 35)
- self in AbilityTooltipViewModel.setKeyString (line 38)
- value in AbilityTooltipViewModel.setKeyString (line 38)
- self in AbilityTooltipViewModel.getRadius (line 41)
- self in AbilityTooltipViewModel.setRadius (line 44)
- value in AbilityTooltipViewModel.setRadius (line 44)
- self in AbilityTooltipViewModel.getDuration (line 47)
- self in AbilityTooltipViewModel.setDuration (line 50)
- value in AbilityTooltipViewModel.setDuration (line 50)
- self in AbilityTooltipViewModel.getDebuffDuration (line 53)
- self in AbilityTooltipViewModel.setDebuffDuration (line 56)
- value in AbilityTooltipViewModel.setDebuffDuration (line 56)
- super in AbilityTooltipViewModel._initialize (line 59)
- AbilityTooltipViewModel in AbilityTooltipViewModel._initialize (line 59)
- self in AbilityTooltipViewModel._initialize (line 59)
- self in AbilityTooltipViewModel._initialize (line 60)
- self in AbilityTooltipViewModel._initialize (line 61)
- self in AbilityTooltipViewModel._initialize (line 62)
- AbilityType in AbilityTooltipViewModel._initialize (line 62)
- self in AbilityTooltipViewModel._initialize (line 63)
- self in AbilityTooltipViewModel._initialize (line 64)
- self in AbilityTooltipViewModel._initialize (line 65)
- self in AbilityTooltipViewModel._initialize (line 66)
