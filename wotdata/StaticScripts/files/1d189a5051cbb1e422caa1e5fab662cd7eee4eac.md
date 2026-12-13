# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/style_preset_model.py
- Source type: loose
- Package: 
- SHA-1: 0534297c2c300fac4cde7b245ce13840e79ab4da
- Status: **SOURCE_PARSED**
- Module: style_preset_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- StylePresetModel — class (line 4)
  - Bases: PresetModel
- StylePresetModel.__slots__ — assignment (line 5)
- StylePresetModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=8); Num(n=0)
- StylePresetModel.getName — method (line 10)
  - Arguments: self
- StylePresetModel.setName — method (line 13)
  - Arguments: self; value
- StylePresetModel.getImage — method (line 16)
  - Arguments: self
- StylePresetModel.setImage — method (line 19)
  - Arguments: self; value
- StylePresetModel.getRentDuration — method (line 22)
  - Arguments: self
- StylePresetModel.setRentDuration — method (line 25)
  - Arguments: self; value
- StylePresetModel._initialize — method (line 28)
  - Arguments: self

## Imports and inheritance

- style_preset_model -> gui.impl.gen.view_models.views.lobby.easy_tank_equip.common.preset_model (IMPORTS, line 2)
- style_preset_model.StylePresetModel -> PresetModel (INHERITS, line 4)

## Function and method calls

- StylePresetModel.__init__ -> super().__init__ (line 8)
- StylePresetModel.__init__ -> super (line 8)
- StylePresetModel.getName -> self._getString (line 11)
- StylePresetModel.setName -> self._setString (line 14)
- StylePresetModel.getImage -> self._getString (line 17)
- StylePresetModel.setImage -> self._setString (line 20)
- StylePresetModel.getRentDuration -> self._getNumber (line 23)
- StylePresetModel.setRentDuration -> self._setNumber (line 26)
- StylePresetModel._initialize -> super()._initialize (line 29)
- StylePresetModel._initialize -> super (line 29)
- StylePresetModel._initialize -> self._addStringProperty (line 30)
- StylePresetModel._initialize -> self._addStringProperty (line 31)
- StylePresetModel._initialize -> self._addNumberProperty (line 32)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- self._getString [LOAD] (line 17)
- self._setString [LOAD] (line 20)
- self._getNumber [LOAD] (line 23)
- self._setNumber [LOAD] (line 26)
- super()._initialize [LOAD] (line 29)
- self._addStringProperty [LOAD] (line 30)
- self._addStringProperty [LOAD] (line 31)
- self._addNumberProperty [LOAD] (line 32)

## Control flow and exception handling

- RETURN in StylePresetModel.getName (line 11)
- RETURN in StylePresetModel.getImage (line 17)
- RETURN in StylePresetModel.getRentDuration (line 23)

## Name references

- super in StylePresetModel.__init__ (line 8)
- StylePresetModel in StylePresetModel.__init__ (line 8)
- self in StylePresetModel.__init__ (line 8)
- properties in StylePresetModel.__init__ (line 8)
- commands in StylePresetModel.__init__ (line 8)
- self in StylePresetModel.getName (line 11)
- self in StylePresetModel.setName (line 14)
- value in StylePresetModel.setName (line 14)
- self in StylePresetModel.getImage (line 17)
- self in StylePresetModel.setImage (line 20)
- value in StylePresetModel.setImage (line 20)
- self in StylePresetModel.getRentDuration (line 23)
- self in StylePresetModel.setRentDuration (line 26)
- value in StylePresetModel.setRentDuration (line 26)
- super in StylePresetModel._initialize (line 29)
- StylePresetModel in StylePresetModel._initialize (line 29)
- self in StylePresetModel._initialize (line 29)
- self in StylePresetModel._initialize (line 30)
- self in StylePresetModel._initialize (line 31)
- self in StylePresetModel._initialize (line 32)
