# vehicle_systems.shooting_helpers runtime API

- Module: vehicle_systems.shooting_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:28Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### vehicle_systems.shooting_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_GUN_INDEX", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "absolute_import", 
    "dependency", 
    "gun_events", 
    "invokeShotsDoneStatus", 
    "notifyArenaVehicleShot", 
    "notifyVehicleDiscreteShots", 
    "processVehicleDiscreteShots", 
    "processVehicleMultiShot", 
    "processVehicleSingleShot", 
    "typing"
  ]
}

### vehicle_systems.shooting_helpers.DEFAULT_GUN_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider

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

### vehicle_systems.shooting_helpers.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

### vehicle_systems.shooting_helpers.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_systems.shooting_helpers.invokeShotsDoneStatus

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.shooting_helpers.notifyArenaVehicleShot

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.shooting_helpers.notifyVehicleDiscreteShots

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.shooting_helpers.processVehicleDiscreteShots

- Kind: function
- Signature: (vehicle, gunInstallationSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.shooting_helpers.processVehicleMultiShot

- Kind: function
- Signature: (vehicle, gunInstallationSlot, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.shooting_helpers.processVehicleSingleShot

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

- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.exit (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.getCtx (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.start (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.stop (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.shooting_helpers.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.shooting_helpers.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.shooting_helpers.IBattleSessionProvider.battleCache (Runtime property descriptor)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.shooting_helpers.IBattleSessionProvider.dynamic (Runtime property descriptor)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.shooting_helpers.IBattleSessionProvider.invitations (Runtime property descriptor)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.shooting_helpers.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.shooting_helpers.IBattleSessionProvider.shared (Runtime property descriptor)
- vehicle_systems.shooting_helpers.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.shooting_helpers — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_systems.shooting_helpers — IMPORTS → cgf_events.gun_events (Runtime module namespace reference)
- vehicle_systems.shooting_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- vehicle_systems.shooting_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:28Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 40 relationships.
