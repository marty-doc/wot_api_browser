# Static script analysis

- Source: scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_appearance_cache_ctrl.pyc
- Source type: loose
- Package: 
- SHA-1: 5fadcab2c2a97674b59581bfc5c903a9fa590322
- Status: **BYTECODE_DECOMPILED**
- Module: battle_royale_appearance_cache_ctrl

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BattleRoyaleAppearanceCacheController — class (line 8)
  - Bases: DefaultAppearanceCacheController
- BattleRoyaleAppearanceCacheController.FORCED_CACHED_VEHICLES — assignment (line 9)
- BattleRoyaleAppearanceCacheController.EQUIPMENT_VEHICLES — assignment (line 10)
- BattleRoyaleAppearanceCacheController.arenaLoadCompleted — method (line 12)
  - Arguments: self
- BattleRoyaleAppearanceCacheController._precacheExtraResources — method (line 16)
  - Arguments: self
- BattleRoyaleAppearanceCacheController._precacheExtraResources.isMinSettings — assignment (line 17)
- BattleRoyaleAppearanceCacheController._precacheExtraResources.cachedDescs — assignment (line 18)
- BattleRoyaleAppearanceCacheController._precacheExtraResources.playerVehicleDescr — assignment (line 20)
- BattleRoyaleAppearanceCacheController._precacheExtraResources.descr — assignment (line 24)
- BattleRoyaleAppearanceCacheController._precacheExtraResources.vDesc — assignment (line 28)
- BattleRoyaleAppearanceCacheController._precacheExtraResources.isNotForced — assignment (line 29)

## Imports and inheritance

- battle_royale_appearance_cache_ctrl -> __future__ (IMPORTS, line 2)
- battle_royale_appearance_cache_ctrl -> BigWorld (IMPORTS, line 3)
- battle_royale_appearance_cache_ctrl -> gui.battle_control.controllers.appearance_cache_ctrls (IMPORTS, line 4)
- battle_royale_appearance_cache_ctrl -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl (IMPORTS, line 5)
- battle_royale_appearance_cache_ctrl -> items.vehicles (IMPORTS, line 6)
- battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController -> DefaultAppearanceCacheController (INHERITS, line 8)

## Function and method calls

- BattleRoyaleAppearanceCacheController.arenaLoadCompleted -> super().arenaLoadCompleted (line 13)
- BattleRoyaleAppearanceCacheController.arenaLoadCompleted -> super (line 13)
- BattleRoyaleAppearanceCacheController.arenaLoadCompleted -> self._precacheExtraResources (line 14)
- BattleRoyaleAppearanceCacheController._precacheExtraResources -> BigWorld.canToDowngradePreset (line 17)
- BattleRoyaleAppearanceCacheController._precacheExtraResources -> set (line 18)
- BattleRoyaleAppearanceCacheController._precacheExtraResources -> BigWorld.player (line 20)
- BattleRoyaleAppearanceCacheController._precacheExtraResources -> cachedDescs.add (line 21)
- BattleRoyaleAppearanceCacheController._precacheExtraResources -> self._appearanceCache.loadResources (line 22)
- BattleRoyaleAppearanceCacheController._precacheExtraResources -> playerVehicleDescr.makeCompactDescr (line 22)
- BattleRoyaleAppearanceCacheController._precacheExtraResources -> getWholeVehModels (line 22)
- BattleRoyaleAppearanceCacheController._precacheExtraResources -> VehicleDescriptor (line 24)
- BattleRoyaleAppearanceCacheController._precacheExtraResources -> self._appearanceCache.loadResources (line 25)
- BattleRoyaleAppearanceCacheController._precacheExtraResources -> descr.makeCompactDescr (line 25)
- BattleRoyaleAppearanceCacheController._precacheExtraResources -> getWholeVehModels (line 25)
- BattleRoyaleAppearanceCacheController._precacheExtraResources -> self._arena.vehicles.values (line 27)
- BattleRoyaleAppearanceCacheController._precacheExtraResources -> cachedDescs.add (line 32)
- BattleRoyaleAppearanceCacheController._precacheExtraResources -> self._appearanceCache.loadResources (line 33)
- BattleRoyaleAppearanceCacheController._precacheExtraResources -> vDesc.makeCompactDescr (line 33)
- BattleRoyaleAppearanceCacheController._precacheExtraResources -> getWholeVehModels (line 33)

## Attribute access

- super().arenaLoadCompleted [LOAD] (line 13)
- self._precacheExtraResources [LOAD] (line 14)
- BigWorld.canToDowngradePreset [LOAD] (line 17)
- BigWorld.player().vehicleTypeDescriptor [LOAD] (line 20)
- BigWorld.player [LOAD] (line 20)
- cachedDescs.add [LOAD] (line 21)
- playerVehicleDescr.name [LOAD] (line 21)
- self._appearanceCache.loadResources [LOAD] (line 22)
- self._appearanceCache [LOAD] (line 22)
- playerVehicleDescr.makeCompactDescr [LOAD] (line 22)
- BattleRoyaleAppearanceCacheController.EQUIPMENT_VEHICLES [LOAD] (line 23)
- self._appearanceCache.loadResources [LOAD] (line 25)
- self._appearanceCache [LOAD] (line 25)
- descr.makeCompactDescr [LOAD] (line 25)
- self._arena.vehicles.values [LOAD] (line 27)
- self._arena.vehicles [LOAD] (line 27)
- self._arena [LOAD] (line 27)
- vDesc.name [LOAD] (line 29)
- BattleRoyaleAppearanceCacheController.FORCED_CACHED_VEHICLES [LOAD] (line 29)
- vDesc.name [LOAD] (line 30)
- cachedDescs.add [LOAD] (line 32)
- vDesc.name [LOAD] (line 32)
- self._appearanceCache.loadResources [LOAD] (line 33)
- self._appearanceCache [LOAD] (line 33)
- vDesc.makeCompactDescr [LOAD] (line 33)

## Control flow and exception handling

- IF in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 19)
- FOR in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 23)
- FOR in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 27)
- IF in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 30)

## Name references

- super in BattleRoyaleAppearanceCacheController.arenaLoadCompleted (line 13)
- BattleRoyaleAppearanceCacheController in BattleRoyaleAppearanceCacheController.arenaLoadCompleted (line 13)
- self in BattleRoyaleAppearanceCacheController.arenaLoadCompleted (line 13)
- self in BattleRoyaleAppearanceCacheController.arenaLoadCompleted (line 14)
- BigWorld in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 17)
- set in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 18)
- isMinSettings in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 19)
- BigWorld in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 20)
- cachedDescs in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 21)
- playerVehicleDescr in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 21)
- self in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 22)
- playerVehicleDescr in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 22)
- getWholeVehModels in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 22)
- playerVehicleDescr in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 22)
- BattleRoyaleAppearanceCacheController in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 23)
- VehicleDescriptor in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 24)
- vehicleTypeName in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 24)
- self in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 25)
- descr in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 25)
- getWholeVehModels in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 25)
- descr in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 25)
- self in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 27)
- veh in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 28)
- vDesc in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 29)
- BattleRoyaleAppearanceCacheController in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 29)
- vDesc in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 30)
- cachedDescs in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 30)
- isNotForced in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 30)
- isMinSettings in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 30)
- cachedDescs in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 32)
- vDesc in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 32)
- self in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 33)
- vDesc in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 33)
- getWholeVehModels in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 33)
- vDesc in BattleRoyaleAppearanceCacheController._precacheExtraResources (line 33)
