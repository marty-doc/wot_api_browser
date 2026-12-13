# Static script analysis

- Source: scripts/client/gui/subhangar/subhangar_state_groups.pyc
- Source type: loose
- Package: 
- SHA-1: 888e6540821ed523c397c5aef1218a5aae2556e8
- Status: **BYTECODE_DECOMPILED**
- Module: subhangar_state_groups

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- CameraMover — class (line 4)
  - Bases: object
- CameraMover.moveCamera — method (line 6)
  - Arguments: self; cameraManager; cameraName
- CameraMover.moveCameraFailed — method (line 9)
  - Arguments: self
- SmoothCameraMover — class (line 13)
  - Bases: CameraMover
- SmoothCameraMover.moveCamera — method (line 15)
  - Arguments: self; cameraManager; cameraName
- SubhangarStateGroupConfig — class (line 19)
  - Bases: object
- SubhangarStateGroupConfig.__init__ — method (line 21)
  - Arguments: self; stateGroups; cameraMover; environmentName
  - Defaults: Tuple(elts=[], ctx=Load()); Call(func=Name(id='CameraMover', ctx=Load()), args=[], keywords=[], starargs=None, kwargs=None); Name(id='None', ctx=Load())
- SubhangarStateGroupConfigProvider — class (line 27)
  - Bases: object
- SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig — method (line 29)
  - Arguments: self
- SubhangarStateGroups — class (line 33)
  - Bases: Enum
- SubhangarStateGroups.Customization — assignment (line 34)
- SubhangarStateGroups.PersonalMissions — assignment (line 35)
- SubhangarStateGroups.VehicleHub — assignment (line 36)
- SubhangarStateGroups.PetDenStorage — assignment (line 37)
- SubhangarStateGroups.VehicleHubOverviewLargeTank — assignment (line 38)
- SubhangarStateGroups.VehicleHubModulesLargeTank — assignment (line 39)
- SubhangarStateGroups.VehicleHubUpgradesLargeTank — assignment (line 40)
- SubhangarStateGroups.VehicleHubArmorLargeTank — assignment (line 41)
- SubhangarStateGroups.VehicleHubStatsLargeTank — assignment (line 42)
- SubhangarStateGroups.VehicleHubOverviewMediumTank — assignment (line 43)
- SubhangarStateGroups.VehicleHubModulesMediumTank — assignment (line 44)
- SubhangarStateGroups.VehicleHubUpgradesMediumTank — assignment (line 45)
- SubhangarStateGroups.VehicleHubStatsMediumTank — assignment (line 46)
- SubhangarStateGroups.VehicleHubArmorMediumTank — assignment (line 47)
- SubhangarStateGroups.VehicleHubOverviewSmallTank — assignment (line 48)
- SubhangarStateGroups.VehicleHubModulesSmallTank — assignment (line 49)
- SubhangarStateGroups.VehicleHubUpgradesSmallTank — assignment (line 50)
- SubhangarStateGroups.VehicleHubStatsSmallTank — assignment (line 51)
- SubhangarStateGroups.VehicleHubArmorSmallTank — assignment (line 52)
- SubhangarStateGroups.PostBattleSmall — assignment (line 53)
- SubhangarStateGroups.PostBattleMedium — assignment (line 54)
- SubhangarStateGroups.PostBattleLarge — assignment (line 55)
- SubhangarStateGroups.PostBattleVictory — assignment (line 56)
- SubhangarStateGroups.PostBattleDefeat — assignment (line 57)
- SubhangarStateGroups.PostBattleCommon — assignment (line 58)
- SubhangarStateGroups.Comp7PostBattleSmall — assignment (line 59)
- SubhangarStateGroups.Comp7PostBattleMedium — assignment (line 60)
- SubhangarStateGroups.Comp7PostBattleLarge — assignment (line 61)
- SubhangarStateGroups.Comp7PostBattleVictory — assignment (line 62)
- SubhangarStateGroups.Comp7PostBattleDefeat — assignment (line 63)
- SubhangarStateGroups.Comp7PostBattleCommon — assignment (line 64)

## Imports and inheritance

- subhangar_state_groups -> enum (IMPORTS, line 2)
- subhangar_state_groups.CameraMover -> object (INHERITS, line 4)
- subhangar_state_groups.SmoothCameraMover -> CameraMover (INHERITS, line 13)
- subhangar_state_groups.SubhangarStateGroupConfig -> object (INHERITS, line 19)
- subhangar_state_groups.SubhangarStateGroupConfigProvider -> object (INHERITS, line 27)
- subhangar_state_groups.SubhangarStateGroups -> Enum (INHERITS, line 33)

## Function and method calls

- CameraMover.moveCamera -> cameraManager.switchByCameraName (line 7)
- SmoothCameraMover.moveCamera -> cameraManager.switchByCameraName (line 16)

## Attribute access

- cameraManager.switchByCameraName [LOAD] (line 7)
- cameraManager.switchByCameraName [LOAD] (line 16)
- self.stateGroups [STORE] (line 22)
- self.cameraMover [STORE] (line 23)
- self.environmentName [STORE] (line 24)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in SubhangarStateGroupConfig.__init__ (line 22)
- ATTRIBUTE_ASSIGNMENT in SubhangarStateGroupConfig.__init__ (line 23)
- ATTRIBUTE_ASSIGNMENT in SubhangarStateGroupConfig.__init__ (line 24)
- RAISE in SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig (line 30)

## Name references

- cameraManager in CameraMover.moveCamera (line 7)
- cameraName in CameraMover.moveCamera (line 7)
- cameraManager in SmoothCameraMover.moveCamera (line 16)
- cameraName in SmoothCameraMover.moveCamera (line 16)
- False in SmoothCameraMover.moveCamera (line 16)
- self in SubhangarStateGroupConfig.__init__ (line 22)
- stateGroups in SubhangarStateGroupConfig.__init__ (line 22)
- self in SubhangarStateGroupConfig.__init__ (line 23)
- cameraMover in SubhangarStateGroupConfig.__init__ (line 23)
- self in SubhangarStateGroupConfig.__init__ (line 24)
- environmentName in SubhangarStateGroupConfig.__init__ (line 24)
- NotImplementedError in SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig (line 30)
