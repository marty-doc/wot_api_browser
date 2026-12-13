# gui.impl.battle.shared.vehicle.gun_state_presenter runtime API

- Module: gui.impl.battle.shared.vehicle.gun_state_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:35Z
- Symbols: 98
- Resources: 0

## Runtime symbols

### gui.impl.battle.shared.vehicle.gun_state_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "GunStateModel", 
    "GunStatePresenter", 
    "GunType", 
    "IBattleSessionProvider", 
    "R", 
    "ReloadStatus", 
    "ReloadType", 
    "SHELL_SET_RESULT", 
    "VehicleMechanicKeys", 
    "ViewComponent", 
    "_RELOAD_ALIAS_BY_TYPE", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "secondsToMS", 
    "typing"
  ]
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getCurrentShellQuantity", 
    "getGunType", 
    "getIsShotAvailable", 
    "getReloadMechanicType", 
    "getReloadStatus", 
    "getReloadTimerType", 
    "reloadTimer", 
    "setCurrentShellQuantity", 
    "setGunType", 
    "setIsShotAvailable", 
    "setReloadMechanicType", 
    "setReloadStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.getCurrentShellQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.getGunType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.getIsShotAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.getReloadMechanicType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.getReloadStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.getReloadTimerType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.reloadTimer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.setCurrentShellQuantity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.setGunType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.setIsShotAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.setReloadMechanicType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.setReloadStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_GunStatePresenter__applyGunSettings", 
    "_GunStatePresenter__applyReloadState", 
    "_GunStatePresenter__disablePresenter", 
    "_GunStatePresenter__onCurrentShellChanged", 
    "_GunStatePresenter__onGunReloadTimeSet", 
    "_GunStatePresenter__onGunSettingsSet", 
    "_GunStatePresenter__onShellsCleared", 
    "_GunStatePresenter__onShellsUpdated", 
    "_GunStatePresenter__onSwitchToPostmortem", 
    "_GunStatePresenter__resetModel", 
    "_GunStatePresenter__resolveGunType", 
    "_GunStatePresenter__resolveReloadingType", 
    "_GunStatePresenter__sessionProvider", 
    "_GunStatePresenter__setUpPresenter", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__applyGunSettings

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__applyReloadState

- Kind: method
- Signature: (self, snapshot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__disablePresenter

- Kind: method
- Signature: (self, reloadingType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__onGunReloadTimeSet

- Kind: method
- Signature: (self, _, state, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__onGunSettingsSet

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__onShellsCleared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__onShellsUpdated

- Kind: method
- Signature: (self, intCD, quantity, quantityInClip, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__onSwitchToPostmortem

- Kind: method
- Signature: (self, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__resetModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__resolveGunType

- Kind: method
- Signature: (gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__resolveReloadingType

- Kind: method
- Signature: (gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__setUpPresenter

- Kind: method
- Signature: (self, reloadingType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.GunType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AUTORELOAD", 
    "CONTROLLABLE", 
    "DUALGUN", 
    "SIMPLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ReloadStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "EMPTY", 
    "READY", 
    "RELOADING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ReloadType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AUTOLOADERCLIP", 
    "CASSETTECLIP", 
    "CONTROLLABLERELOAD", 
    "EXTRASHOTCLIP", 
    "SHELLCALIBRATIONCLIP", 
    "STANDARD", 
    "UNLIMITEDCLIP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.SHELL_SET_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ADDED", 
    "CASSETTE_RELOAD", 
    "CURRENT", 
    "UNDEFINED", 
    "UPDATED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.battle.shared.vehicle.gun_state_presenter.secondsToMS

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel._initialize (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.getCurrentShellQuantity (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.getGunType (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.getIsShotAvailable (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.getReloadMechanicType (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.getReloadStatus (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.getReloadTimerType (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.setCurrentShellQuantity (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.setGunType (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.setIsShotAvailable (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.setReloadMechanicType (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.setReloadStatus (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel.reloadTimer (Runtime property descriptor)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStateModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__applyGunSettings (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__applyReloadState (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__disablePresenter (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__onGunReloadTimeSet (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__onGunSettingsSet (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__onShellsCleared (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__onShellsUpdated (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__onSwitchToPostmortem (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__resetModel (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__resolveGunType (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__resolveReloadingType (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._GunStatePresenter__setUpPresenter (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._finalize (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._getEvents (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter._onLoading (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter.viewModel (Runtime property descriptor)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunStatePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.battle.shared.vehicle.gun_state_presenter.GunType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.shared.vehicle.gun_state_presenter.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ReloadStatus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ReloadType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.shared.vehicle.gun_state_presenter.SHELL_SET_RESULT — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.shared.vehicle.gun_state_presenter.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.battle.shared.vehicle.gun_state_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.battle.shared.vehicle.gun_state_presenter — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.battle.shared.vehicle.gun_state_presenter — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.battle.shared.vehicle.gun_state_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.shared.vehicle.gun_state_presenter — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.battle.shared.vehicle.gun_state_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:35Z | runtime_introspection | Read-only REPL inventory: 98 symbols and 100 relationships.
