# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/common/preset_model.py
- Source type: loose
- Package: 
- SHA-1: 1524f29953dc0bde345a31ab406f889a755d5111
- Status: **SOURCE_PARSED**
- Module: preset_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PresetDisableReason — class (line 6)
  - Bases: Enum
- PresetDisableReason.NONE — assignment (line 7)
- PresetDisableReason.DEMOUNT_NOT_POSSIBLE — assignment (line 8)
- PresetDisableReason.NOT_ENOUGH_BUNKS — assignment (line 9)
- PresetModel — class (line 12)
  - Bases: ViewModel
- PresetModel.__slots__ — assignment (line 13)
- PresetModel.__init__ — method (line 15)
  - Arguments: self; properties; commands
  - Defaults: Num(n=5); Num(n=0)
- PresetModel.price — property (line 18)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- PresetModel.getPriceType — staticmethod (line 22)
  - Decorators: Name(id='staticmethod', ctx=Load())
- PresetModel.getInstalled — method (line 26)
  - Arguments: self
- PresetModel.setInstalled — method (line 29)
  - Arguments: self; value
- PresetModel.getDisableReason — method (line 32)
  - Arguments: self
- PresetModel.setDisableReason — method (line 35)
  - Arguments: self; value
- PresetModel.getStoredItemsCount — method (line 38)
  - Arguments: self
- PresetModel.setStoredItemsCount — method (line 41)
  - Arguments: self; value
- PresetModel.getInstalledItemsCount — method (line 44)
  - Arguments: self
- PresetModel.setInstalledItemsCount — method (line 47)
  - Arguments: self; value
- PresetModel._initialize — method (line 50)
  - Arguments: self

## Imports and inheritance

- preset_model -> enum (IMPORTS, line 2)
- preset_model -> frameworks.wulf (IMPORTS, line 3)
- preset_model -> gui.impl.gen.view_models.common.price_model (IMPORTS, line 4)
- preset_model.PresetDisableReason -> Enum (INHERITS, line 6)
- preset_model.PresetModel -> ViewModel (INHERITS, line 12)

## Function and method calls

- PresetModel.__init__ -> super().__init__ (line 16)
- PresetModel.__init__ -> super (line 16)
- PresetModel.price -> self._getViewModel (line 20)
- PresetModel.getInstalled -> self._getBool (line 27)
- PresetModel.setInstalled -> self._setBool (line 30)
- PresetModel.getDisableReason -> PresetDisableReason (line 33)
- PresetModel.getDisableReason -> self._getString (line 33)
- PresetModel.setDisableReason -> self._setString (line 36)
- PresetModel.getStoredItemsCount -> self._getNumber (line 39)
- PresetModel.setStoredItemsCount -> self._setNumber (line 42)
- PresetModel.getInstalledItemsCount -> self._getNumber (line 45)
- PresetModel.setInstalledItemsCount -> self._setNumber (line 48)
- PresetModel._initialize -> super()._initialize (line 51)
- PresetModel._initialize -> super (line 51)
- PresetModel._initialize -> self._addViewModelProperty (line 52)
- PresetModel._initialize -> PriceModel (line 52)
- PresetModel._initialize -> self._addBoolProperty (line 53)
- PresetModel._initialize -> self._addStringProperty (line 54)
- PresetModel._initialize -> self._addNumberProperty (line 55)
- PresetModel._initialize -> self._addNumberProperty (line 56)

## Attribute access

- super().__init__ [LOAD] (line 16)
- self._getViewModel [LOAD] (line 20)
- self._getBool [LOAD] (line 27)
- self._setBool [LOAD] (line 30)
- self._getString [LOAD] (line 33)
- self._setString [LOAD] (line 36)
- value.value [LOAD] (line 36)
- self._getNumber [LOAD] (line 39)
- self._setNumber [LOAD] (line 42)
- self._getNumber [LOAD] (line 45)
- self._setNumber [LOAD] (line 48)
- super()._initialize [LOAD] (line 51)
- self._addViewModelProperty [LOAD] (line 52)
- self._addBoolProperty [LOAD] (line 53)
- self._addStringProperty [LOAD] (line 54)
- self._addNumberProperty [LOAD] (line 55)
- self._addNumberProperty [LOAD] (line 56)

## Control flow and exception handling

- RETURN in PresetModel.price (line 20)
- RETURN in PresetModel.getPriceType (line 24)
- RETURN in PresetModel.getInstalled (line 27)
- RETURN in PresetModel.getDisableReason (line 33)
- RETURN in PresetModel.getStoredItemsCount (line 39)
- RETURN in PresetModel.getInstalledItemsCount (line 45)

## Name references

- super in PresetModel.__init__ (line 16)
- PresetModel in PresetModel.__init__ (line 16)
- self in PresetModel.__init__ (line 16)
- properties in PresetModel.__init__ (line 16)
- commands in PresetModel.__init__ (line 16)
- self in PresetModel.price (line 20)
- PriceModel in PresetModel.getPriceType (line 24)
- self in PresetModel.getInstalled (line 27)
- self in PresetModel.setInstalled (line 30)
- value in PresetModel.setInstalled (line 30)
- PresetDisableReason in PresetModel.getDisableReason (line 33)
- self in PresetModel.getDisableReason (line 33)
- self in PresetModel.setDisableReason (line 36)
- value in PresetModel.setDisableReason (line 36)
- self in PresetModel.getStoredItemsCount (line 39)
- self in PresetModel.setStoredItemsCount (line 42)
- value in PresetModel.setStoredItemsCount (line 42)
- self in PresetModel.getInstalledItemsCount (line 45)
- self in PresetModel.setInstalledItemsCount (line 48)
- value in PresetModel.setInstalledItemsCount (line 48)
- super in PresetModel._initialize (line 51)
- PresetModel in PresetModel._initialize (line 51)
- self in PresetModel._initialize (line 51)
- self in PresetModel._initialize (line 52)
- PriceModel in PresetModel._initialize (line 52)
- self in PresetModel._initialize (line 53)
- False in PresetModel._initialize (line 53)
- self in PresetModel._initialize (line 54)
- self in PresetModel._initialize (line 55)
- self in PresetModel._initialize (line 56)
