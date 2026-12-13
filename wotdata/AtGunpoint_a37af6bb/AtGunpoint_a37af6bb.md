# AtGunpoint runtime API

- Module: AtGunpoint
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:32Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### AtGunpoint

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ARTY_HIT_PREDICTION_EPSILON_YAW", 
    "AtGunpoint", 
    "BigWorld", 
    "IBattleSessionProvider", 
    "absolute_import", 
    "almostZero", 
    "dependency"
  ]
}

### AtGunpoint.ARTY_HIT_PREDICTION_EPSILON_YAW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AtGunpoint.AtGunpoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_AtGunpoint__guiSessionProvider", 
    "_AtGunpoint__isSameYaw", 
    "_avatar", 
    "onDestroy", 
    "setSlice_attackers"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### AtGunpoint.AtGunpoint._AtGunpoint__isSameYaw

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.AtGunpoint"
}

### AtGunpoint.AtGunpoint._avatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.AtGunpoint"
}

### AtGunpoint.AtGunpoint.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.AtGunpoint"
}

### AtGunpoint.AtGunpoint.setSlice_attackers

- Kind: method
- Signature: (self, path, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.AtGunpoint"
}

### AtGunpoint.IBattleSessionProvider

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

### AtGunpoint.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

### AtGunpoint.almostZero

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

- AtGunpoint.AtGunpoint — DECLARES_METHOD → AtGunpoint.AtGunpoint._AtGunpoint__isSameYaw (Runtime class dictionary)
- AtGunpoint.AtGunpoint — DECLARES_METHOD → AtGunpoint.AtGunpoint._avatar (Runtime class dictionary)
- AtGunpoint.AtGunpoint — DECLARES_METHOD → AtGunpoint.AtGunpoint.onDestroy (Runtime class dictionary)
- AtGunpoint.AtGunpoint — DECLARES_METHOD → AtGunpoint.AtGunpoint.setSlice_attackers (Runtime class dictionary)
- AtGunpoint.AtGunpoint — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.exit (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.start (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.stop (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_METHOD → AtGunpoint.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider — DECLARES_PROPERTY → AtGunpoint.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AtGunpoint.IBattleSessionProvider — DECLARES_PROPERTY → AtGunpoint.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AtGunpoint.IBattleSessionProvider — DECLARES_PROPERTY → AtGunpoint.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AtGunpoint.IBattleSessionProvider — DECLARES_PROPERTY → AtGunpoint.IBattleSessionProvider.invitations (Runtime property descriptor)
- AtGunpoint.IBattleSessionProvider — DECLARES_PROPERTY → AtGunpoint.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AtGunpoint.IBattleSessionProvider — DECLARES_PROPERTY → AtGunpoint.IBattleSessionProvider.shared (Runtime property descriptor)
- AtGunpoint.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AtGunpoint — IMPORTS → BigWorld (Runtime module namespace reference)
- AtGunpoint — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:32Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 43 relationships.
