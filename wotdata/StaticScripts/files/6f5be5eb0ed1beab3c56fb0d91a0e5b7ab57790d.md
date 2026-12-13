# Static script analysis

- Source: scripts/common/goodies/GoodieTargets.py
- Source type: loose
- Package: 
- SHA-1: ea032968c34897612e01050a53a4af9ef3329a1b
- Status: **SOURCE_PARSED**
- Module: GoodieTargets

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- GoodieTarget — class (line 5)
  - Bases: object
- GoodieTarget.__init__ — method (line 7)
  - Arguments: self; targetID; limit
  - Defaults: Name(id='None', ctx=Load())
- GoodieTarget.targetID — property (line 11)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- GoodieTarget.limit — property (line 15)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- GoodieTarget.__hash__ — method (line 19)
  - Arguments: self
- GoodieTarget.__eq__ — method (line 22)
  - Arguments: self; other
- GoodieTarget.__ne__ — method (line 27)
  - Arguments: self; other
- GoodieTargetAvatar — class (line 31)
  - Bases: GoodieTarget
- GoodieTargetVehicle — class (line 35)
  - Bases: GoodieTarget
- HangarTarget — class (line 39)
  - Bases: GoodieTarget
- BuyPremiumAccount — class (line 43)
  - Bases: HangarTarget
- BuyPremiumAccount.__init__ — method (line 45)
  - Arguments: self; targetID; limit
  - Defaults: Name(id='None', ctx=Load())
- BuySlot — class (line 49)
  - Bases: HangarTarget
- BuySlot.__init__ — method (line 51)
  - Arguments: self; targetID; limit
  - Defaults: Name(id='None', ctx=Load()); Name(id='None', ctx=Load())
- PostBattle — class (line 55)
  - Bases: GoodieTargetVehicle
- PostBattle.__init__ — method (line 57)
  - Arguments: self; targetID; limit
  - Defaults: Name(id='None', ctx=Load()); Name(id='None', ctx=Load())
- BuyGoldTankmen — class (line 61)
  - Bases: HangarTarget
- BuyGoldTankmen.__init__ — method (line 63)
  - Arguments: self; targetID; limit
  - Defaults: Name(id='None', ctx=Load()); Name(id='None', ctx=Load())
- BuyVehicle — class (line 67)
  - Bases: HangarTarget
- BuyVehicle.__init__ — method (line 69)
  - Arguments: self; targetID; limit
  - Defaults: Name(id='None', ctx=Load())
- EpicMeta — class (line 73)
  - Bases: GoodieTargetAvatar
- EpicMeta.__init__ — method (line 75)
  - Arguments: self; targetID; limit
  - Defaults: Name(id='None', ctx=Load()); Name(id='None', ctx=Load())
- EpicPostBattle — class (line 79)
  - Bases: PostBattle
- DemountOptionalDevice — class (line 83)
  - Bases: HangarTarget
- DropSkill — class (line 87)
  - Bases: GoodieTarget
- XpTransfer — class (line 91)
  - Bases: GoodieTarget
- BuyPet — class (line 95)
  - Bases: GoodieTarget
- GoodieTargetType — assignment (line 99)

## Imports and inheritance

- GoodieTargets -> __future__ (IMPORTS, line 2)
- GoodieTargets -> typing (IMPORTS, line 3)
- GoodieTargets.GoodieTarget -> object (INHERITS, line 5)
- GoodieTargets.GoodieTargetAvatar -> GoodieTarget (INHERITS, line 31)
- GoodieTargets.GoodieTargetVehicle -> GoodieTarget (INHERITS, line 35)
- GoodieTargets.HangarTarget -> GoodieTarget (INHERITS, line 39)
- GoodieTargets.BuyPremiumAccount -> HangarTarget (INHERITS, line 43)
- GoodieTargets.BuySlot -> HangarTarget (INHERITS, line 49)
- GoodieTargets.PostBattle -> GoodieTargetVehicle (INHERITS, line 55)
- GoodieTargets.BuyGoldTankmen -> HangarTarget (INHERITS, line 61)
- GoodieTargets.BuyVehicle -> HangarTarget (INHERITS, line 67)
- GoodieTargets.EpicMeta -> GoodieTargetAvatar (INHERITS, line 73)
- GoodieTargets.EpicPostBattle -> PostBattle (INHERITS, line 79)
- GoodieTargets.DemountOptionalDevice -> HangarTarget (INHERITS, line 83)
- GoodieTargets.DropSkill -> GoodieTarget (INHERITS, line 87)
- GoodieTargets.XpTransfer -> GoodieTarget (INHERITS, line 91)
- GoodieTargets.BuyPet -> GoodieTarget (INHERITS, line 95)

## Function and method calls

- GoodieTarget.__hash__ -> hash (line 20)
- GoodieTarget.__eq__ -> isinstance (line 23)
- GoodieTarget.__ne__ -> self.__eq__ (line 28)
- BuyPremiumAccount.__init__ -> super().__init__ (line 46)
- BuyPremiumAccount.__init__ -> super (line 46)
- BuySlot.__init__ -> super().__init__ (line 52)
- BuySlot.__init__ -> super (line 52)
- PostBattle.__init__ -> super().__init__ (line 58)
- PostBattle.__init__ -> super (line 58)
- BuyGoldTankmen.__init__ -> super().__init__ (line 64)
- BuyGoldTankmen.__init__ -> super (line 64)
- BuyVehicle.__init__ -> super().__init__ (line 70)
- BuyVehicle.__init__ -> super (line 70)
- EpicMeta.__init__ -> super().__init__ (line 76)
- EpicMeta.__init__ -> super (line 76)
- GoodieTargets -> TypeVar (line 99)

## Attribute access

- self._targetID [STORE] (line 8)
- self._limit [STORE] (line 9)
- self._targetID [LOAD] (line 13)
- self._limit [LOAD] (line 17)
- self._targetID [LOAD] (line 20)
- self.__class__ [LOAD] (line 23)
- self.targetID [LOAD] (line 24)
- other.targetID [LOAD] (line 24)
- self.limit [LOAD] (line 24)
- other.limit [LOAD] (line 24)
- self.__eq__ [LOAD] (line 28)
- super().__init__ [LOAD] (line 46)
- super().__init__ [LOAD] (line 52)
- super().__init__ [LOAD] (line 58)
- super().__init__ [LOAD] (line 64)
- super().__init__ [LOAD] (line 70)
- super().__init__ [LOAD] (line 76)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in GoodieTarget.__init__ (line 8)
- ATTRIBUTE_ASSIGNMENT in GoodieTarget.__init__ (line 9)
- RETURN in GoodieTarget.targetID (line 13)
- RETURN in GoodieTarget.limit (line 17)
- RETURN in GoodieTarget.__hash__ (line 20)
- IF in GoodieTarget.__eq__ (line 23)
- RETURN in GoodieTarget.__eq__ (line 24)
- RETURN in GoodieTarget.__eq__ (line 25)
- RETURN in GoodieTarget.__ne__ (line 28)

## Name references

- self in GoodieTarget.__init__ (line 8)
- targetID in GoodieTarget.__init__ (line 8)
- self in GoodieTarget.__init__ (line 9)
- limit in GoodieTarget.__init__ (line 9)
- self in GoodieTarget.targetID (line 13)
- self in GoodieTarget.limit (line 17)
- hash in GoodieTarget.__hash__ (line 20)
- self in GoodieTarget.__hash__ (line 20)
- isinstance in GoodieTarget.__eq__ (line 23)
- other in GoodieTarget.__eq__ (line 23)
- self in GoodieTarget.__eq__ (line 23)
- self in GoodieTarget.__eq__ (line 24)
- other in GoodieTarget.__eq__ (line 24)
- self in GoodieTarget.__eq__ (line 24)
- other in GoodieTarget.__eq__ (line 24)
- False in GoodieTarget.__eq__ (line 25)
- self in GoodieTarget.__ne__ (line 28)
- other in GoodieTarget.__ne__ (line 28)
- super in BuyPremiumAccount.__init__ (line 46)
- BuyPremiumAccount in BuyPremiumAccount.__init__ (line 46)
- self in BuyPremiumAccount.__init__ (line 46)
- targetID in BuyPremiumAccount.__init__ (line 46)
- limit in BuyPremiumAccount.__init__ (line 46)
- super in BuySlot.__init__ (line 52)
- BuySlot in BuySlot.__init__ (line 52)
- self in BuySlot.__init__ (line 52)
- targetID in BuySlot.__init__ (line 52)
- limit in BuySlot.__init__ (line 52)
- super in PostBattle.__init__ (line 58)
- PostBattle in PostBattle.__init__ (line 58)
- self in PostBattle.__init__ (line 58)
- targetID in PostBattle.__init__ (line 58)
- limit in PostBattle.__init__ (line 58)
- super in BuyGoldTankmen.__init__ (line 64)
- BuyGoldTankmen in BuyGoldTankmen.__init__ (line 64)
- self in BuyGoldTankmen.__init__ (line 64)
- targetID in BuyGoldTankmen.__init__ (line 64)
- limit in BuyGoldTankmen.__init__ (line 64)
- super in BuyVehicle.__init__ (line 70)
- BuyVehicle in BuyVehicle.__init__ (line 70)
- self in BuyVehicle.__init__ (line 70)
- targetID in BuyVehicle.__init__ (line 70)
- limit in BuyVehicle.__init__ (line 70)
- super in EpicMeta.__init__ (line 76)
- EpicMeta in EpicMeta.__init__ (line 76)
- self in EpicMeta.__init__ (line 76)
- targetID in EpicMeta.__init__ (line 76)
- limit in EpicMeta.__init__ (line 76)
- TypeVar in GoodieTargets (line 99)
- GoodieTarget in GoodieTargets (line 99)
