# gui.veh_mechanics.battle.updaters.shooting_updaters runtime API

- Module: gui.veh_mechanics.battle.updaters.shooting_updaters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:55Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### gui.veh_mechanics.battle.updaters.shooting_updaters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "IBattleSessionProvider", 
    "IShootingReactionsView", 
    "ShootingReactionsUpdater", 
    "VehiclePassengerInfoWatcher", 
    "ViewUpdater", 
    "absolute_import", 
    "dependency", 
    "hasVehiclePassengerCtrl", 
    "typing"
  ]
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider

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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "onDiscreteShotsDone"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView.onDiscreteShotsDone

- Kind: method
- Signature: (self, gunInstallationSlot, isCurrentVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ShootingReactionsUpdater__onDiscreteShotsDone", 
    "_ShootingReactionsUpdater__sessionProvider", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater", 
    "gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher"
  ]
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater._ShootingReactionsUpdater__onDiscreteShotsDone

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher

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

### gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.startVehiclePassengerListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.stopVehiclePassengerListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "view"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater"
  ]
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater.view

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.hasVehiclePassengerCtrl

- Kind: function
- Signature: (ctrlName=passengerCtrl, defReturn=, abortAction=)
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

- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.start (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView.onDiscreteShotsDone (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater._ShootingReactionsUpdater__onDiscreteShotsDone (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater — INHERITS → gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.startVehiclePassengerListening (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.stopVehiclePassengerListening (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater.destroy (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater.view (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater — INHERITS → gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters.shooting_updaters — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:55Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 55 relationships.
