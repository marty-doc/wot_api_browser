# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/guest_reward_item_model.py
- Source type: loose
- Package: 
- SHA-1: 96e0e2011fa4f6c5996bcd129120bffbe2fe017b
- Status: **SOURCE_PARSED**
- Module: guest_reward_item_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- GuestRewardItemModel — class (line 4)
  - Bases: IconBonusModel
- GuestRewardItemModel.__slots__ — assignment (line 5)
- GuestRewardItemModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=13); Num(n=0)
- GuestRewardItemModel.getIntCD — method (line 10)
  - Arguments: self
- GuestRewardItemModel.setIntCD — method (line 13)
  - Arguments: self; value
- GuestRewardItemModel.getHasNewActivity — method (line 16)
  - Arguments: self
- GuestRewardItemModel.setHasNewActivity — method (line 19)
  - Arguments: self; value
- GuestRewardItemModel.getIconSmall — method (line 22)
  - Arguments: self
- GuestRewardItemModel.setIconSmall — method (line 25)
  - Arguments: self; value
- GuestRewardItemModel.getIconBig — method (line 28)
  - Arguments: self
- GuestRewardItemModel.setIconBig — method (line 31)
  - Arguments: self; value
- GuestRewardItemModel._initialize — method (line 34)
  - Arguments: self

## Imports and inheritance

- guest_reward_item_model -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model (IMPORTS, line 2)
- guest_reward_item_model.GuestRewardItemModel -> IconBonusModel (INHERITS, line 4)

## Function and method calls

- GuestRewardItemModel.__init__ -> super().__init__ (line 8)
- GuestRewardItemModel.__init__ -> super (line 8)
- GuestRewardItemModel.getIntCD -> self._getNumber (line 11)
- GuestRewardItemModel.setIntCD -> self._setNumber (line 14)
- GuestRewardItemModel.getHasNewActivity -> self._getBool (line 17)
- GuestRewardItemModel.setHasNewActivity -> self._setBool (line 20)
- GuestRewardItemModel.getIconSmall -> self._getString (line 23)
- GuestRewardItemModel.setIconSmall -> self._setString (line 26)
- GuestRewardItemModel.getIconBig -> self._getString (line 29)
- GuestRewardItemModel.setIconBig -> self._setString (line 32)
- GuestRewardItemModel._initialize -> super()._initialize (line 35)
- GuestRewardItemModel._initialize -> super (line 35)
- GuestRewardItemModel._initialize -> self._addNumberProperty (line 36)
- GuestRewardItemModel._initialize -> self._addBoolProperty (line 37)
- GuestRewardItemModel._initialize -> self._addStringProperty (line 38)
- GuestRewardItemModel._initialize -> self._addStringProperty (line 39)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getNumber [LOAD] (line 11)
- self._setNumber [LOAD] (line 14)
- self._getBool [LOAD] (line 17)
- self._setBool [LOAD] (line 20)
- self._getString [LOAD] (line 23)
- self._setString [LOAD] (line 26)
- self._getString [LOAD] (line 29)
- self._setString [LOAD] (line 32)
- super()._initialize [LOAD] (line 35)
- self._addNumberProperty [LOAD] (line 36)
- self._addBoolProperty [LOAD] (line 37)
- self._addStringProperty [LOAD] (line 38)
- self._addStringProperty [LOAD] (line 39)

## Control flow and exception handling

- RETURN in GuestRewardItemModel.getIntCD (line 11)
- RETURN in GuestRewardItemModel.getHasNewActivity (line 17)
- RETURN in GuestRewardItemModel.getIconSmall (line 23)
- RETURN in GuestRewardItemModel.getIconBig (line 29)

## Name references

- super in GuestRewardItemModel.__init__ (line 8)
- GuestRewardItemModel in GuestRewardItemModel.__init__ (line 8)
- self in GuestRewardItemModel.__init__ (line 8)
- properties in GuestRewardItemModel.__init__ (line 8)
- commands in GuestRewardItemModel.__init__ (line 8)
- self in GuestRewardItemModel.getIntCD (line 11)
- self in GuestRewardItemModel.setIntCD (line 14)
- value in GuestRewardItemModel.setIntCD (line 14)
- self in GuestRewardItemModel.getHasNewActivity (line 17)
- self in GuestRewardItemModel.setHasNewActivity (line 20)
- value in GuestRewardItemModel.setHasNewActivity (line 20)
- self in GuestRewardItemModel.getIconSmall (line 23)
- self in GuestRewardItemModel.setIconSmall (line 26)
- value in GuestRewardItemModel.setIconSmall (line 26)
- self in GuestRewardItemModel.getIconBig (line 29)
- self in GuestRewardItemModel.setIconBig (line 32)
- value in GuestRewardItemModel.setIconBig (line 32)
- super in GuestRewardItemModel._initialize (line 35)
- GuestRewardItemModel in GuestRewardItemModel._initialize (line 35)
- self in GuestRewardItemModel._initialize (line 35)
- self in GuestRewardItemModel._initialize (line 36)
- self in GuestRewardItemModel._initialize (line 37)
- False in GuestRewardItemModel._initialize (line 37)
- self in GuestRewardItemModel._initialize (line 38)
- self in GuestRewardItemModel._initialize (line 39)
