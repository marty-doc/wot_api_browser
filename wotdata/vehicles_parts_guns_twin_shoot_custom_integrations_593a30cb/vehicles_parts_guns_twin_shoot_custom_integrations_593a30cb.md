# vehicles.parts.guns.twin_shoot.custom_integrations runtime API

- Module: vehicles.parts.guns.twin_shoot.custom_integrations
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:51Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### vehicles.parts.guns.twin_shoot.custom_integrations

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "GunShootingCustomIntegrations", 
    "IBattleSessionProvider", 
    "ITwinShootingListenerLogic", 
    "TwinShootCustomIntegrations", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "eventHandler", 
    "ifObservedVehicle", 
    "ifPlayerVehicle", 
    "logging", 
    "typing"
  ]
}

### vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_processAvatarSingleDiscreteShot", 
    "isAppearanceReady", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "onAppearanceReady", 
    "onDiscreteShot", 
    "onEventsContainerDestroy", 
    "onMultiShot"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic"
  ]
}

### vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations._processAvatarSingleDiscreteShot

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.onDiscreteShot

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.onEventsContainerDestroy

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.onMultiShot

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider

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

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onActiveGunsUpdate", 
    "onAnimatedGunsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic.onActiveGunsUpdate

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic.onAnimatedGunsUpdate

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_TwinShootCustomIntegrations__processAvatarActiveGunsUpdate", 
    "_processAvatarSingleDiscreteShot", 
    "detailedGunState", 
    "onActiveGunsUpdate", 
    "onAnimatedGunsUpdate", 
    "onAppearanceReady"
  ], 
  "bases": [
    "vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations", 
    "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic"
  ]
}

### vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations._TwinShootCustomIntegrations__processAvatarActiveGunsUpdate

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations._processAvatarSingleDiscreteShot

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations.detailedGunState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations.onActiveGunsUpdate

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations.onAnimatedGunsUpdate

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations"
}

### vehicles.parts.guns.twin_shoot.custom_integrations._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### vehicles.parts.guns.twin_shoot.custom_integrations.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.parts.guns.twin_shoot.custom_integrations.ifObservedVehicle

- Kind: function
- Signature: (method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.parts.guns.twin_shoot.custom_integrations.ifPlayerVehicle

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

- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations._processAvatarSingleDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.isAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.isObservedVehicle (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.isPlayerVehicle (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.onAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.custom_integrations.GunShootingCustomIntegrations — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.exit (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.getCtx (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.start (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.stop (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.battleCache (Runtime property descriptor)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.dynamic (Runtime property descriptor)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.invitations (Runtime property descriptor)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider.shared (Runtime property descriptor)
- vehicles.parts.guns.twin_shoot.custom_integrations.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic.onActiveGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic.onAnimatedGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.ITwinShootingListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations._TwinShootCustomIntegrations__processAvatarActiveGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations._processAvatarSingleDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations.onActiveGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations.onAnimatedGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations.onAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations — DECLARES_PROPERTY → vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations.detailedGunState (Runtime property descriptor)
- vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations — INHERITS → vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.custom_integrations.TwinShootCustomIntegrations — INHERITS → vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.custom_integrations — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicles.parts.guns.twin_shoot.custom_integrations — IMPORTS → helpers.dependency (Runtime module namespace reference)
- vehicles.parts.guns.twin_shoot.custom_integrations — IMPORTS → logging (Runtime module namespace reference)
- vehicles.parts.guns.twin_shoot.custom_integrations — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:51Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 61 relationships.
