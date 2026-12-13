# ArenaObserverInfo runtime API

- Module: ArenaObserverInfo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:30Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### ArenaObserverInfo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ArenaObserverInfo", 
    "BigWorld", 
    "IBattleSessionProvider", 
    "LOG_DEBUG_DEV", 
    "absolute_import", 
    "dependency"
  ]
}

### ArenaObserverInfo.ArenaObserverInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "onDynamicComponentCreated", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "sessionProvider"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### ArenaObserverInfo.ArenaObserverInfo.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.ArenaObserverInfo"
}

### ArenaObserverInfo.ArenaObserverInfo.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.ArenaObserverInfo"
}

### ArenaObserverInfo.ArenaObserverInfo.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.ArenaObserverInfo"
}

### ArenaObserverInfo.IBattleSessionProvider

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

### ArenaObserverInfo.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

### ArenaObserverInfo.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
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

- ArenaObserverInfo.ArenaObserverInfo — DECLARES_METHOD → ArenaObserverInfo.ArenaObserverInfo.onDynamicComponentCreated (Runtime class dictionary)
- ArenaObserverInfo.ArenaObserverInfo — DECLARES_METHOD → ArenaObserverInfo.ArenaObserverInfo.onEnterWorld (Runtime class dictionary)
- ArenaObserverInfo.ArenaObserverInfo — DECLARES_METHOD → ArenaObserverInfo.ArenaObserverInfo.onLeaveWorld (Runtime class dictionary)
- ArenaObserverInfo.ArenaObserverInfo — INHERITS → BigWorld.Entity (Runtime class __bases__)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.exit (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.getCtx (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.start (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.stop (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_METHOD → ArenaObserverInfo.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_PROPERTY → ArenaObserverInfo.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_PROPERTY → ArenaObserverInfo.IBattleSessionProvider.battleCache (Runtime property descriptor)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_PROPERTY → ArenaObserverInfo.IBattleSessionProvider.dynamic (Runtime property descriptor)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_PROPERTY → ArenaObserverInfo.IBattleSessionProvider.invitations (Runtime property descriptor)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_PROPERTY → ArenaObserverInfo.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- ArenaObserverInfo.IBattleSessionProvider — DECLARES_PROPERTY → ArenaObserverInfo.IBattleSessionProvider.shared (Runtime property descriptor)
- ArenaObserverInfo.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaObserverInfo — IMPORTS → BigWorld (Runtime module namespace reference)
- ArenaObserverInfo — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:30Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 42 relationships.
