# GrinchFreezer runtime API

- Module: GrinchFreezer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:00Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### GrinchFreezer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "GrinchFreezer", 
    "IBattleSessionProvider", 
    "absolute_import", 
    "dependency"
  ]
}

### GrinchFreezer.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### GrinchFreezer.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.DynamicScriptComponent"
}

### GrinchFreezer.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.DynamicScriptComponent"
}

### GrinchFreezer.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.DynamicScriptComponent"
}

### GrinchFreezer.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.DynamicScriptComponent"
}

### GrinchFreezer.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.DynamicScriptComponent"
}

### GrinchFreezer.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.DynamicScriptComponent"
}

### GrinchFreezer.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.DynamicScriptComponent"
}

### GrinchFreezer.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.DynamicScriptComponent"
}

### GrinchFreezer.GrinchFreezer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_GrinchFreezer__guiSessionProvider", 
    "_GrinchFreezer__isCurrPlayerVehUnderFreezing", 
    "_GrinchFreezer__tryToCloseNotification", 
    "_GrinchFreezer__tryToShowNotification", 
    "onDestroy", 
    "set_currFreezerVehID"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### GrinchFreezer.GrinchFreezer._GrinchFreezer__isCurrPlayerVehUnderFreezing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.GrinchFreezer"
}

### GrinchFreezer.GrinchFreezer._GrinchFreezer__tryToCloseNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.GrinchFreezer"
}

### GrinchFreezer.GrinchFreezer._GrinchFreezer__tryToShowNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.GrinchFreezer"
}

### GrinchFreezer.GrinchFreezer.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.GrinchFreezer"
}

### GrinchFreezer.GrinchFreezer.set_currFreezerVehID

- Kind: method
- Signature: (self, prevVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.GrinchFreezer"
}

### GrinchFreezer.IBattleSessionProvider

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

### GrinchFreezer.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

### GrinchFreezer.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- GrinchFreezer.DynamicScriptComponent — DECLARES_METHOD → GrinchFreezer.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchFreezer.DynamicScriptComponent — DECLARES_METHOD → GrinchFreezer.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchFreezer.DynamicScriptComponent — DECLARES_METHOD → GrinchFreezer.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchFreezer.DynamicScriptComponent — DECLARES_METHOD → GrinchFreezer.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchFreezer.DynamicScriptComponent — DECLARES_PROPERTY → GrinchFreezer.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchFreezer.DynamicScriptComponent — DECLARES_PROPERTY → GrinchFreezer.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchFreezer.DynamicScriptComponent — DECLARES_PROPERTY → GrinchFreezer.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchFreezer.DynamicScriptComponent — DECLARES_PROPERTY → GrinchFreezer.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchFreezer.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchFreezer.GrinchFreezer — DECLARES_METHOD → GrinchFreezer.GrinchFreezer._GrinchFreezer__isCurrPlayerVehUnderFreezing (Runtime class dictionary)
- GrinchFreezer.GrinchFreezer — DECLARES_METHOD → GrinchFreezer.GrinchFreezer._GrinchFreezer__tryToCloseNotification (Runtime class dictionary)
- GrinchFreezer.GrinchFreezer — DECLARES_METHOD → GrinchFreezer.GrinchFreezer._GrinchFreezer__tryToShowNotification (Runtime class dictionary)
- GrinchFreezer.GrinchFreezer — DECLARES_METHOD → GrinchFreezer.GrinchFreezer.onDestroy (Runtime class dictionary)
- GrinchFreezer.GrinchFreezer — DECLARES_METHOD → GrinchFreezer.GrinchFreezer.set_currFreezerVehID (Runtime class dictionary)
- GrinchFreezer.GrinchFreezer — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.exit (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.getCtx (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.start (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.stop (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_METHOD → GrinchFreezer.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider — DECLARES_PROPERTY → GrinchFreezer.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- GrinchFreezer.IBattleSessionProvider — DECLARES_PROPERTY → GrinchFreezer.IBattleSessionProvider.battleCache (Runtime property descriptor)
- GrinchFreezer.IBattleSessionProvider — DECLARES_PROPERTY → GrinchFreezer.IBattleSessionProvider.dynamic (Runtime property descriptor)
- GrinchFreezer.IBattleSessionProvider — DECLARES_PROPERTY → GrinchFreezer.IBattleSessionProvider.invitations (Runtime property descriptor)
- GrinchFreezer.IBattleSessionProvider — DECLARES_PROPERTY → GrinchFreezer.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- GrinchFreezer.IBattleSessionProvider — DECLARES_PROPERTY → GrinchFreezer.IBattleSessionProvider.shared (Runtime property descriptor)
- GrinchFreezer.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- GrinchFreezer — IMPORTS → BigWorld (Runtime module namespace reference)
- GrinchFreezer — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:30Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 53 relationships.
