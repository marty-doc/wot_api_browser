# Static script analysis

- Source: scripts/client/last_stand/gui/battle_control/controllers/hit_direction_ctrl/ls_ctrl.py
- Source type: loose
- Package: 
- SHA-1: 5191062ef6ab6b8e965375cf4c53392d9cc617ba
- Status: **SOURCE_PARSED**
- Module: ls_ctrl

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- LSHitDirectionController — class (line 9)
  - Bases: HitDirectionController
- LSHitDirectionController.addHit — method (line 11)
  - Arguments: self; hitDirYaw; attackerID; damage; isBlocked; critFlags; isHighExplosive; damagedID; attackReasonID
- LSHitDirectionController.addHit.arenaDP — assignment (line 12)
- LSHitDirectionController.addHit.atackerVehInfo — assignment (line 13)
- LSHitDirectionController.addHit.atackerVehType — assignment (line 14)
- LSHitDirectionController.addHit.atackerVehName — assignment (line 15)
- LSHitDirectionController.addHit.isAlly — assignment (line 16)
- LSHitDirectionController.addHit.playerVehType — assignment (line 17)
- LSHitDirectionController.addHit.classTag — assignment (line 18)
- LSHitDirectionController.addHit.role — assignment (line 19)
- LSHitDirectionController.addHit.classTag — assignment (line 21)
- LSHitDirectionController.addHit.atackerVehName — assignment (line 23)
- LSHitDirectionController.addHit.hitData — assignment (line 24)
- LSHitDirectionController.addHit.uiHitComponents — assignment (line 25)
- LSHitDirectionControllerPlayer — class (line 29)
  - Bases: LSHitDirectionController
- LSHitDirectionControllerPlayer.stopControl — method (line 31)
  - Arguments: self

## Imports and inheritance

- ls_ctrl -> __future__ (IMPORTS, line 2)
- ls_ctrl -> gui.battle_control.controllers.hit_direction_ctrl.ctrl (IMPORTS, line 3)
- ls_ctrl -> gui.battle_control.controllers.hit_direction_ctrl.hit_data (IMPORTS, line 4)
- ls_ctrl -> gui.battle_control.controllers.hit_direction_ctrl.base (IMPORTS, line 5)
- ls_ctrl -> last_stand.gui.ls_vehicle_role_helper (IMPORTS, line 6)
- ls_ctrl -> last_stand_common.last_stand_constants (IMPORTS, line 7)
- ls_ctrl.LSHitDirectionController -> HitDirectionController (INHERITS, line 9)
- ls_ctrl.LSHitDirectionControllerPlayer -> LSHitDirectionController (INHERITS, line 29)

## Function and method calls

- LSHitDirectionController.addHit -> arenaDP.getVehicleInfo (line 13)
- LSHitDirectionController.addHit -> arenaDP.isAllyTeam (line 16)
- LSHitDirectionController.addHit -> arenaDP.getVehicleInfo (line 17)
- LSHitDirectionController.addHit -> getVehicleRole (line 19)
- LSHitDirectionController.addHit -> atackerVehInfo.isEnemy (line 22)
- LSHitDirectionController.addHit -> HitData (line 24)
- LSHitDirectionController.addHit -> self._HitDirectionController__isFriendlyFireMode (line 24)
- LSHitDirectionController.addHit -> uiHitComponents.pull.addHit (line 26)
- LSHitDirectionControllerPlayer.stopControl -> self._hideAllHits (line 32)
- LSHitDirectionControllerPlayer.stopControl -> super().stopControl (line 33)
- LSHitDirectionControllerPlayer.stopControl -> super (line 33)

## Attribute access

- self._HitDirectionController__arenaDP [LOAD] (line 12)
- arenaDP.getVehicleInfo [LOAD] (line 13)
- atackerVehInfo.vehicleType [LOAD] (line 14)
- atackerVehType.shortNameWithPrefix [LOAD] (line 15)
- arenaDP.isAllyTeam [LOAD] (line 16)
- atackerVehInfo.team [LOAD] (line 16)
- arenaDP.getVehicleInfo().vehicleType [LOAD] (line 17)
- arenaDP.getVehicleInfo [LOAD] (line 17)
- atackerVehType.classTag [LOAD] (line 18)
- atackerVehInfo.isEnemy [LOAD] (line 22)
- atackerVehType.name [LOAD] (line 23)
- playerVehType.maxHealth [LOAD] (line 24)
- self._HitDirectionController__isFriendlyFireMode [LOAD] (line 24)
- self._HitDirectionController__uiHitComponents [LOAD] (line 25)
- uiHitComponents.pull.addHit [LOAD] (line 26)
- uiHitComponents.pull [LOAD] (line 26)
- HitType.HIT_DAMAGE [LOAD] (line 26)
- self._hideAllHits [LOAD] (line 32)
- super().stopControl [LOAD] (line 33)

## Control flow and exception handling

- IF in LSHitDirectionController.addHit (line 20)
- IF in LSHitDirectionController.addHit (line 22)
- RETURN in LSHitDirectionController.addHit (line 26)

## Name references

- self in LSHitDirectionController.addHit (line 12)
- arenaDP in LSHitDirectionController.addHit (line 13)
- attackerID in LSHitDirectionController.addHit (line 13)
- atackerVehInfo in LSHitDirectionController.addHit (line 14)
- atackerVehType in LSHitDirectionController.addHit (line 15)
- arenaDP in LSHitDirectionController.addHit (line 16)
- atackerVehInfo in LSHitDirectionController.addHit (line 16)
- arenaDP in LSHitDirectionController.addHit (line 17)
- damagedID in LSHitDirectionController.addHit (line 17)
- atackerVehType in LSHitDirectionController.addHit (line 18)
- getVehicleRole in LSHitDirectionController.addHit (line 19)
- atackerVehType in LSHitDirectionController.addHit (line 19)
- role in LSHitDirectionController.addHit (line 20)
- LS_ROLE_PREFIX in LSHitDirectionController.addHit (line 21)
- role in LSHitDirectionController.addHit (line 21)
- atackerVehInfo in LSHitDirectionController.addHit (line 22)
- atackerVehType in LSHitDirectionController.addHit (line 23)
- HitData in LSHitDirectionController.addHit (line 24)
- hitDirYaw in LSHitDirectionController.addHit (line 24)
- attackerID in LSHitDirectionController.addHit (line 24)
- isAlly in LSHitDirectionController.addHit (line 24)
- damage in LSHitDirectionController.addHit (line 24)
- atackerVehName in LSHitDirectionController.addHit (line 24)
- isBlocked in LSHitDirectionController.addHit (line 24)
- classTag in LSHitDirectionController.addHit (line 24)
- critFlags in LSHitDirectionController.addHit (line 24)
- playerVehType in LSHitDirectionController.addHit (line 24)
- isHighExplosive in LSHitDirectionController.addHit (line 24)
- attackReasonID in LSHitDirectionController.addHit (line 24)
- self in LSHitDirectionController.addHit (line 24)
- self in LSHitDirectionController.addHit (line 25)
- uiHitComponents in LSHitDirectionController.addHit (line 26)
- HitType in LSHitDirectionController.addHit (line 26)
- hitData in LSHitDirectionController.addHit (line 26)
- self in LSHitDirectionControllerPlayer.stopControl (line 32)
- super in LSHitDirectionControllerPlayer.stopControl (line 33)
- LSHitDirectionControllerPlayer in LSHitDirectionControllerPlayer.stopControl (line 33)
- self in LSHitDirectionControllerPlayer.stopControl (line 33)
