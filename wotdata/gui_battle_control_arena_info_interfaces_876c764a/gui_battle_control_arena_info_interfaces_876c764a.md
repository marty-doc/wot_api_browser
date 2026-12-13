# gui.battle_control.arena_info.interfaces runtime API

- Module: gui.battle_control.arena_info.interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:58Z
- Symbols: 199
- Resources: 0

## Runtime symbols

### gui.battle_control.arena_info.interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "IAimingSoundsCtrl", 
    "IAnonymizerFakesController", 
    "IAppearanceCacheController", 
    "IArenaController", 
    "IArenaLoadController", 
    "IArenaPeriodController", 
    "IArenaVehiclesController", 
    "IAutoShootController", 
    "IBRVOIPController", 
    "IBattleController", 
    "IBattleFieldController", 
    "IBattleSpamController", 
    "IContactsAndPersonalInvitationsController", 
    "IContactsController", 
    "IMapZonesController", 
    "INitroController", 
    "IOverrideSettingsController", 
    "IPersonalInvitationsController", 
    "IPointsOfInterestController", 
    "IPrebattleSetupController", 
    "IPrebattleSetupsController", 
    "IProgressionController", 
    "IRadarController", 
    "ISpawnController", 
    "ITeamsBasesController", 
    "IVSEHUDSettingsController", 
    "IVehicleCountController", 
    "IVehiclesAndPersonalInvitationsController", 
    "IVehiclesAndPositionsController", 
    "IViewPointsController", 
    "IW2GTBattleController", 
    "ViewComponentsController", 
    "_SCOPE", 
    "absolute_import", 
    "typing"
  ]
}

### gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "startControl", 
    "stopControl", 
    "updateDispersion"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl.startControl

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl"
}

### gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl"
}

### gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl.updateDispersion

- Kind: method
- Signature: (self, shotFactor, multFactor, aimingFactor, idealFactor, dualAccMultFactor, dualAccFactor, idealDualAccFactor, hasDualAcc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl"
}

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "addBattleFriend", 
    "addBattleIgnored", 
    "addTmpIgnored", 
    "getCtrlScope", 
    "mute", 
    "removeBattleFriend", 
    "removeBattleIgnored", 
    "removeTmpIgnored", 
    "unmute"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.addBattleFriend

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
}

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.addBattleIgnored

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
}

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.addTmpIgnored

- Kind: method
- Signature: (self, avatarSessionID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
}

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
}

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.mute

- Kind: method
- Signature: (self, avatarSessionID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
}

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.removeBattleFriend

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
}

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.removeBattleIgnored

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
}

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.removeTmpIgnored

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
}

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.unmute

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
}

### gui.battle_control.arena_info.interfaces.IAppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getAppearance", 
    "reloadAppearance"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.battle_control.arena_info.interfaces.IAppearanceCacheController.getAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAppearanceCacheController"
}

### gui.battle_control.arena_info.interfaces.IAppearanceCacheController.reloadAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAppearanceCacheController"
}

### gui.battle_control.arena_info.interfaces.IArenaController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getControllerID", 
    "getCtrlScope", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.arena_info.interfaces.IArenaController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaController"
}

### gui.battle_control.arena_info.interfaces.IArenaController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaController"
}

### gui.battle_control.arena_info.interfaces.IArenaController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaController"
}

### gui.battle_control.arena_info.interfaces.IArenaController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaController"
}

### gui.battle_control.arena_info.interfaces.IArenaLoadController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "getCtrlScope", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

### gui.battle_control.arena_info.interfaces.IArenaLoadController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaLoadController"
}

### gui.battle_control.arena_info.interfaces.IArenaLoadController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaLoadController"
}

### gui.battle_control.arena_info.interfaces.IArenaLoadController.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaLoadController"
}

### gui.battle_control.arena_info.interfaces.IArenaLoadController.spaceLoadStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaLoadController"
}

### gui.battle_control.arena_info.interfaces.IArenaLoadController.updateSpaceLoadProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaLoadController"
}

### gui.battle_control.arena_info.interfaces.IArenaPeriodController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getCtrlScope", 
    "invalidatePeriodInfo", 
    "setPeriodInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

### gui.battle_control.arena_info.interfaces.IArenaPeriodController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaPeriodController"
}

### gui.battle_control.arena_info.interfaces.IArenaPeriodController.invalidatePeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaPeriodController"
}

### gui.battle_control.arena_info.interfaces.IArenaPeriodController.setPeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaPeriodController"
}

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

### gui.battle_control.arena_info.interfaces.IAutoShootController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "isBurstActive", 
    "processShootCmd", 
    "startControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.arena_info.interfaces.IAutoShootController.isBurstActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAutoShootController"
}

### gui.battle_control.arena_info.interfaces.IAutoShootController.processShootCmd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAutoShootController"
}

### gui.battle_control.arena_info.interfaces.IAutoShootController.startControl

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAutoShootController"
}

### gui.battle_control.arena_info.interfaces.IBRVOIPController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "isJoined", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

### gui.battle_control.arena_info.interfaces.IBRVOIPController.isJoined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.interfaces.IBRVOIPController"
}

### gui.battle_control.arena_info.interfaces.IBRVOIPController.isTeamVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.interfaces.IBRVOIPController"
}

### gui.battle_control.arena_info.interfaces.IBRVOIPController.isVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.interfaces.IBRVOIPController"
}

### gui.battle_control.arena_info.interfaces.IBRVOIPController.isVoipSupported

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.interfaces.IBRVOIPController"
}

### gui.battle_control.arena_info.interfaces.IBRVOIPController.toggleChannelConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBRVOIPController"
}

### gui.battle_control.arena_info.interfaces.IBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.interfaces.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleController"
}

### gui.battle_control.arena_info.interfaces.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleController"
}

### gui.battle_control.arena_info.interfaces.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleController"
}

### gui.battle_control.arena_info.interfaces.IBattleFieldController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getAliveVehicles", 
    "setVehicleData", 
    "setVehicleHealth", 
    "setVehicleVisible", 
    "stopVehicleVisual"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.battle_control.arena_info.interfaces.IBattleFieldController.getAliveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleFieldController"
}

### gui.battle_control.arena_info.interfaces.IBattleFieldController.setVehicleData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleFieldController"
}

### gui.battle_control.arena_info.interfaces.IBattleFieldController.setVehicleHealth

- Kind: method
- Signature: (self, vehicleID, newHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleFieldController"
}

### gui.battle_control.arena_info.interfaces.IBattleFieldController.setVehicleVisible

- Kind: method
- Signature: (self, vehicleID, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleFieldController"
}

### gui.battle_control.arena_info.interfaces.IBattleFieldController.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleFieldController"
}

### gui.battle_control.arena_info.interfaces.IBattleSpamController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "filterAllyHitMessage", 
    "filterAutoShootTracerSound", 
    "filterFullscreenEffects", 
    "filterMarkersHitState"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.arena_info.interfaces.IBattleSpamController.filterAllyHitMessage

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleSpamController"
}

### gui.battle_control.arena_info.interfaces.IBattleSpamController.filterAutoShootTracerSound

- Kind: method
- Signature: (self, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleSpamController"
}

### gui.battle_control.arena_info.interfaces.IBattleSpamController.filterFullscreenEffects

- Kind: method
- Signature: (self, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleSpamController"
}

### gui.battle_control.arena_info.interfaces.IBattleSpamController.filterMarkersHitState

- Kind: method
- Signature: (self, targetID, stateKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleSpamController"
}

### gui.battle_control.arena_info.interfaces.IContactsAndPersonalInvitationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getCtrlScope"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IContactsController", 
    "gui.battle_control.arena_info.interfaces.IPersonalInvitationsController"
  ]
}

### gui.battle_control.arena_info.interfaces.IContactsAndPersonalInvitationsController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IContactsAndPersonalInvitationsController"
}

### gui.battle_control.arena_info.interfaces.IContactsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getCtrlScope", 
    "invalidateUserTags", 
    "invalidateUsersTags"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

### gui.battle_control.arena_info.interfaces.IContactsController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IContactsController"
}

### gui.battle_control.arena_info.interfaces.IContactsController.invalidateUserTags

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IContactsController"
}

### gui.battle_control.arena_info.interfaces.IContactsController.invalidateUsersTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IContactsController"
}

### gui.battle_control.arena_info.interfaces.IMapZonesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "addMarkerToZone", 
    "addTransformedZone", 
    "enterRandomEventZone", 
    "enterWeatherZone", 
    "exitRandomEventZone", 
    "exitWeatherZone", 
    "getTransformedZones", 
    "getZoneMarkers", 
    "onMarkerFromZoneRemoved", 
    "onMarkerProgressUpdated", 
    "onMarkerToZoneAdded", 
    "onTransformedZoneRemoved", 
    "onZoneTransformed", 
    "removeMarkerFromZone", 
    "removeRandomEventZone", 
    "removeTransformedZone", 
    "removeWeatherZone"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.arena_info.interfaces.IMapZonesController.addMarkerToZone

- Kind: method
- Signature: (self, zoneMarkerAccess, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

### gui.battle_control.arena_info.interfaces.IMapZonesController.addTransformedZone

- Kind: method
- Signature: (self, zoneAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

### gui.battle_control.arena_info.interfaces.IMapZonesController.enterRandomEventZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

### gui.battle_control.arena_info.interfaces.IMapZonesController.enterWeatherZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

### gui.battle_control.arena_info.interfaces.IMapZonesController.exitRandomEventZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

### gui.battle_control.arena_info.interfaces.IMapZonesController.exitWeatherZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

### gui.battle_control.arena_info.interfaces.IMapZonesController.getTransformedZones

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

### gui.battle_control.arena_info.interfaces.IMapZonesController.getZoneMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

### gui.battle_control.arena_info.interfaces.IMapZonesController.removeMarkerFromZone

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

### gui.battle_control.arena_info.interfaces.IMapZonesController.removeRandomEventZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

### gui.battle_control.arena_info.interfaces.IMapZonesController.removeTransformedZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

### gui.battle_control.arena_info.interfaces.IMapZonesController.removeWeatherZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

### gui.battle_control.arena_info.interfaces.INitroController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "processNitroCmd", 
    "startControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.arena_info.interfaces.INitroController.processNitroCmd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.INitroController"
}

### gui.battle_control.arena_info.interfaces.INitroController.startControl

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.INitroController"
}

### gui.battle_control.arena_info.interfaces.IOverrideSettingsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "defaultTab", 
    "disabledTabs", 
    "getCtrlScope"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

### gui.battle_control.arena_info.interfaces.IOverrideSettingsController.defaultTab

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.interfaces.IOverrideSettingsController"
}

### gui.battle_control.arena_info.interfaces.IOverrideSettingsController.disabledTabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.interfaces.IOverrideSettingsController"
}

### gui.battle_control.arena_info.interfaces.IOverrideSettingsController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IOverrideSettingsController"
}

### gui.battle_control.arena_info.interfaces.IPersonalInvitationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getCtrlScope", 
    "invalidateInvitationsStatuses"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

### gui.battle_control.arena_info.interfaces.IPersonalInvitationsController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPersonalInvitationsController"
}

### gui.battle_control.arena_info.interfaces.IPersonalInvitationsController.invalidateInvitationsStatuses

- Kind: method
- Signature: (self, vos, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPersonalInvitationsController"
}

### gui.battle_control.arena_info.interfaces.IPointsOfInterestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getPoiEntity", 
    "getPoiState", 
    "getVehicleCapturingPoiGO", 
    "onPoiCaptured", 
    "onPoiEquipmentUsed", 
    "onPoiInvaderDestroyed"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.arena_info.interfaces.IPointsOfInterestController.getPoiEntity

- Kind: method
- Signature: (poiID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPointsOfInterestController"
}

### gui.battle_control.arena_info.interfaces.IPointsOfInterestController.getPoiState

- Kind: method
- Signature: (poiID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPointsOfInterestController"
}

### gui.battle_control.arena_info.interfaces.IPointsOfInterestController.getVehicleCapturingPoiGO

- Kind: method
- Signature: (self, poiName, entityGameObject, vehicleID, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPointsOfInterestController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "chooseVehicle", 
    "confirmVehicleSelection", 
    "getCtrlScope", 
    "getCurrentGUIVehicle", 
    "getCurrentVehicleInfo", 
    "getVehiclesList", 
    "isSelectionConfirmed", 
    "isVehicleStateIndicatorAllowed", 
    "onBattleStarted", 
    "onSelectionConfirmed", 
    "onTeammateSelectionStatuses", 
    "onVehicleChanged", 
    "onVehiclesListUpdated", 
    "setAvailableVehicles", 
    "switchPrebattleSetup", 
    "updateConfirmationStatuses", 
    "updateSpawnPoints", 
    "updateVehicleInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.chooseVehicle

- Kind: method
- Signature: (self, newCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.confirmVehicleSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.getCurrentGUIVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.getCurrentVehicleInfo

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.getVehiclesList

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.isSelectionConfirmed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.isVehicleStateIndicatorAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.setAvailableVehicles

- Kind: method
- Signature: (self, vehiclesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.switchPrebattleSetup

- Kind: method
- Signature: (self, groupID, layoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.updateConfirmationStatuses

- Kind: method
- Signature: (self, newStatuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.updateSpawnPoints

- Kind: method
- Signature: (self, spawnPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.updateVehicleInfo

- Kind: method
- Signature: (self, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "getCtrlScope", 
    "getPrebattleSetupsVehicle", 
    "getPrebattleVehicleID", 
    "getSlotItem", 
    "isArenaLoaded", 
    "isSelectionStarted", 
    "onCurrentShellUpdate", 
    "setCrew", 
    "setDisabledSwitches", 
    "setDynSlotType", 
    "setEnhancements", 
    "setPlayerVehicle", 
    "setPostProgression", 
    "setRespawnReloadFactor", 
    "setSetups", 
    "setSetupsIndexes", 
    "setSiegeState", 
    "setVehicleAttrs", 
    "stopSelection", 
    "switchLayout"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController", 
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.getPrebattleSetupsVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.getPrebattleVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.getSlotItem

- Kind: method
- Signature: (self, group, layout, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.isArenaLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.isSelectionStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.onCurrentShellUpdate

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setCrew

- Kind: method
- Signature: (self, vehicleID, crew)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setDisabledSwitches

- Kind: method
- Signature: (self, vehicleID, groupIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setDynSlotType

- Kind: method
- Signature: (self, vehicleID, dynSlotTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setEnhancements

- Kind: method
- Signature: (self, vehicleID, enhancements)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setPlayerVehicle

- Kind: method
- Signature: (self, vehicleID, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setPostProgression

- Kind: method
- Signature: (self, vehicleID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setRespawnReloadFactor

- Kind: method
- Signature: (self, vehicleID, reloadFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setSetups

- Kind: method
- Signature: (self, vehicleID, setups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setSetupsIndexes

- Kind: method
- Signature: (self, vehicleID, setupsIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setSiegeState

- Kind: method
- Signature: (self, vehicleID, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setVehicleAttrs

- Kind: method
- Signature: (self, vehicleID, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.stopSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.switchLayout

- Kind: method
- Signature: (self, groupID, layoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "addRuntimeView", 
    "getCurrentVehicle", 
    "getCurrentVehicleLevel", 
    "getInstalledOnVehicleAnalogByIntCD", 
    "getModule", 
    "getWindowCtrl", 
    "isModuleSelected", 
    "isVehicleReady", 
    "maxLevel", 
    "mayInstallModule", 
    "mayInstallModuleOnVehicle", 
    "onVehicleUpgradeFinished", 
    "onVehicleUpgradeStarted", 
    "removeRuntimeView", 
    "setAverageBattleLevel", 
    "updateVehicleReadinessTime", 
    "updateVehicleXP", 
    "updateXP", 
    "vehicleUpgradeRequest", 
    "vehicleUpgradeResponse", 
    "vehicleVisualChangingFinished", 
    "vehicleVisualChangingStarted"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

### gui.battle_control.arena_info.interfaces.IProgressionController.addRuntimeView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.getCurrentVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.getCurrentVehicleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.getInstalledOnVehicleAnalogByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.getModule

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.getWindowCtrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.isModuleSelected

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.isVehicleReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.maxLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.mayInstallModule

- Kind: method
- Signature: (self, moduleItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.mayInstallModuleOnVehicle

- Kind: method
- Signature: (self, moduleItem, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.removeRuntimeView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.setAverageBattleLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.updateVehicleReadinessTime

- Kind: method
- Signature: (self, cooldownTime, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.updateVehicleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.updateXP

- Kind: method
- Signature: (self, xp, observedVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.vehicleUpgradeRequest

- Kind: method
- Signature: (self, intCD, moduleItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.vehicleUpgradeResponse

- Kind: method
- Signature: (self, intCD, successfullyProcessed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.vehicleVisualChangingFinished

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IProgressionController.vehicleVisualChangingStarted

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

### gui.battle_control.arena_info.interfaces.IRadarController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "activateRadar", 
    "addRuntimeView", 
    "removeRuntimeView", 
    "updateRadarReadiness", 
    "updateRadarReadinessTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.interfaces.IRadarController.activateRadar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IRadarController"
}

### gui.battle_control.arena_info.interfaces.IRadarController.addRuntimeView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IRadarController"
}

### gui.battle_control.arena_info.interfaces.IRadarController.removeRuntimeView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IRadarController"
}

### gui.battle_control.arena_info.interfaces.IRadarController.updateRadarReadiness

- Kind: method
- Signature: (self, isReady)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IRadarController"
}

### gui.battle_control.arena_info.interfaces.IRadarController.updateRadarReadinessTime

- Kind: method
- Signature: (self, radarReadinessTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IRadarController"
}

### gui.battle_control.arena_info.interfaces.ISpawnController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "showSpawnPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.interfaces.ISpawnController.showSpawnPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.ISpawnController"
}

### gui.battle_control.arena_info.interfaces.ITeamsBasesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getCtrlScope", 
    "invalidateTeamBaseCaptured", 
    "invalidateTeamBasePoints", 
    "removeTeamsBases"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

### gui.battle_control.arena_info.interfaces.ITeamsBasesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.ITeamsBasesController"
}

### gui.battle_control.arena_info.interfaces.ITeamsBasesController.invalidateTeamBaseCaptured

- Kind: method
- Signature: (self, baseTeam, baseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.ITeamsBasesController"
}

### gui.battle_control.arena_info.interfaces.ITeamsBasesController.invalidateTeamBasePoints

- Kind: method
- Signature: (self, baseTeam, baseID, points, timeLeft, invadersCnt, capturingStopped)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.ITeamsBasesController"
}

### gui.battle_control.arena_info.interfaces.ITeamsBasesController.removeTeamsBases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.ITeamsBasesController"
}

### gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getItemSettings", 
    "getSettings", 
    "onItemSettingsChanged", 
    "onSettingsChanged", 
    "setItemSettings", 
    "setSettings"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController.getItemSettings

- Kind: method
- Signature: (self, settingsID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController"
}

### gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController.getSettings

- Kind: method
- Signature: (self, settingsID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController"
}

### gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController.setItemSettings

- Kind: method
- Signature: (self, settingsID, itemID, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController"
}

### gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController.setSettings

- Kind: method
- Signature: (self, settingsID, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController"
}

### gui.battle_control.arena_info.interfaces.IVehicleCountController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "updateAttachedVehicle", 
    "updateLives"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

### gui.battle_control.arena_info.interfaces.IVehicleCountController.updateAttachedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IVehicleCountController"
}

### gui.battle_control.arena_info.interfaces.IVehicleCountController.updateLives

- Kind: method
- Signature: (self, lives)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IVehicleCountController"
}

### gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getCtrlScope"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController", 
    "gui.battle_control.arena_info.interfaces.IPersonalInvitationsController"
  ]
}

### gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController"
}

### gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getCtrlScope", 
    "updatePositions"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController"
}

### gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController.updatePositions

- Kind: method
- Signature: (self, iterator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController"
}

### gui.battle_control.arena_info.interfaces.IViewPointsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getCtrlScope", 
    "updateAttachedVehicle", 
    "updateViewPoints"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

### gui.battle_control.arena_info.interfaces.IViewPointsController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IViewPointsController"
}

### gui.battle_control.arena_info.interfaces.IViewPointsController.updateAttachedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IViewPointsController"
}

### gui.battle_control.arena_info.interfaces.IViewPointsController.updateViewPoints

- Kind: method
- Signature: (self, viewPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IViewPointsController"
}

### gui.battle_control.arena_info.interfaces.IW2GTBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getCtrlScope", 
    "isActive", 
    "isArenaSuitable", 
    "onStageChanged"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.battle_control.arena_info.interfaces.IW2GTBattleController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IW2GTBattleController"
}

### gui.battle_control.arena_info.interfaces.IW2GTBattleController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.interfaces.IW2GTBattleController"
}

### gui.battle_control.arena_info.interfaces.IW2GTBattleController.isArenaSuitable

- Kind: method
- Signature: (self, arena)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.IW2GTBattleController"
}

### gui.battle_control.arena_info.interfaces.ViewComponentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_viewComponents", 
    "clearViewComponents", 
    "setViewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

### gui.battle_control.arena_info.interfaces.ViewComponentsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.ViewComponentsController"
}

### gui.battle_control.arena_info.interfaces.ViewComponentsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.interfaces.ViewComponentsController"
}

### gui.battle_control.arena_info.interfaces._SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CONTACTS", 
    "INVITATIONS", 
    "LOAD", 
    "OVERRIDE_SETTINGS", 
    "PERIOD", 
    "POSITIONS", 
    "TEAMS_BASES", 
    "VEHICLES", 
    "VIEW_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl.startControl (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl.stopControl (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl.updateDispersion (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.addBattleFriend (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.addBattleIgnored (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.addTmpIgnored (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.mute (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.removeBattleFriend (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.removeBattleIgnored (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.removeTmpIgnored (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.unmute (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IAppearanceCacheController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IAppearanceCacheController.getAppearance (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAppearanceCacheController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IAppearanceCacheController.reloadAppearance (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAppearanceCacheController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IArenaController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaController.getControllerID (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaController.startControl (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaController.stopControl (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IArenaLoadController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaLoadController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaLoadController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaLoadController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaLoadController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaLoadController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IArenaPeriodController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaPeriodController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaPeriodController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaPeriodController.invalidatePeriodInfo (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaPeriodController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaPeriodController.setPeriodInfo (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaPeriodController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IAutoShootController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IAutoShootController.isBurstActive (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAutoShootController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IAutoShootController.processShootCmd (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAutoShootController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IAutoShootController.startControl (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAutoShootController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IBRVOIPController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IBRVOIPController.toggleChannelConnection (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBRVOIPController — DECLARES_PROPERTY → gui.battle_control.arena_info.interfaces.IBRVOIPController.isJoined (Runtime property descriptor)
- gui.battle_control.arena_info.interfaces.IBRVOIPController — DECLARES_PROPERTY → gui.battle_control.arena_info.interfaces.IBRVOIPController.isTeamVoipEnabled (Runtime property descriptor)
- gui.battle_control.arena_info.interfaces.IBRVOIPController — DECLARES_PROPERTY → gui.battle_control.arena_info.interfaces.IBRVOIPController.isVoipEnabled (Runtime property descriptor)
- gui.battle_control.arena_info.interfaces.IBRVOIPController — DECLARES_PROPERTY → gui.battle_control.arena_info.interfaces.IBRVOIPController.isVoipSupported (Runtime property descriptor)
- gui.battle_control.arena_info.interfaces.IBRVOIPController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IBattleController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IBattleFieldController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IBattleFieldController.getAliveVehicles (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleFieldController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IBattleFieldController.setVehicleData (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleFieldController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IBattleFieldController.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleFieldController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IBattleFieldController.setVehicleVisible (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleFieldController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IBattleFieldController.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleFieldController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IBattleSpamController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IBattleSpamController.filterAllyHitMessage (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleSpamController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IBattleSpamController.filterAutoShootTracerSound (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleSpamController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IBattleSpamController.filterFullscreenEffects (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleSpamController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IBattleSpamController.filterMarkersHitState (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleSpamController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IContactsAndPersonalInvitationsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IContactsAndPersonalInvitationsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IContactsAndPersonalInvitationsController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IContactsAndPersonalInvitationsController — INHERITS → gui.battle_control.arena_info.interfaces.IPersonalInvitationsController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IContactsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IContactsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IContactsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IContactsController.invalidateUserTags (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IContactsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IContactsController.invalidateUsersTags (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IContactsController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IMapZonesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IMapZonesController.addMarkerToZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IMapZonesController.addTransformedZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IMapZonesController.enterRandomEventZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IMapZonesController.enterWeatherZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IMapZonesController.exitRandomEventZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IMapZonesController.exitWeatherZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IMapZonesController.getTransformedZones (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IMapZonesController.getZoneMarkers (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IMapZonesController.removeMarkerFromZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IMapZonesController.removeRandomEventZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IMapZonesController.removeTransformedZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IMapZonesController.removeWeatherZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.INitroController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.INitroController.processNitroCmd (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.INitroController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.INitroController.startControl (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.INitroController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IOverrideSettingsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IOverrideSettingsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IOverrideSettingsController — DECLARES_PROPERTY → gui.battle_control.arena_info.interfaces.IOverrideSettingsController.defaultTab (Runtime property descriptor)
- gui.battle_control.arena_info.interfaces.IOverrideSettingsController — DECLARES_PROPERTY → gui.battle_control.arena_info.interfaces.IOverrideSettingsController.disabledTabs (Runtime property descriptor)
- gui.battle_control.arena_info.interfaces.IOverrideSettingsController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IPersonalInvitationsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPersonalInvitationsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPersonalInvitationsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPersonalInvitationsController.invalidateInvitationsStatuses (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPersonalInvitationsController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IPointsOfInterestController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPointsOfInterestController.getPoiEntity (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPointsOfInterestController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPointsOfInterestController.getPoiState (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPointsOfInterestController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPointsOfInterestController.getVehicleCapturingPoiGO (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPointsOfInterestController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupController.chooseVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupController.confirmVehicleSelection (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupController.getCurrentGUIVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupController.getCurrentVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupController.getVehiclesList (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupController.isSelectionConfirmed (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupController.isVehicleStateIndicatorAllowed (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupController.setAvailableVehicles (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupController.switchPrebattleSetup (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupController.updateConfirmationStatuses (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupController.updateSpawnPoints (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupController.updateVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController — INHERITS → gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.getPrebattleSetupsVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.getPrebattleVehicleID (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.getSlotItem (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.isArenaLoaded (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.isSelectionStarted (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.onCurrentShellUpdate (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setCrew (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setDisabledSwitches (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setDynSlotType (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setEnhancements (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setPostProgression (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setRespawnReloadFactor (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setSetups (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setSetupsIndexes (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setSiegeState (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setVehicleAttrs (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.stopSelection (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.switchLayout (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController — INHERITS → gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.addRuntimeView (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.getCurrentVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.getCurrentVehicleLevel (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.getInstalledOnVehicleAnalogByIntCD (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.getModule (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.getWindowCtrl (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.isModuleSelected (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.isVehicleReady (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.mayInstallModule (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.mayInstallModuleOnVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.removeRuntimeView (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.setAverageBattleLevel (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.updateVehicleReadinessTime (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.updateVehicleXP (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.updateXP (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.vehicleUpgradeRequest (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.vehicleUpgradeResponse (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.vehicleVisualChangingFinished (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IProgressionController.vehicleVisualChangingStarted (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController — DECLARES_PROPERTY → gui.battle_control.arena_info.interfaces.IProgressionController.maxLevel (Runtime property descriptor)
- gui.battle_control.arena_info.interfaces.IProgressionController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IRadarController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IRadarController.activateRadar (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IRadarController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IRadarController.addRuntimeView (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IRadarController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IRadarController.removeRuntimeView (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IRadarController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IRadarController.updateRadarReadiness (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IRadarController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IRadarController.updateRadarReadinessTime (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IRadarController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.ISpawnController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.ISpawnController.showSpawnPoints (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.ISpawnController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.ITeamsBasesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.ITeamsBasesController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.ITeamsBasesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.ITeamsBasesController.invalidateTeamBaseCaptured (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.ITeamsBasesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.ITeamsBasesController.invalidateTeamBasePoints (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.ITeamsBasesController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.ITeamsBasesController.removeTeamsBases (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.ITeamsBasesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController.getItemSettings (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController.getSettings (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController.setItemSettings (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController.setSettings (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IVehicleCountController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IVehicleCountController.updateAttachedVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IVehicleCountController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IVehicleCountController.updateLives (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IVehicleCountController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IVehicleCountController — INHERITS → gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController — INHERITS → gui.battle_control.arena_info.interfaces.IPersonalInvitationsController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController.updatePositions (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IViewPointsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IViewPointsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IViewPointsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IViewPointsController.updateAttachedVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IViewPointsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IViewPointsController.updateViewPoints (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IViewPointsController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IW2GTBattleController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IW2GTBattleController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IW2GTBattleController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.IW2GTBattleController.isArenaSuitable (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IW2GTBattleController — DECLARES_PROPERTY → gui.battle_control.arena_info.interfaces.IW2GTBattleController.isActive (Runtime property descriptor)
- gui.battle_control.arena_info.interfaces.IW2GTBattleController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IW2GTBattleController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.ViewComponentsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.ViewComponentsController — DECLARES_METHOD → gui.battle_control.arena_info.interfaces.ViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.ViewComponentsController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces._SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:58Z | runtime_introspection | Read-only REPL inventory: 199 symbols and 208 relationships.
