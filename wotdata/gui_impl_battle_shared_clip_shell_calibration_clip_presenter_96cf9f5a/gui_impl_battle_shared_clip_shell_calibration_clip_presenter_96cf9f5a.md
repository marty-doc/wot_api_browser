# gui.impl.battle.shared.clip.shell_calibration_clip_presenter runtime API

- Module: gui.impl.battle.shared.clip.shell_calibration_clip_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:35Z
- Symbols: 118
- Resources: 0

## Runtime symbols

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ClipState", 
    "IBattleSessionProvider", 
    "IClientEventsContainerListener", 
    "IMechanicStatesListenerLogic", 
    "IVehicleMechanicsTrackerListenerLogic", 
    "SHELL_QUANTITY_UNKNOWN", 
    "SHELL_SET_RESULT", 
    "ShellCalibrationClipModel", 
    "ShellCalibrationClipPresenter", 
    "VehicleMechanicKeys", 
    "VehicleMechanicStatesUpdater", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "eventHandler", 
    "logging", 
    "subscribeToEvents", 
    "typing", 
    "unsubscribeFromEvents"
  ]
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ClipState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CRITICAL", 
    "NONE", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider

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

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IClientEventsContainerListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo", 
    "unsubscribeFrom"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IClientEventsContainerListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IClientEventsContainerListener"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IClientEventsContainerListener.subscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IClientEventsContainerListener"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IClientEventsContainerListener.unsubscribeFrom

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IClientEventsContainerListener"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IMechanicStatesListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick", 
    "onStateTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IMechanicStatesListenerLogic.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IMechanicStatesListenerLogic"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IMechanicStatesListenerLogic.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IMechanicStatesListenerLogic"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IMechanicStatesListenerLogic.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IMechanicStatesListenerLogic"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IMechanicStatesListenerLogic.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IMechanicStatesListenerLogic"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IVehicleMechanicsTrackerListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onMechanicComponentsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IVehicleMechanicsTrackerListenerLogic"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IVehicleMechanicsTrackerListenerLogic"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IVehicleMechanicsTrackerListenerLogic"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.SHELL_QUANTITY_UNKNOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.SHELL_SET_RESULT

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

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getCalibrationState", 
    "getClipCapacity", 
    "getClipState", 
    "getQuantityInClip", 
    "getTotalAmmo", 
    "setCalibrationState", 
    "setClipCapacity", 
    "setClipState", 
    "setQuantityInClip", 
    "setTotalAmmo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.getCalibrationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.getClipCapacity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.getClipState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.getQuantityInClip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.getTotalAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.setCalibrationState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.setClipCapacity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.setClipState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.setQuantityInClip

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.setTotalAmmo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_ShellCalibrationClipPresenter__applyAmmoStock", 
    "_ShellCalibrationClipPresenter__applyCalibrationState", 
    "_ShellCalibrationClipPresenter__applyGunSettings", 
    "_ShellCalibrationClipPresenter__computeClipState", 
    "_ShellCalibrationClipPresenter__onCurrentShellChanged", 
    "_ShellCalibrationClipPresenter__onCurrentShellReset", 
    "_ShellCalibrationClipPresenter__onGunSettingsSet", 
    "_ShellCalibrationClipPresenter__onShellsUpdated", 
    "_ShellCalibrationClipPresenter__resetCalibrationState", 
    "_ShellCalibrationClipPresenter__sessionProvider", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "lateSubscribeTo", 
    "onEventsContainerDestroy", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTransition", 
    "subscribeTo", 
    "unsubscribeFrom", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
  ]
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__applyAmmoStock

- Kind: method
- Signature: (self, quantity, quantityInClip, clipState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__applyCalibrationState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__applyGunSettings

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__computeClipState

- Kind: method
- Signature: (self, quantityInClip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__onCurrentShellReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__onGunSettingsSet

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__onShellsUpdated

- Kind: method
- Signature: (self, intCD, quantity, quantityInClip, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__resetCalibrationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.onEventsContainerDestroy

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.subscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.unsubscribeFrom

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.VehicleMechanicKeys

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

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.VehicleMechanicStatesUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater"
  ]
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.VehicleMechanicStatesUpdater.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.VehicleMechanicStatesUpdater"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.VehicleMechanicStatesUpdater.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.VehicleMechanicStatesUpdater"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent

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

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter._logger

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

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.subscribeToEvents

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.shared.clip.shell_calibration_clip_presenter.unsubscribeFromEvents

- Kind: function
- Signature: (handler, events)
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

- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ClipState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IClientEventsContainerListener — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IClientEventsContainerListener — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IClientEventsContainerListener — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IClientEventsContainerListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IMechanicStatesListenerLogic — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IMechanicStatesListenerLogic — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IMechanicStatesListenerLogic — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IMechanicStatesListenerLogic — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IMechanicStatesListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IVehicleMechanicsTrackerListenerLogic — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IVehicleMechanicsTrackerListenerLogic — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IVehicleMechanicsTrackerListenerLogic — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.IVehicleMechanicsTrackerListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.SHELL_SET_RESULT — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel._initialize (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.getCalibrationState (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.getClipCapacity (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.getClipState (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.getQuantityInClip (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.getTotalAmmo (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.setCalibrationState (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.setClipCapacity (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.setClipState (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.setQuantityInClip (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel.setTotalAmmo (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__applyAmmoStock (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__applyCalibrationState (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__applyGunSettings (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__computeClipState (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__onCurrentShellReset (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__onGunSettingsSet (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__onShellsUpdated (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__resetCalibrationState (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._finalize (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._getEvents (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter._initialize (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.lateSubscribeTo (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.onEventsContainerDestroy (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.onMechanicComponentCatching (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.onMechanicComponentReleasing (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.onStateObservation (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.onStatePrepared (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.onStateTransition (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.subscribeTo (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.unsubscribeFrom (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — DECLARES_PROPERTY → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter.viewModel (Runtime property descriptor)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ShellCalibrationClipPresenter — INHERITS → vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.VehicleMechanicStatesUpdater — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.VehicleMechanicStatesUpdater.onMechanicComponentCatching (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.VehicleMechanicStatesUpdater — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.VehicleMechanicStatesUpdater.onMechanicComponentReleasing (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.VehicleMechanicStatesUpdater — INHERITS → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater (Runtime class __bases__)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.battle.shared.clip.shell_calibration_clip_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:35Z | runtime_introspection | Read-only REPL inventory: 118 symbols and 119 relationships.
