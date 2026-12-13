# Static script analysis

- Source: scripts/client/vehicles/parts/guns/twin_shoot/custom_integrations.py
- Source type: loose
- Package: 
- SHA-1: 10cb4a777ceb58a6cf8594ec847fb86b81d16fc6
- Status: **SOURCE_PARSED**
- Module: custom_integrations

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _logger — assignment (line 13)
- TwinShootCustomIntegrations — class (line 15)
  - Bases: GunShootingCustomIntegrations; ITwinShootingListenerLogic
- TwinShootCustomIntegrations.detailedGunState — property (line 17)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- TwinShootCustomIntegrations.onAppearanceReady — method (line 21)
  - Arguments: self
  - Decorators: Name(id='eventHandler', ctx=Load())
- TwinShootCustomIntegrations.onActiveGunsUpdate — method (line 27)
  - Arguments: self; gunIndexes
  - Decorators: Name(id='eventHandler', ctx=Load())
- TwinShootCustomIntegrations.onAnimatedGunsUpdate — method (line 32)
  - Arguments: self; gunIndexes
  - Decorators: Name(id='eventHandler', ctx=Load())
- TwinShootCustomIntegrations._processAvatarSingleDiscreteShot — method (line 36)
  - Arguments: self; player
  - Defaults: Name(id='None', ctx=Load())
  - Decorators: Name(id='ifPlayerVehicle', ctx=Load())
- TwinShootCustomIntegrations.__processAvatarActiveGunsUpdate — method (line 42)
  - Arguments: self; player; __; gunIndexes
  - Defaults: Name(id='None', ctx=Load()); Name(id='None', ctx=Load()); Tuple(elts=[], ctx=Load())
  - Decorators: Name(id='ifObservedVehicle', ctx=Load())
- TwinShootCustomIntegrations.__processAvatarActiveGunsUpdate.feedback — assignment (line 45)

## Imports and inheritance

- custom_integrations -> __future__ (IMPORTS, line 2)
- custom_integrations -> logging (IMPORTS, line 3)
- custom_integrations -> typing (IMPORTS, line 4)
- custom_integrations -> events_handler (IMPORTS, line 5)
- custom_integrations -> helpers (IMPORTS, line 6)
- custom_integrations -> skeletons.gui.battle_session (IMPORTS, line 7)
- custom_integrations -> vehicles.components.component_wrappers (IMPORTS, line 8)
- custom_integrations -> vehicles.parts.guns.common (IMPORTS, line 9)
- custom_integrations -> vehicles.parts.guns.twin_shoot.guns_interfaces (IMPORTS, line 10)
- custom_integrations -> Vehicular (IMPORTS, line 12)
- custom_integrations.TwinShootCustomIntegrations -> GunShootingCustomIntegrations (INHERITS, line 15)
- custom_integrations.TwinShootCustomIntegrations -> ITwinShootingListenerLogic (INHERITS, line 15)

## Function and method calls

- custom_integrations -> logging.getLogger (line 13)
- TwinShootCustomIntegrations.onAppearanceReady -> super().onAppearanceReady (line 23)
- TwinShootCustomIntegrations.onAppearanceReady -> super (line 23)
- TwinShootCustomIntegrations.onAppearanceReady -> self._component.getActiveGunIndexes (line 24)
- TwinShootCustomIntegrations.onAppearanceReady -> self._component.getNextGunIndexes (line 25)
- TwinShootCustomIntegrations.onActiveGunsUpdate -> self.__processAvatarActiveGunsUpdate (line 30)
- TwinShootCustomIntegrations._processAvatarSingleDiscreteShot -> player.cancelWaitingForShot (line 38)
- TwinShootCustomIntegrations._processAvatarSingleDiscreteShot -> player.getOwnVehicleShotDispersionAngle (line 39)
- TwinShootCustomIntegrations._processAvatarSingleDiscreteShot -> super()._processAvatarSingleDiscreteShot (line 40)
- TwinShootCustomIntegrations._processAvatarSingleDiscreteShot -> super (line 40)
- TwinShootCustomIntegrations.__processAvatarActiveGunsUpdate -> player.updateMultiGunCollisions (line 44)
- TwinShootCustomIntegrations.__processAvatarActiveGunsUpdate -> dependency.instance (line 45)
- TwinShootCustomIntegrations.__processAvatarActiveGunsUpdate -> feedback.invalidateActiveGunChanges (line 47)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 11)
- logging.getLogger [LOAD] (line 13)
- self._vehicle.appearance.detailedGunState [LOAD] (line 19)
- self._vehicle.appearance [LOAD] (line 19)
- self._vehicle [LOAD] (line 19)
- super().onAppearanceReady [LOAD] (line 23)
- self.detailedGunState.activeGuns [STORE] (line 24)
- self.detailedGunState [LOAD] (line 24)
- self._component.getActiveGunIndexes [LOAD] (line 24)
- self._component [LOAD] (line 24)
- self.detailedGunState.animatedGuns [STORE] (line 25)
- self.detailedGunState [LOAD] (line 25)
- self._component.getNextGunIndexes [LOAD] (line 25)
- self._component [LOAD] (line 25)
- self.detailedGunState.activeGuns [STORE] (line 29)
- self.detailedGunState [LOAD] (line 29)
- self.__processAvatarActiveGunsUpdate [LOAD] (line 30)
- self.detailedGunState.animatedGuns [STORE] (line 34)
- self.detailedGunState [LOAD] (line 34)
- player.cancelWaitingForShot [LOAD] (line 38)
- player.getOwnVehicleShotDispersionAngle [LOAD] (line 39)
- player.gunRotator.turretRotationSpeed [LOAD] (line 39)
- player.gunRotator [LOAD] (line 39)
- super()._processAvatarSingleDiscreteShot [LOAD] (line 40)
- player.updateMultiGunCollisions [LOAD] (line 44)
- dependency.instance().shared.feedback [LOAD] (line 45)
- dependency.instance().shared [LOAD] (line 45)
- dependency.instance [LOAD] (line 45)
- feedback.invalidateActiveGunChanges [LOAD] (line 47)
- self._vehicle.id [LOAD] (line 47)
- self._vehicle [LOAD] (line 47)

## Control flow and exception handling

- IF in custom_integrations (line 11)
- RETURN in TwinShootCustomIntegrations.detailedGunState (line 19)
- ATTRIBUTE_ASSIGNMENT in TwinShootCustomIntegrations.onAppearanceReady (line 24)
- ATTRIBUTE_ASSIGNMENT in TwinShootCustomIntegrations.onAppearanceReady (line 25)
- ATTRIBUTE_ASSIGNMENT in TwinShootCustomIntegrations.onActiveGunsUpdate (line 29)
- ATTRIBUTE_ASSIGNMENT in TwinShootCustomIntegrations.onAnimatedGunsUpdate (line 34)
- IF in TwinShootCustomIntegrations.__processAvatarActiveGunsUpdate (line 46)
- RETURN in TwinShootCustomIntegrations.__processAvatarActiveGunsUpdate (line 48)

## Name references

- typing in custom_integrations (line 11)
- logging in custom_integrations (line 13)
- __name__ in custom_integrations (line 13)
- self in TwinShootCustomIntegrations.detailedGunState (line 19)
- super in TwinShootCustomIntegrations.onAppearanceReady (line 23)
- TwinShootCustomIntegrations in TwinShootCustomIntegrations.onAppearanceReady (line 23)
- self in TwinShootCustomIntegrations.onAppearanceReady (line 23)
- self in TwinShootCustomIntegrations.onAppearanceReady (line 24)
- self in TwinShootCustomIntegrations.onAppearanceReady (line 24)
- self in TwinShootCustomIntegrations.onAppearanceReady (line 25)
- self in TwinShootCustomIntegrations.onAppearanceReady (line 25)
- self in TwinShootCustomIntegrations.onActiveGunsUpdate (line 29)
- gunIndexes in TwinShootCustomIntegrations.onActiveGunsUpdate (line 29)
- self in TwinShootCustomIntegrations.onActiveGunsUpdate (line 30)
- gunIndexes in TwinShootCustomIntegrations.onActiveGunsUpdate (line 30)
- self in TwinShootCustomIntegrations.onAnimatedGunsUpdate (line 34)
- gunIndexes in TwinShootCustomIntegrations.onAnimatedGunsUpdate (line 34)
- player in TwinShootCustomIntegrations._processAvatarSingleDiscreteShot (line 38)
- player in TwinShootCustomIntegrations._processAvatarSingleDiscreteShot (line 39)
- player in TwinShootCustomIntegrations._processAvatarSingleDiscreteShot (line 39)
- super in TwinShootCustomIntegrations._processAvatarSingleDiscreteShot (line 40)
- TwinShootCustomIntegrations in TwinShootCustomIntegrations._processAvatarSingleDiscreteShot (line 40)
- self in TwinShootCustomIntegrations._processAvatarSingleDiscreteShot (line 40)
- player in TwinShootCustomIntegrations.__processAvatarActiveGunsUpdate (line 44)
- dependency in TwinShootCustomIntegrations.__processAvatarActiveGunsUpdate (line 45)
- IBattleSessionProvider in TwinShootCustomIntegrations.__processAvatarActiveGunsUpdate (line 45)
- feedback in TwinShootCustomIntegrations.__processAvatarActiveGunsUpdate (line 46)
- None in TwinShootCustomIntegrations.__processAvatarActiveGunsUpdate (line 46)
- feedback in TwinShootCustomIntegrations.__processAvatarActiveGunsUpdate (line 47)
- self in TwinShootCustomIntegrations.__processAvatarActiveGunsUpdate (line 47)
- gunIndexes in TwinShootCustomIntegrations.__processAvatarActiveGunsUpdate (line 47)
