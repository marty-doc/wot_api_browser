# vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations runtime API

- Module: vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:41Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ArmorFlashlightHideReason", 
    "AuxiliaryRocketLauncherCustomIntegrations", 
    "ContainersListener", 
    "IBattleSessionProvider", 
    "IMechanicStatesListenerLogic", 
    "absolute_import", 
    "dependency", 
    "eventHandler", 
    "ifPlayerVehicle", 
    "typing", 
    "weakref"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ArmorFlashlightHideReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HE_ROCKET_AIMING_MODE", 
    "USER_HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_AuxiliaryRocketLauncherCustomIntegrations__sessionProvider", 
    "_AuxiliaryRocketLauncherCustomIntegrations__updateArmorFlashlightVisibility", 
    "isPlayerVehicle", 
    "onEventsContainerDestroy", 
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations._AuxiliaryRocketLauncherCustomIntegrations__updateArmorFlashlightVisibility

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.onEventsContainerDestroy

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener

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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener.subscribeTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider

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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic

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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ifPlayerVehicle

- Kind: function
- Signature: (method)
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

- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ArmorFlashlightHideReason — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations._AuxiliaryRocketLauncherCustomIntegrations__updateArmorFlashlightVisibility (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.isPlayerVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener.subscribeTo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener — INHERITS → events_handler.EventsHandler (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.exit (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.getCtx (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.start (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.stop (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.battleCache (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.dynamic (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.invitations (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.shared (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations — IMPORTS → helpers.dependency (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations — IMPORTS → typing (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:41Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 56 relationships.
