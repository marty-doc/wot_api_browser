# gui.impl.battle.shared.vehicle_mechanics.widgets_presenter runtime API

- Module: gui.impl.battle.shared.vehicle_mechanics.widgets_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:35Z
- Symbols: 91
- Resources: 0

## Runtime symbols

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "IBattleSessionProvider", 
    "IVehicleTrackedMechanicsView", 
    "VehicleMechanicsWidgetsPresenter", 
    "VehiclePassengerInfoWatcher", 
    "VehicleTrackedMechanicsUpdater", 
    "ViewComponent", 
    "ViewUpdatersCollection", 
    "VisibilityState", 
    "_WIDGET_ALIASES_BY_MECHANIC", 
    "absolute_import", 
    "dependency", 
    "eventHandler", 
    "hasVehiclePassengerCtrl", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider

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

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IVehicleTrackedMechanicsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "onTrackedMechanicsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IVehicleTrackedMechanicsView.onTrackedMechanicsUpdate

- Kind: method
- Signature: (self, mechanics)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IVehicleTrackedMechanicsView"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehicleMechanicsWidgetsPresenter__enableComponent", 
    "_VehicleMechanicsWidgetsPresenter__onSwitchToPostmortem", 
    "_VehicleMechanicsWidgetsPresenter__onVehicleControlling", 
    "_VehicleMechanicsWidgetsPresenter__sessionProvider", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_getEvents", 
    "_onLoaded", 
    "onTrackedMechanicsUpdate", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher", 
    "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView"
  ]
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter._VehicleMechanicsWidgetsPresenter__enableComponent

- Kind: method
- Signature: (self, value, resId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter._VehicleMechanicsWidgetsPresenter__onSwitchToPostmortem

- Kind: method
- Signature: (self, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter._VehicleMechanicsWidgetsPresenter__onVehicleControlling

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter.onTrackedMechanicsUpdate

- Kind: method
- Signature: (self, mechanics)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehiclePassengerCtrl", 
    "getVehiclePassengerCurrentVehicleID", 
    "startVehiclePassengerLateListening", 
    "startVehiclePassengerListening", 
    "stopVehiclePassengerListening"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher"
  ]
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher.startVehiclePassengerListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher.stopVehiclePassengerListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleTrackedMechanicsUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "finalize", 
    "initialize", 
    "onMechanicComponentsUpdate"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater", 
    "events_containers.common.containers.listener.ContainersListener", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
  ]
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleTrackedMechanicsUpdater.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleTrackedMechanicsUpdater"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleTrackedMechanicsUpdater.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleTrackedMechanicsUpdater"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleTrackedMechanicsUpdater.onMechanicComponentsUpdate

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleTrackedMechanicsUpdater"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent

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

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewUpdatersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewUpdatersCollection.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewUpdatersCollection"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewUpdatersCollection.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewUpdatersCollection"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewUpdatersCollection.initialize

- Kind: method
- Signature: (self, updaters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewUpdatersCollection"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VisibilityState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "IN_POSTMORTEM", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VisibilityState.validate

- Kind: method
- Signature: (state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VisibilityState"
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.hasVehiclePassengerCtrl

- Kind: function
- Signature: (ctrlName=passengerCtrl, defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IVehicleTrackedMechanicsView — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IVehicleTrackedMechanicsView.onTrackedMechanicsUpdate (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.IVehicleTrackedMechanicsView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter._VehicleMechanicsWidgetsPresenter__enableComponent (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter._VehicleMechanicsWidgetsPresenter__onSwitchToPostmortem (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter._VehicleMechanicsWidgetsPresenter__onVehicleControlling (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter._finalize (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter._getChildComponents (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter._getEvents (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter._onLoaded (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter.onTrackedMechanicsUpdate (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter.viewModel (Runtime property descriptor)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher (Runtime class __bases__)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleMechanicsWidgetsPresenter — INHERITS → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView (Runtime class __bases__)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher.startVehiclePassengerListening (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher.stopVehiclePassengerListening (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehiclePassengerInfoWatcher — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher (Runtime class __bases__)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleTrackedMechanicsUpdater — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleTrackedMechanicsUpdater.finalize (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleTrackedMechanicsUpdater — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleTrackedMechanicsUpdater.initialize (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleTrackedMechanicsUpdater — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleTrackedMechanicsUpdater.onMechanicComponentsUpdate (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleTrackedMechanicsUpdater — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleTrackedMechanicsUpdater — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleTrackedMechanicsUpdater — INHERITS → gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VehicleTrackedMechanicsUpdater — INHERITS → vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewUpdatersCollection — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewUpdatersCollection.destroy (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewUpdatersCollection — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewUpdatersCollection.finalize (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewUpdatersCollection — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewUpdatersCollection.initialize (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.ViewUpdatersCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VisibilityState — DECLARES_METHOD → gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VisibilityState.validate (Runtime class dictionary)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter.VisibilityState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.shared.vehicle_mechanics.widgets_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:35Z | runtime_introspection | Read-only REPL inventory: 91 symbols and 93 relationships.
