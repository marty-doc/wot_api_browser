# Static script analysis

- Source: scripts/client/VehicleAdaptationHealthRestoreComponent.py
- Source type: loose
- Package: 
- SHA-1: 455dc1e061dcca6ceaced2e9ddd24ba765533fcf
- Status: **SOURCE_PARSED**
- Module: VehicleAdaptationHealthRestoreComponent

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- VehicleAdaptationHealthRestoreComponent — class (line 12)
  - Bases: VehicleAbilityBaseComponent
- VehicleAdaptationHealthRestoreComponent.__TIMER_VIEW_ID — assignment (line 13)
- VehicleAdaptationHealthRestoreComponent.__MARKER_ID — assignment (line 14)
- VehicleAdaptationHealthRestoreComponent.__init__ — method (line 16)
  - Arguments: self
- VehicleAdaptationHealthRestoreComponent._onAvatarReady — method (line 19)
  - Arguments: self
- VehicleAdaptationHealthRestoreComponent.set_restoreHealth — method (line 23)
  - Arguments: self; _
  - Defaults: Name(id='None', ctx=Load())
- VehicleAdaptationHealthRestoreComponent.set_restoreHealth.data — assignment (line 24)
- VehicleAdaptationHealthRestoreComponent._getDuration — method (line 28)
  - Arguments: self
- VehicleAdaptationHealthRestoreComponent.getEquipment — staticmethod (line 31)
  - Decorators: Name(id='staticmethod', ctx=Load())
- VehicleAdaptationHealthRestoreComponent.getEquipment.equipmentID — assignment (line 33)
- VehicleAdaptationHealthRestoreComponent.getEquipment.equipment — assignment (line 34)

## Imports and inheritance

- VehicleAdaptationHealthRestoreComponent -> __future__ (IMPORTS, line 2)
- VehicleAdaptationHealthRestoreComponent -> typing (IMPORTS, line 3)
- VehicleAdaptationHealthRestoreComponent -> gui.Scaleform.genConsts.BATTLE_MARKER_STATES (IMPORTS, line 4)
- VehicleAdaptationHealthRestoreComponent -> gui.battle_control.battle_constants (IMPORTS, line 5)
- VehicleAdaptationHealthRestoreComponent -> VehicleAbilityBaseComponent (IMPORTS, line 6)
- VehicleAdaptationHealthRestoreComponent -> items (IMPORTS, line 7)
- VehicleAdaptationHealthRestoreComponent -> battle_royale.gui.constants (IMPORTS, line 8)
- VehicleAdaptationHealthRestoreComponent -> battle_royale_artefacts (IMPORTS, line 10)
- VehicleAdaptationHealthRestoreComponent.VehicleAdaptationHealthRestoreComponent -> VehicleAbilityBaseComponent (INHERITS, line 12)

## Function and method calls

- VehicleAdaptationHealthRestoreComponent.__init__ -> super().__init__ (line 17)
- VehicleAdaptationHealthRestoreComponent.__init__ -> super (line 17)
- VehicleAdaptationHealthRestoreComponent._onAvatarReady -> self.set_finishTime (line 20)
- VehicleAdaptationHealthRestoreComponent._onAvatarReady -> self.set_restoreHealth (line 21)
- VehicleAdaptationHealthRestoreComponent.set_restoreHealth -> self._getTimerData (line 24)
- VehicleAdaptationHealthRestoreComponent.set_restoreHealth -> self._updateTimer (line 26)
- VehicleAdaptationHealthRestoreComponent._getDuration -> self.getEquipment (line 29)
- VehicleAdaptationHealthRestoreComponent.getEquipment -> vehicles.g_cache.equipmentIDs().get (line 33)
- VehicleAdaptationHealthRestoreComponent.getEquipment -> vehicles.g_cache.equipmentIDs (line 33)
- VehicleAdaptationHealthRestoreComponent.getEquipment -> vehicles.g_cache.equipments (line 34)

## Attribute access

- VEHICLE_VIEW_STATE.ADAPTATION_HEALTH_RESTORE [LOAD] (line 13)
- BATTLE_MARKER_STATES.ADAPTATION_HEALTH_RESTORE_STATE [LOAD] (line 14)
- super().__init__ [LOAD] (line 17)
- self.__TIMER_VIEW_ID [LOAD] (line 17)
- self.__MARKER_ID [LOAD] (line 17)
- self.set_finishTime [LOAD] (line 20)
- self.set_restoreHealth [LOAD] (line 21)
- self._getTimerData [LOAD] (line 24)
- self.restoreHealth [LOAD] (line 25)
- self._updateTimer [LOAD] (line 26)
- self.getEquipment().duration [LOAD] (line 29)
- self.getEquipment [LOAD] (line 29)
- vehicles.g_cache.equipmentIDs().get [LOAD] (line 33)
- vehicles.g_cache.equipmentIDs [LOAD] (line 33)
- vehicles.g_cache [LOAD] (line 33)
- BattleRoyaleEquipments.ADAPTATION_HEALTH_RESTORE [LOAD] (line 33)
- vehicles.g_cache.equipments [LOAD] (line 34)
- vehicles.g_cache [LOAD] (line 34)

## Control flow and exception handling

- IF in VehicleAdaptationHealthRestoreComponent (line 9)
- RETURN in VehicleAdaptationHealthRestoreComponent._getDuration (line 29)
- RETURN in VehicleAdaptationHealthRestoreComponent.getEquipment (line 35)

## Name references

- TYPE_CHECKING in VehicleAdaptationHealthRestoreComponent (line 9)
- VEHICLE_VIEW_STATE in VehicleAdaptationHealthRestoreComponent (line 13)
- BATTLE_MARKER_STATES in VehicleAdaptationHealthRestoreComponent (line 14)
- super in VehicleAdaptationHealthRestoreComponent.__init__ (line 17)
- VehicleAdaptationHealthRestoreComponent in VehicleAdaptationHealthRestoreComponent.__init__ (line 17)
- self in VehicleAdaptationHealthRestoreComponent.__init__ (line 17)
- self in VehicleAdaptationHealthRestoreComponent.__init__ (line 17)
- self in VehicleAdaptationHealthRestoreComponent.__init__ (line 17)
- self in VehicleAdaptationHealthRestoreComponent._onAvatarReady (line 20)
- self in VehicleAdaptationHealthRestoreComponent._onAvatarReady (line 21)
- self in VehicleAdaptationHealthRestoreComponent.set_restoreHealth (line 24)
- data in VehicleAdaptationHealthRestoreComponent.set_restoreHealth (line 25)
- self in VehicleAdaptationHealthRestoreComponent.set_restoreHealth (line 25)
- self in VehicleAdaptationHealthRestoreComponent.set_restoreHealth (line 26)
- data in VehicleAdaptationHealthRestoreComponent.set_restoreHealth (line 26)
- self in VehicleAdaptationHealthRestoreComponent._getDuration (line 29)
- vehicles in VehicleAdaptationHealthRestoreComponent.getEquipment (line 33)
- BattleRoyaleEquipments in VehicleAdaptationHealthRestoreComponent.getEquipment (line 33)
- vehicles in VehicleAdaptationHealthRestoreComponent.getEquipment (line 34)
- equipmentID in VehicleAdaptationHealthRestoreComponent.getEquipment (line 34)
- equipment in VehicleAdaptationHealthRestoreComponent.getEquipment (line 35)
