# comp7_light.gui.battle_control.controllers.repositories runtime API

- Module: comp7_light.gui.battle_control.controllers.repositories
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:30Z
- Symbols: 100
- Resources: 0

## Runtime symbols

### comp7_light.gui.battle_control.controllers.repositories

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ClassicControllersRepository", 
    "Comp7AppearanceCacheController", 
    "Comp7BattleSoundController", 
    "Comp7LightControllerRepository", 
    "Comp7VOIPController", 
    "Comp7VehicleBanController", 
    "IComp7LightController", 
    "PrebattleSetupController", 
    "absolute_import", 
    "dependency"
  ]
}

### comp7_light.gui.battle_control.controllers.repositories.ClassicControllersRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAppearanceCacheController", 
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
  ]
}

### comp7_light.gui.battle_control.controllers.repositories.ClassicControllersRepository._getAppearanceCacheController

- Kind: method
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.ClassicControllersRepository"
}

### comp7_light.gui.battle_control.controllers.repositories.ClassicControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.ClassicControllersRepository"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "reloadAppearance", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
  ]
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController.reloadAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7BattleSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initializeSoundPlayers", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
  ]
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7BattleSoundController._initializeSoundPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7BattleSoundController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7BattleSoundController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7BattleSoundController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7BattleSoundController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7BattleSoundController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7LightControllerRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7LightControllerRepository__comp7LightController", 
    "_getAppearanceCacheController", 
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ClassicControllersRepository"
  ]
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7LightControllerRepository._getAppearanceCacheController

- Kind: method
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7LightControllerRepository"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7LightControllerRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7LightControllerRepository"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_Comp7VOIPController__VOIPManager", 
    "_Comp7VOIPController__arenaBonusType", 
    "_Comp7VOIPController__clearCooldown", 
    "_Comp7VOIPController__cooldownCallback", 
    "_Comp7VOIPController__getMessage", 
    "_Comp7VOIPController__handleKeyEvent", 
    "_Comp7VOIPController__isSoloPlayer", 
    "_Comp7VOIPController__isTeamChannelAvailable", 
    "_Comp7VOIPController__messageShown", 
    "_Comp7VOIPController__onChannelAvailable", 
    "_Comp7VOIPController__restoreChannelState", 
    "_Comp7VOIPController__sessionProvider", 
    "_Comp7VOIPController__subscribe", 
    "_Comp7VOIPController__tryActivateVOIP", 
    "_Comp7VOIPController__tryShowInfoMessage", 
    "_Comp7VOIPController__unsubscribe", 
    "arenaLoadCompleted", 
    "getControllerID", 
    "isJoined", 
    "isTeamChannelAvailable", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "startControl", 
    "stopControl", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "comp7_core.gui.battle_control.interfaces.IComp7VOIPController"
  ]
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__VOIPManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__arenaBonusType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__clearCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__isSoloPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__onChannelAvailable

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__restoreChannelState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__tryActivateVOIP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__tryShowInfoMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.isJoined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.isTeamChannelAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.isTeamVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.isVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.isVoipSupported

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.startControl

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.toggleChannelConnection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_Comp7VehicleBanController__updatePhase", 
    "bannedVehicles", 
    "candidatesForBan", 
    "chooseVehicleForBan", 
    "confirmBanVehicle", 
    "getArenaPrebattlePhase", 
    "getControllerID", 
    "getPlayerChoiceForBan", 
    "getVehicleCopies", 
    "isVehicleBanEnabled", 
    "startControl", 
    "stopControl", 
    "updatePlayersChoiceForBan", 
    "updateVehicleCopiesInfo", 
    "vehicleBanEndTime", 
    "vehiclePrepickEndTime", 
    "vehiclesListForBan"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController._Comp7VehicleBanController__updatePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.bannedVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.candidatesForBan

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.chooseVehicleForBan

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.confirmBanVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getArenaPrebattlePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getPlayerChoiceForBan

- Kind: method
- Signature: (self, playerDatabaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getVehicleCopies

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.isVehicleBanEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.startControl

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.updatePlayersChoiceForBan

- Kind: method
- Signature: (self, playersChoiceForBan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.updateVehicleCopiesInfo

- Kind: method
- Signature: (self, vehicleCopiesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.vehicleBanEndTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.vehiclePrepickEndTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.vehiclesListForBan

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.IComp7LightController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_PrebattleSetupController__extendWithDataFromList", 
    "_PrebattleSetupController__makeGUIVehicle", 
    "_PrebattleSetupController__sessionProvider", 
    "_PrebattleSetupController__updatePeriod", 
    "_updatePreBattleSetup", 
    "chooseVehicle", 
    "confirmVehicleSelection", 
    "getControllerID", 
    "getCurrentGUIVehicle", 
    "getCurrentVehicleInfo", 
    "getVehicleHealth", 
    "getVehiclesList", 
    "invalidatePeriodInfo", 
    "isSelectionConfirmed", 
    "isVehicleStateIndicatorAllowed", 
    "setAvailableVehicles", 
    "setPeriodInfo", 
    "startControl", 
    "stopControl", 
    "switchPrebattleSetup", 
    "updateConfirmationStatuses", 
    "updateSpawnPoints", 
    "updateVehicleInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
  ]
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController._PrebattleSetupController__extendWithDataFromList

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController._PrebattleSetupController__makeGUIVehicle

- Kind: method
- Signature: (vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController._PrebattleSetupController__updatePeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController._updatePreBattleSetup

- Kind: method
- Signature: (self, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.chooseVehicle

- Kind: method
- Signature: (self, newCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.confirmVehicleSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.getCurrentGUIVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.getCurrentVehicleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.getVehicleHealth

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.getVehiclesList

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.invalidatePeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.isSelectionConfirmed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.isVehicleStateIndicatorAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.setAvailableVehicles

- Kind: method
- Signature: (self, vehiclesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.setPeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.switchPrebattleSetup

- Kind: method
- Signature: (self, groupID, layoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.updateConfirmationStatuses

- Kind: method
- Signature: (self, newStatuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.updateSpawnPoints

- Kind: method
- Signature: (self, spawnPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

### comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.updateVehicleInfo

- Kind: method
- Signature: (self, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.battle_control.controllers.repositories.ClassicControllersRepository — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.ClassicControllersRepository._getAppearanceCacheController (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.ClassicControllersRepository — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.ClassicControllersRepository.create (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.ClassicControllersRepository — INHERITS → gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- comp7_light.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController.arenaLoadCompleted (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController.reloadAppearance (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController.stopControl (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController — INHERITS → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)
- comp7_light.gui.battle_control.controllers.repositories.Comp7BattleSoundController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7BattleSoundController._initializeSoundPlayers (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7BattleSoundController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7BattleSoundController.startControl (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7BattleSoundController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7BattleSoundController.stopControl (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7BattleSoundController — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController (Runtime class __bases__)
- comp7_light.gui.battle_control.controllers.repositories.Comp7LightControllerRepository — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7LightControllerRepository._getAppearanceCacheController (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7LightControllerRepository — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7LightControllerRepository.create (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7LightControllerRepository — INHERITS → gui.battle_control.controllers.repositories.ClassicControllersRepository (Runtime class __bases__)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__clearCooldown (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__getMessage (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__handleKeyEvent (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__isSoloPlayer (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__onChannelAvailable (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__restoreChannelState (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__subscribe (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__tryActivateVOIP (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__tryShowInfoMessage (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__unsubscribe (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.arenaLoadCompleted (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.getControllerID (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.startControl (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.stopControl (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.toggleChannelConnection (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_PROPERTY → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__VOIPManager (Runtime property descriptor)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_PROPERTY → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__arenaBonusType (Runtime property descriptor)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_PROPERTY → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.isJoined (Runtime property descriptor)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_PROPERTY → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.isTeamChannelAvailable (Runtime property descriptor)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_PROPERTY → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.isTeamVoipEnabled (Runtime property descriptor)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_PROPERTY → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.isVoipEnabled (Runtime property descriptor)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — DECLARES_PROPERTY → comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController.isVoipSupported (Runtime property descriptor)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VOIPController — INHERITS → comp7_core.gui.battle_control.interfaces.IComp7VOIPController (Runtime class __bases__)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController._Comp7VehicleBanController__updatePhase (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.chooseVehicleForBan (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.confirmBanVehicle (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getArenaPrebattlePhase (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getControllerID (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getPlayerChoiceForBan (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getVehicleCopies (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.startControl (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.stopControl (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.updatePlayersChoiceForBan (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.updateVehicleCopiesInfo (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_PROPERTY → comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.bannedVehicles (Runtime property descriptor)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_PROPERTY → comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.candidatesForBan (Runtime property descriptor)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_PROPERTY → comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.isVehicleBanEnabled (Runtime property descriptor)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_PROPERTY → comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.vehicleBanEndTime (Runtime property descriptor)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_PROPERTY → comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.vehiclePrepickEndTime (Runtime property descriptor)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController — DECLARES_PROPERTY → comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController.vehiclesListForBan (Runtime property descriptor)
- comp7_light.gui.battle_control.controllers.repositories.Comp7VehicleBanController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.battle_control.controllers.repositories.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.battle_control.controllers.repositories.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController._PrebattleSetupController__extendWithDataFromList (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController._PrebattleSetupController__makeGUIVehicle (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController._PrebattleSetupController__updatePeriod (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController._updatePreBattleSetup (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.chooseVehicle (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.confirmVehicleSelection (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.getControllerID (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.getCurrentGUIVehicle (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.getCurrentVehicleInfo (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.getVehicleHealth (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.getVehiclesList (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.invalidatePeriodInfo (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.isSelectionConfirmed (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.isVehicleStateIndicatorAllowed (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.setAvailableVehicles (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.setPeriodInfo (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.startControl (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.stopControl (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.switchPrebattleSetup (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.updateConfirmationStatuses (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.updateSpawnPoints (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — DECLARES_METHOD → comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController.updateVehicleInfo (Runtime class dictionary)
- comp7_light.gui.battle_control.controllers.repositories.PrebattleSetupController — INHERITS → gui.battle_control.arena_info.interfaces.IPrebattleSetupController (Runtime class __bases__)
- comp7_light.gui.battle_control.controllers.repositories — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:30Z | runtime_introspection | Read-only REPL inventory: 100 symbols and 101 relationships.
