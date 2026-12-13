# Static script analysis

- Source: scripts/client/holiday_ops/gui/game_control/__init__.py
- Source type: loose
- Package: 
- SHA-1: a75858f521e5c4147eb1a9e9e89105b3380ca956
- Status: **SOURCE_PARSED**
- Module: __init__

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- registerHolidayOpsControllers — function (line 4)
- registerHolidayOpsAwardControllers — function (line 23)
- registerHolidayOpsSMTypes — function (line 38)
- registerHolidayOpsTypes — function (line 43)

## Imports and inheritance

- __init__ -> __future__ (IMPORTS, line 2)
- __init__ -> gui.shared.system_factory (IMPORTS, line 5)
- __init__ -> holiday_ops.gui.game_control.celebrity_controller (IMPORTS, line 6)
- __init__ -> holiday_ops.gui.game_control.celebrity_scene_controller (IMPORTS, line 7)
- __init__ -> holiday_ops.gui.game_control.friend_service_controller (IMPORTS, line 8)
- __init__ -> holiday_ops.gui.game_control.gf_notifications_controller (IMPORTS, line 9)
- __init__ -> holiday_ops.gui.game_control.gift_machine_controller (IMPORTS, line 10)
- __init__ -> holiday_ops.gui.game_control.ho_trigger_hints_controller (IMPORTS, line 11)
- __init__ -> holiday_ops.gui.game_control.ho_tutorial_controller (IMPORTS, line 12)
- __init__ -> holiday_ops.skeletons.game_control (IMPORTS, line 13)
- __init__ -> gui.shared.system_factory (IMPORTS, line 24)
- __init__ -> holiday_ops.gui.game_control.awards_controller (IMPORTS, line 25)
- __init__ -> gui (IMPORTS, line 39)
- __init__ -> chat_shared (IMPORTS, line 44)
- __init__ -> holiday_ops_common.ho_chat_shared (IMPORTS, line 45)

## Function and method calls

- registerHolidayOpsControllers -> registerGameControllers (line 14)
- registerHolidayOpsAwardControllers -> registerAwardControllerHandlers (line 26)
- registerHolidayOpsSMTypes -> SystemMessages.SM_TYPE.inject (line 40)
- registerHolidayOpsTypes -> SYS_MESSAGE_TYPE.inject (line 46)

## Attribute access

- SystemMessages.SM_TYPE.inject [LOAD] (line 40)
- SystemMessages.SM_TYPE [LOAD] (line 40)
- SYS_MESSAGE_TYPE.inject [LOAD] (line 46)

## Control flow and exception handling


## Name references

- registerGameControllers in registerHolidayOpsControllers (line 14)
- ICelebrityController in registerHolidayOpsControllers (line 14)
- CelebrityController in registerHolidayOpsControllers (line 14)
- False in registerHolidayOpsControllers (line 14)
- ICelebritySceneController in registerHolidayOpsControllers (line 15)
- CelebritySceneController in registerHolidayOpsControllers (line 15)
- False in registerHolidayOpsControllers (line 15)
- IFriendServiceController in registerHolidayOpsControllers (line 16)
- FriendServiceController in registerHolidayOpsControllers (line 16)
- False in registerHolidayOpsControllers (line 16)
- IGiftMachineController in registerHolidayOpsControllers (line 17)
- GiftMachineController in registerHolidayOpsControllers (line 17)
- False in registerHolidayOpsControllers (line 17)
- IHolidayOpsTriggerHintsController in registerHolidayOpsControllers (line 18)
- HolidayOpsTriggerHintsController in registerHolidayOpsControllers (line 18)
- False in registerHolidayOpsControllers (line 18)
- IHolidayOpsTutorialController in registerHolidayOpsControllers (line 19)
- HolidayOpsTutorialController in registerHolidayOpsControllers (line 19)
- False in registerHolidayOpsControllers (line 19)
- IGFNotificationsController in registerHolidayOpsControllers (line 20)
- GFNotificationsController in registerHolidayOpsControllers (line 20)
- False in registerHolidayOpsControllers (line 20)
- registerAwardControllerHandlers in registerHolidayOpsAwardControllers (line 26)
- HOReceivingAwardsHandler in registerHolidayOpsAwardControllers (line 26)
- HOCelebrityHandler in registerHolidayOpsAwardControllers (line 27)
- HOCelebrityMasteryHandler in registerHolidayOpsAwardControllers (line 28)
- HOLootBoxReceivedHandler in registerHolidayOpsAwardControllers (line 29)
- HOAtmosphereHandler in registerHolidayOpsAwardControllers (line 30)
- HOPiggyRewardHandler in registerHolidayOpsAwardControllers (line 31)
- HOSackOwnerMissionRewardHandler in registerHolidayOpsAwardControllers (line 32)
- HOPetPurchaseRewardHandler in registerHolidayOpsAwardControllers (line 33)
- HOPetAcquireRewardHandler in registerHolidayOpsAwardControllers (line 34)
- HOCustomizationRewardHandler in registerHolidayOpsAwardControllers (line 35)
- SystemMessages in registerHolidayOpsSMTypes (line 40)
- SYS_MESSAGE_TYPE in registerHolidayOpsTypes (line 46)
- SM_TYPES in registerHolidayOpsTypes (line 46)
