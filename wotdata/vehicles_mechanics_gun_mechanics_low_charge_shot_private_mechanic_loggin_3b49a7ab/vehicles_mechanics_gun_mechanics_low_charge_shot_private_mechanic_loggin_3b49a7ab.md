# vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging runtime API

- Module: vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:41Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CANT_SHOOT_ERROR", 
    "ContainersListener", 
    "IBattleSessionProvider", 
    "IMechanicStatesListenerLogic", 
    "LowChargeShotReloadingState", 
    "LowChargeShotUILogger", 
    "LowChargeShotUILogging", 
    "absolute_import", 
    "dependency", 
    "eventHandler"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.CANT_SHOOT_ERROR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CHARGE_SHOT_BLOCKING", 
    "EMPTY_AUTO_CLIP", 
    "EMPTY_CLIP", 
    "GUN_OVERHEATED", 
    "LOW_CHARGE_SHOT_BLOCKING", 
    "NO_AMMO", 
    "RELOADING", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener.subscribeTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider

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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic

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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotReloadingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALMOST_FINISHED", 
    "EMPTY", 
    "FULL_CHARGE", 
    "INITIAL_RELOAD", 
    "LOW_CHARGE", 
    "NONE", 
    "QUICK_RELOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "onAlmostFinishedClicked", 
    "onAlmostFinishedEnded", 
    "onAlmostFinishedStarted"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger.onAlmostFinishedClicked

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger.onAlmostFinishedEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger.onAlmostFinishedStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_LowChargeShotUILogging__onShotBlocked", 
    "_LowChargeShotUILogging__sessionProvider", 
    "onEventsContainerDestroy", 
    "onStatePrepared", 
    "onStateTransition", 
    "subscribe"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging._LowChargeShotUILogging__onShotBlocked

- Kind: method
- Signature: (self, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging.onEventsContainerDestroy

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging.subscribe

- Kind: method
- Signature: (self, mechanicComponent, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.eventHandler

- Kind: function
- Signature: (func)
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

- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.CANT_SHOOT_ERROR — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener.subscribeTo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener — INHERITS → events_handler.EventsHandler (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.exit (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.getCtx (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.start (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.stop (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.battleCache (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.dynamic (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.invitations (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.shared (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotReloadingState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger.onAlmostFinishedClicked (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger.onAlmostFinishedEnded (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger.onAlmostFinishedStarted (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging._LowChargeShotUILogging__onShotBlocked (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging.subscribe (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:41Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 59 relationships.
