# Static script analysis

- Source: scripts/client/gui/game_control/extension_stubs/comp7_light_controller.pyc
- Source type: loose
- Package: 
- SHA-1: 58691f15eee79223be770fc7a7df78f2f6b585bf
- Status: **BYTECODE_DECOMPILED**
- Module: comp7_light_controller

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- Comp7LightController — class (line 7)
  - Bases: IComp7LightController
- Comp7LightController.__init__ — method (line 9)
  - Arguments: self
- Comp7LightController.__init__.em — assignment (line 11)
- Comp7LightController.isBanned — property (line 16)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- Comp7LightController.isOffline — property (line 20)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- Comp7LightController.battleModifiers — property (line 24)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- Comp7LightController.fini — method (line 28)
  - Arguments: self
- Comp7LightController.isBattlesPossible — method (line 32)
  - Arguments: self
- Comp7LightController.isInPrimeTime — method (line 35)
  - Arguments: self
- Comp7LightController.isNotSet — method (line 38)
  - Arguments: self; now; peripheryID
  - Defaults: Name(id='None', ctx=Load()); Name(id='None', ctx=Load())
- Comp7LightController.isWithinSeasonTime — method (line 41)
  - Arguments: self; seasonID
- Comp7LightController.hasAnySeason — method (line 44)
  - Arguments: self
- Comp7LightController.hasAvailablePrimeTimeServers — method (line 47)
  - Arguments: self; now
  - Defaults: Name(id='None', ctx=Load())
- Comp7LightController.hasConfiguredPrimeTimeServers — method (line 50)
  - Arguments: self; now
  - Defaults: Name(id='None', ctx=Load())
- Comp7LightController.hasPrimeTimesLeftForCurrentCycle — method (line 53)
  - Arguments: self
- Comp7LightController.hasPrimeTimesPassedForCurrentCycle — method (line 56)
  - Arguments: self
- Comp7LightController.getClosestStateChangeTime — method (line 59)
  - Arguments: self; now
  - Defaults: Name(id='None', ctx=Load())
- Comp7LightController.getCurrentCycleID — method (line 62)
  - Arguments: self
- Comp7LightController.getCurrentCycleInfo — method (line 65)
  - Arguments: self
- Comp7LightController.getCurrentSeason — method (line 68)
  - Arguments: self; now; includePreannounced
  - Defaults: Name(id='None', ctx=Load()); Name(id='False', ctx=Load())
- Comp7LightController.getCurrentOrNextActiveCycleNumber — method (line 71)
  - Arguments: self; season
- Comp7LightController.getEventEndTimestamp — method (line 74)
  - Arguments: self
- Comp7LightController.getModeSettings — method (line 77)
  - Arguments: self
- Comp7LightController.getNextSeason — method (line 80)
  - Arguments: self; now
  - Defaults: Name(id='None', ctx=Load())
- Comp7LightController.getPeriodInfo — method (line 83)
  - Arguments: self; now; peripheryID
  - Defaults: Name(id='None', ctx=Load()); Name(id='None', ctx=Load())
- Comp7LightController.getPrimeTimes — method (line 86)
  - Arguments: self
- Comp7LightController.getPrimeTimesForDay — method (line 89)
  - Arguments: self; selectedTime; groupIdentical
  - Defaults: Name(id='False', ctx=Load())
- Comp7LightController.getPrimeTimeStatus — method (line 92)
  - Arguments: self; now; peripheryID
  - Defaults: Name(id='None', ctx=Load()); Name(id='None', ctx=Load())
- Comp7LightController.getPreviousSeason — method (line 95)
  - Arguments: self; now
  - Defaults: Name(id='None', ctx=Load())
- Comp7LightController.getSeason — method (line 98)
  - Arguments: self; seasonID
- Comp7LightController.getSeasonsPassed — method (line 101)
  - Arguments: self; now
  - Defaults: Name(id='None', ctx=Load())
- Comp7LightController.getAllSeasons — method (line 104)
  - Arguments: self
- Comp7LightController.getTimer — method (line 107)
  - Arguments: self; now; peripheryID
  - Defaults: Name(id='None', ctx=Load()); Name(id='None', ctx=Load())
- Comp7LightController.getLeftTimeToPrimeTimesEnd — method (line 110)
  - Arguments: self; now
  - Defaults: Name(id='None', ctx=Load())
- Comp7LightController.getQuestsTimerLeft — method (line 113)
  - Arguments: self
- Comp7LightController.isEnabled — method (line 116)
  - Arguments: self
- Comp7LightController.isFrozen — method (line 119)
  - Arguments: self
- Comp7LightController.isAvailable — method (line 122)
  - Arguments: self
- Comp7LightController.isSuitableVehicle — method (line 125)
  - Arguments: self; vehicle
- Comp7LightController.hasSuitableVehicles — method (line 128)
  - Arguments: self
- Comp7LightController.isModePrbActive — method (line 131)
  - Arguments: self
- Comp7LightController.isProgressionActive — method (line 134)
  - Arguments: self
- Comp7LightController.vehicleIsAvailableForBuy — method (line 137)
  - Arguments: self
- Comp7LightController.vehicleIsAvailableForRestore — method (line 140)
  - Arguments: self
- Comp7LightController.getPreannouncedSeason — method (line 143)
  - Arguments: self
- Comp7LightController.getRoleEquipmentKey — method (line 146)
  - Arguments: self; vehType
- Comp7LightController.getRoleEquipment — method (line 149)
  - Arguments: self; roleName
- Comp7LightController.getEquipmentStartLevel — method (line 152)
  - Arguments: self; roleName
- Comp7LightController.getRoleEquipmentOverrides — method (line 155)
  - Arguments: self; roleName
- Comp7LightController.getPoiEquipmentOverrides — method (line 158)
  - Arguments: self; poiName
- Comp7LightController.isBattleModifiersAvailable — method (line 161)
  - Arguments: self

## Imports and inheritance

- comp7_light_controller -> __future__ (IMPORTS, line 2)
- comp7_light_controller -> Event (IMPORTS, line 3)
- comp7_light_controller -> skeletons.gui.game_control (IMPORTS, line 4)
- comp7_light_controller -> gui.periodic_battles.models (IMPORTS, line 5)
- comp7_light_controller.Comp7LightController -> IComp7LightController (INHERITS, line 7)

## Function and method calls

- Comp7LightController.__init__ -> super().__init__ (line 10)
- Comp7LightController.__init__ -> super (line 10)
- Comp7LightController.__init__ -> Event.EventManager (line 11)
- Comp7LightController.__init__ -> Event.Event (line 12)
- Comp7LightController.__init__ -> Event.Event (line 13)
- Comp7LightController.__init__ -> Event.Event (line 14)
- Comp7LightController.fini -> self.__eventsManager.clear (line 29)
- Comp7LightController.fini -> super().fini (line 30)
- Comp7LightController.fini -> super (line 30)

## Attribute access

- super().__init__ [LOAD] (line 10)
- self.__eventsManager [STORE] (line 11)
- Event.EventManager [LOAD] (line 11)
- self.onStatusUpdated [STORE] (line 12)
- Event.Event [LOAD] (line 12)
- self.onStatusTick [STORE] (line 13)
- Event.Event [LOAD] (line 13)
- self.onComp7LightConfigChanged [STORE] (line 14)
- Event.Event [LOAD] (line 14)
- self.__eventsManager.clear [LOAD] (line 29)
- self.__eventsManager [LOAD] (line 29)
- super().fini [LOAD] (line 30)
- PrimeTimeStatus.NOT_SET [LOAD] (line 93)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in Comp7LightController.__init__ (line 11)
- ATTRIBUTE_ASSIGNMENT in Comp7LightController.__init__ (line 12)
- ATTRIBUTE_ASSIGNMENT in Comp7LightController.__init__ (line 13)
- ATTRIBUTE_ASSIGNMENT in Comp7LightController.__init__ (line 14)
- RETURN in Comp7LightController.isBanned (line 18)
- RETURN in Comp7LightController.isOffline (line 22)
- RETURN in Comp7LightController.battleModifiers (line 26)
- RETURN in Comp7LightController.isBattlesPossible (line 33)
- RETURN in Comp7LightController.isInPrimeTime (line 36)
- RETURN in Comp7LightController.isNotSet (line 39)
- RETURN in Comp7LightController.isWithinSeasonTime (line 42)
- RETURN in Comp7LightController.hasAnySeason (line 45)
- RETURN in Comp7LightController.hasAvailablePrimeTimeServers (line 48)
- RETURN in Comp7LightController.hasConfiguredPrimeTimeServers (line 51)
- RETURN in Comp7LightController.hasPrimeTimesLeftForCurrentCycle (line 54)
- RETURN in Comp7LightController.hasPrimeTimesPassedForCurrentCycle (line 57)
- RETURN in Comp7LightController.getClosestStateChangeTime (line 60)
- RETURN in Comp7LightController.getCurrentCycleID (line 63)
- RETURN in Comp7LightController.getCurrentCycleInfo (line 66)
- RETURN in Comp7LightController.getCurrentSeason (line 69)
- RETURN in Comp7LightController.getCurrentOrNextActiveCycleNumber (line 72)
- RETURN in Comp7LightController.getEventEndTimestamp (line 75)
- RETURN in Comp7LightController.getModeSettings (line 78)
- RETURN in Comp7LightController.getNextSeason (line 81)
- RETURN in Comp7LightController.getPeriodInfo (line 84)
- RETURN in Comp7LightController.getPrimeTimes (line 87)
- RETURN in Comp7LightController.getPrimeTimesForDay (line 90)
- RETURN in Comp7LightController.getPrimeTimeStatus (line 93)
- RETURN in Comp7LightController.getPreviousSeason (line 96)
- RETURN in Comp7LightController.getSeason (line 99)
- RETURN in Comp7LightController.getSeasonsPassed (line 102)
- RETURN in Comp7LightController.getAllSeasons (line 105)
- RETURN in Comp7LightController.getTimer (line 108)
- RETURN in Comp7LightController.getLeftTimeToPrimeTimesEnd (line 111)
- RETURN in Comp7LightController.getQuestsTimerLeft (line 114)
- RETURN in Comp7LightController.isEnabled (line 117)
- RETURN in Comp7LightController.isFrozen (line 120)
- RETURN in Comp7LightController.isAvailable (line 123)
- RETURN in Comp7LightController.isSuitableVehicle (line 126)
- RETURN in Comp7LightController.hasSuitableVehicles (line 129)
- RETURN in Comp7LightController.isModePrbActive (line 132)
- RETURN in Comp7LightController.isProgressionActive (line 135)
- RETURN in Comp7LightController.vehicleIsAvailableForBuy (line 138)
- RETURN in Comp7LightController.vehicleIsAvailableForRestore (line 141)
- RETURN in Comp7LightController.getPreannouncedSeason (line 144)
- RETURN in Comp7LightController.getRoleEquipmentKey (line 147)
- RETURN in Comp7LightController.getRoleEquipment (line 150)
- RETURN in Comp7LightController.getEquipmentStartLevel (line 153)
- RETURN in Comp7LightController.getRoleEquipmentOverrides (line 156)
- RETURN in Comp7LightController.getPoiEquipmentOverrides (line 159)
- RETURN in Comp7LightController.isBattleModifiersAvailable (line 162)

## Name references

- super in Comp7LightController.__init__ (line 10)
- Comp7LightController in Comp7LightController.__init__ (line 10)
- self in Comp7LightController.__init__ (line 10)
- self in Comp7LightController.__init__ (line 11)
- Event in Comp7LightController.__init__ (line 11)
- self in Comp7LightController.__init__ (line 12)
- Event in Comp7LightController.__init__ (line 12)
- em in Comp7LightController.__init__ (line 12)
- self in Comp7LightController.__init__ (line 13)
- Event in Comp7LightController.__init__ (line 13)
- em in Comp7LightController.__init__ (line 13)
- self in Comp7LightController.__init__ (line 14)
- Event in Comp7LightController.__init__ (line 14)
- em in Comp7LightController.__init__ (line 14)
- False in Comp7LightController.isBanned (line 18)
- False in Comp7LightController.isOffline (line 22)
- self in Comp7LightController.fini (line 29)
- super in Comp7LightController.fini (line 30)
- Comp7LightController in Comp7LightController.fini (line 30)
- self in Comp7LightController.fini (line 30)
- False in Comp7LightController.isBattlesPossible (line 33)
- False in Comp7LightController.isInPrimeTime (line 36)
- True in Comp7LightController.isNotSet (line 39)
- False in Comp7LightController.isWithinSeasonTime (line 42)
- False in Comp7LightController.hasAnySeason (line 45)
- False in Comp7LightController.hasAvailablePrimeTimeServers (line 48)
- False in Comp7LightController.hasConfiguredPrimeTimeServers (line 51)
- False in Comp7LightController.hasPrimeTimesLeftForCurrentCycle (line 54)
- False in Comp7LightController.hasPrimeTimesPassedForCurrentCycle (line 57)
- None in Comp7LightController.getCurrentCycleID (line 63)
- None in Comp7LightController.getCurrentCycleInfo (line 66)
- False in Comp7LightController.getCurrentCycleInfo (line 66)
- None in Comp7LightController.getCurrentSeason (line 69)
- None in Comp7LightController.getEventEndTimestamp (line 75)
- None in Comp7LightController.getModeSettings (line 78)
- None in Comp7LightController.getNextSeason (line 81)
- None in Comp7LightController.getPeriodInfo (line 84)
- PrimeTimeStatus in Comp7LightController.getPrimeTimeStatus (line 93)
- False in Comp7LightController.getPrimeTimeStatus (line 93)
- None in Comp7LightController.getPreviousSeason (line 96)
- None in Comp7LightController.getSeason (line 99)
- False in Comp7LightController.isEnabled (line 117)
- True in Comp7LightController.isFrozen (line 120)
- False in Comp7LightController.isAvailable (line 123)
- False in Comp7LightController.isSuitableVehicle (line 126)
- False in Comp7LightController.hasSuitableVehicles (line 129)
- False in Comp7LightController.isModePrbActive (line 132)
- False in Comp7LightController.isProgressionActive (line 135)
- False in Comp7LightController.vehicleIsAvailableForBuy (line 138)
- False in Comp7LightController.vehicleIsAvailableForRestore (line 141)
- None in Comp7LightController.getPreannouncedSeason (line 144)
- None in Comp7LightController.getRoleEquipment (line 150)
- None in Comp7LightController.getEquipmentStartLevel (line 153)
- None in Comp7LightController.getRoleEquipmentOverrides (line 156)
- None in Comp7LightController.getPoiEquipmentOverrides (line 159)
- False in Comp7LightController.isBattleModifiersAvailable (line 162)
