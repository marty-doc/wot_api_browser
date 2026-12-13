# ArenaInfo runtime API

- Module: ArenaInfo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:10Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### ArenaInfo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_INFO_COMPONENTS", 
    "ArenaInfo", 
    "BWEntitiyComponentTracker", 
    "BigWorld", 
    "IBattleSessionProvider", 
    "absolute_import", 
    "dependency"
  ]
}

### ArenaInfo.ArenaInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld", 
    "sessionProvider", 
    "set_planeTrajectory", 
    "showCarpetBombing"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "cgf_script.entity_dyn_components.BWEntitiyComponentTracker"
  ]
}

### ArenaInfo.ArenaInfo.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.ArenaInfo"
}

### ArenaInfo.ArenaInfo.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.ArenaInfo"
}

### ArenaInfo.ArenaInfo.set_planeTrajectory

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.ArenaInfo"
}

### ArenaInfo.ArenaInfo.showCarpetBombing

- Kind: method
- Signature: (self, equipmentID, position, hittingDirection, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.ArenaInfo"
}

### ArenaInfo.BWEntitiyComponentTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaInfo.BWEntitiyComponentTracker.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.BWEntitiyComponentTracker"
}

### ArenaInfo.BWEntitiyComponentTracker.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.BWEntitiyComponentTracker"
}

### ArenaInfo.IBattleSessionProvider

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

### ArenaInfo.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

### ArenaInfo.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ArenaInfo.ArenaInfo — DECLARES_METHOD → ArenaInfo.ArenaInfo.onEnterWorld (Runtime class dictionary)
- ArenaInfo.ArenaInfo — DECLARES_METHOD → ArenaInfo.ArenaInfo.onLeaveWorld (Runtime class dictionary)
- ArenaInfo.ArenaInfo — DECLARES_METHOD → ArenaInfo.ArenaInfo.set_planeTrajectory (Runtime class dictionary)
- ArenaInfo.ArenaInfo — DECLARES_METHOD → ArenaInfo.ArenaInfo.showCarpetBombing (Runtime class dictionary)
- ArenaInfo.ArenaInfo — INHERITS → BigWorld.Entity (Runtime class __bases__)
- ArenaInfo.ArenaInfo — INHERITS → cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- ArenaInfo.BWEntitiyComponentTracker — DECLARES_METHOD → ArenaInfo.BWEntitiyComponentTracker.onDynamicComponentCreated (Runtime class dictionary)
- ArenaInfo.BWEntitiyComponentTracker — DECLARES_METHOD → ArenaInfo.BWEntitiyComponentTracker.onDynamicComponentDestroyed (Runtime class dictionary)
- ArenaInfo.BWEntitiyComponentTracker — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.exit (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.getCtx (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.start (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.stop (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaInfo.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfo.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- ArenaInfo.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfo.IBattleSessionProvider.battleCache (Runtime property descriptor)
- ArenaInfo.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfo.IBattleSessionProvider.dynamic (Runtime property descriptor)
- ArenaInfo.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfo.IBattleSessionProvider.invitations (Runtime property descriptor)
- ArenaInfo.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfo.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- ArenaInfo.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfo.IBattleSessionProvider.shared (Runtime property descriptor)
- ArenaInfo.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaInfo — IMPORTS → BigWorld (Runtime module namespace reference)
- ArenaInfo — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:30Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 47 relationships.
