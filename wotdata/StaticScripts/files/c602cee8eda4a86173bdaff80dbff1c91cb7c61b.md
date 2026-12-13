# Static script analysis

- Source: scripts/client/battle_royale/gui/game_control/br_vo_controller.py
- Source type: loose
- Package: 
- SHA-1: 9dde82206a564260278d7aa867fc4e88a4a60452
- Status: **SOURCE_PARSED**
- Module: br_vo_controller

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _RU_REALMS — assignment (line 10)
- _SWITCH_RU — assignment (line 11)
- _SWITCH_RU_ON — assignment (line 12)
- _SWITCH_RU_OFF — assignment (line 13)
- _SWITCH_CN — assignment (line 14)
- _SWITCH_CHAR — assignment (line 15)
- _SWITCH_CHAR_FOR_NATIONS — assignment (line 16)
- BRVoiceOverController — class (line 25)
  - Bases: object
- BRVoiceOverController.__init__ — method (line 27)
  - Arguments: self
- BRVoiceOverController.init — method (line 31)
  - Arguments: self
- BRVoiceOverController.fini — method (line 34)
  - Arguments: self
- BRVoiceOverController.activate — method (line 37)
  - Arguments: self
- BRVoiceOverController.deactivate — method (line 42)
  - Arguments: self
- BRVoiceOverController.onAvatarBecomePlayer — method (line 45)
  - Arguments: self
- BRVoiceOverController.onAvatarBecomePlayer.avatar — assignment (line 46)
- BRVoiceOverController.onAvatarBecomePlayer.playerVehicle — assignment (line 47)
- BRVoiceOverController.__onVehicleEnterWorld — method (line 54)
  - Arguments: self; vehicle
- BRVoiceOverController.__updateBattleSwitches — method (line 59)
  - Arguments: self; vehicle
- BRVoiceOverController.__updateBattleSwitches.compactDescr — assignment (line 62)
- BRVoiceOverController.__compactDescrToSwitchValue — method (line 67)
  - Arguments: self; descr
- BRVoiceOverController.__compactDescrToSwitchValue.nationName — assignment (line 69)
- BRVoiceOverController.__isRuRealm — property (line 72)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- BRVoiceOverController.__switchRuValue — property (line 76)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())

## Imports and inheritance

- br_vo_controller -> __future__ (IMPORTS, line 2)
- br_vo_controller -> BigWorld (IMPORTS, line 3)
- br_vo_controller -> WWISE (IMPORTS, line 4)
- br_vo_controller -> nations (IMPORTS, line 5)
- br_vo_controller -> constants (IMPORTS, line 6)
- br_vo_controller -> gui.battle_control (IMPORTS, line 7)
- br_vo_controller -> items (IMPORTS, line 8)
- br_vo_controller -> helpers (IMPORTS, line 9)
- br_vo_controller.BRVoiceOverController -> object (INHERITS, line 25)

## Function and method calls

- BRVoiceOverController.__init__ -> super().__init__ (line 28)
- BRVoiceOverController.__init__ -> super (line 28)
- BRVoiceOverController.init -> WWISE.WW_setRealm (line 32)
- BRVoiceOverController.activate -> isPlayerAvatar (line 39)
- BRVoiceOverController.activate -> self.__updateBattleSwitches (line 40)
- BRVoiceOverController.activate -> BigWorld.player().getVehicleAttached (line 40)
- BRVoiceOverController.activate -> BigWorld.player (line 40)
- BRVoiceOverController.onAvatarBecomePlayer -> BigWorld.player (line 46)
- BRVoiceOverController.onAvatarBecomePlayer -> avatar.getVehicleAttached (line 47)
- BRVoiceOverController.onAvatarBecomePlayer -> self.__updateBattleSwitches (line 49)
- BRVoiceOverController.__onVehicleEnterWorld -> avatar_getter.getVehicleIDAttached (line 55)
- BRVoiceOverController.__onVehicleEnterWorld -> BigWorld.player (line 56)
- BRVoiceOverController.__onVehicleEnterWorld -> self.__updateBattleSwitches (line 57)
- BRVoiceOverController.__updateBattleSwitches -> WWISE.WW_setSwitch (line 63)
- BRVoiceOverController.__updateBattleSwitches -> self.__compactDescrToSwitchValue (line 63)
- BRVoiceOverController.__updateBattleSwitches -> WWISE.WW_setSwitch (line 64)
- BRVoiceOverController.__compactDescrToSwitchValue -> vehicles.parseIntCompactDescr (line 68)

## Attribute access

- super().__init__ [LOAD] (line 28)
- self.__isActive [STORE] (line 29)
- WWISE.WW_setRealm [LOAD] (line 32)
- self.__isActive [STORE] (line 38)
- self.__updateBattleSwitches [LOAD] (line 40)
- BigWorld.player().getVehicleAttached [LOAD] (line 40)
- BigWorld.player [LOAD] (line 40)
- self.__isActive [STORE] (line 43)
- BigWorld.player [LOAD] (line 46)
- avatar.getVehicleAttached [LOAD] (line 47)
- self.__updateBattleSwitches [LOAD] (line 49)
- avatar.onVehicleEnterWorld [STORE] (line 51)
- self.__onVehicleEnterWorld [LOAD] (line 51)
- vehicle.id [LOAD] (line 55)
- avatar_getter.getVehicleIDAttached [LOAD] (line 55)
- BigWorld.player().onVehicleEnterWorld [STORE] (line 56)
- BigWorld.player [LOAD] (line 56)
- self.__onVehicleEnterWorld [LOAD] (line 56)
- self.__updateBattleSwitches [LOAD] (line 57)
- self.__isActive [LOAD] (line 60)
- vehicle.typeDescriptor.type.compactDescr [LOAD] (line 62)
- vehicle.typeDescriptor.type [LOAD] (line 62)
- vehicle.typeDescriptor [LOAD] (line 62)
- WWISE.WW_setSwitch [LOAD] (line 63)
- self.__compactDescrToSwitchValue [LOAD] (line 63)
- WWISE.WW_setSwitch [LOAD] (line 64)
- self.__switchRuValue [LOAD] (line 64)
- vehicles.parseIntCompactDescr [LOAD] (line 68)
- nations.NAMES [LOAD] (line 69)
- self.__isRuRealm [LOAD] (line 80)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in BRVoiceOverController.__init__ (line 29)
- ATTRIBUTE_ASSIGNMENT in BRVoiceOverController.activate (line 38)
- IF in BRVoiceOverController.activate (line 39)
- ATTRIBUTE_ASSIGNMENT in BRVoiceOverController.deactivate (line 43)
- IF in BRVoiceOverController.onAvatarBecomePlayer (line 48)
- AUGMENTED_ASSIGNMENT in BRVoiceOverController.onAvatarBecomePlayer (line 51)
- RETURN in BRVoiceOverController.onAvatarBecomePlayer (line 52)
- IF in BRVoiceOverController.__onVehicleEnterWorld (line 55)
- AUGMENTED_ASSIGNMENT in BRVoiceOverController.__onVehicleEnterWorld (line 56)
- IF in BRVoiceOverController.__updateBattleSwitches (line 60)
- IF in BRVoiceOverController.__updateBattleSwitches (line 61)
- RETURN in BRVoiceOverController.__updateBattleSwitches (line 65)
- RETURN in BRVoiceOverController.__compactDescrToSwitchValue (line 70)
- RETURN in BRVoiceOverController.__isRuRealm (line 74)
- IF in BRVoiceOverController.__switchRuValue (line 78)
- RETURN in BRVoiceOverController.__switchRuValue (line 79)
- IF in BRVoiceOverController.__switchRuValue (line 80)
- RETURN in BRVoiceOverController.__switchRuValue (line 81)
- RETURN in BRVoiceOverController.__switchRuValue (line 82)

## Name references

- super in BRVoiceOverController.__init__ (line 28)
- BRVoiceOverController in BRVoiceOverController.__init__ (line 28)
- self in BRVoiceOverController.__init__ (line 28)
- self in BRVoiceOverController.__init__ (line 29)
- False in BRVoiceOverController.__init__ (line 29)
- WWISE in BRVoiceOverController.init (line 32)
- CURRENT_REALM in BRVoiceOverController.init (line 32)
- self in BRVoiceOverController.activate (line 38)
- True in BRVoiceOverController.activate (line 38)
- isPlayerAvatar in BRVoiceOverController.activate (line 39)
- self in BRVoiceOverController.activate (line 40)
- BigWorld in BRVoiceOverController.activate (line 40)
- self in BRVoiceOverController.deactivate (line 43)
- False in BRVoiceOverController.deactivate (line 43)
- BigWorld in BRVoiceOverController.onAvatarBecomePlayer (line 46)
- avatar in BRVoiceOverController.onAvatarBecomePlayer (line 47)
- playerVehicle in BRVoiceOverController.onAvatarBecomePlayer (line 48)
- None in BRVoiceOverController.onAvatarBecomePlayer (line 48)
- self in BRVoiceOverController.onAvatarBecomePlayer (line 49)
- playerVehicle in BRVoiceOverController.onAvatarBecomePlayer (line 49)
- avatar in BRVoiceOverController.onAvatarBecomePlayer (line 51)
- self in BRVoiceOverController.onAvatarBecomePlayer (line 51)
- vehicle in BRVoiceOverController.__onVehicleEnterWorld (line 55)
- avatar_getter in BRVoiceOverController.__onVehicleEnterWorld (line 55)
- BigWorld in BRVoiceOverController.__onVehicleEnterWorld (line 56)
- self in BRVoiceOverController.__onVehicleEnterWorld (line 56)
- self in BRVoiceOverController.__onVehicleEnterWorld (line 57)
- vehicle in BRVoiceOverController.__onVehicleEnterWorld (line 57)
- self in BRVoiceOverController.__updateBattleSwitches (line 60)
- vehicle in BRVoiceOverController.__updateBattleSwitches (line 61)
- None in BRVoiceOverController.__updateBattleSwitches (line 61)
- vehicle in BRVoiceOverController.__updateBattleSwitches (line 62)
- WWISE in BRVoiceOverController.__updateBattleSwitches (line 63)
- _SWITCH_CHAR in BRVoiceOverController.__updateBattleSwitches (line 63)
- self in BRVoiceOverController.__updateBattleSwitches (line 63)
- compactDescr in BRVoiceOverController.__updateBattleSwitches (line 63)
- WWISE in BRVoiceOverController.__updateBattleSwitches (line 64)
- _SWITCH_RU in BRVoiceOverController.__updateBattleSwitches (line 64)
- self in BRVoiceOverController.__updateBattleSwitches (line 64)
- vehicles in BRVoiceOverController.__compactDescrToSwitchValue (line 68)
- descr in BRVoiceOverController.__compactDescrToSwitchValue (line 68)
- nations in BRVoiceOverController.__compactDescrToSwitchValue (line 69)
- nationIdx in BRVoiceOverController.__compactDescrToSwitchValue (line 69)
- _SWITCH_CHAR_FOR_NATIONS in BRVoiceOverController.__compactDescrToSwitchValue (line 70)
- nationName in BRVoiceOverController.__compactDescrToSwitchValue (line 70)
- CURRENT_REALM in BRVoiceOverController.__isRuRealm (line 74)
- _RU_REALMS in BRVoiceOverController.__isRuRealm (line 74)
- IS_CHINA in BRVoiceOverController.__switchRuValue (line 78)
- _SWITCH_CN in BRVoiceOverController.__switchRuValue (line 79)
- self in BRVoiceOverController.__switchRuValue (line 80)
- _SWITCH_RU_ON in BRVoiceOverController.__switchRuValue (line 81)
- _SWITCH_RU_OFF in BRVoiceOverController.__switchRuValue (line 82)
