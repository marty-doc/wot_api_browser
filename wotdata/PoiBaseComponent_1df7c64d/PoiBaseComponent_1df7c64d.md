# PoiBaseComponent runtime API

- Module: PoiBaseComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:20Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### PoiBaseComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "PoiBaseComponent", 
    "absolute_import", 
    "dependency"
  ]
}

### PoiBaseComponent.DynamicScriptComponent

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

### PoiBaseComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.DynamicScriptComponent"
}

### PoiBaseComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiBaseComponent.DynamicScriptComponent"
}

### PoiBaseComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiBaseComponent.DynamicScriptComponent"
}

### PoiBaseComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.DynamicScriptComponent"
}

### PoiBaseComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiBaseComponent.DynamicScriptComponent"
}

### PoiBaseComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.DynamicScriptComponent"
}

### PoiBaseComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.DynamicScriptComponent"
}

### PoiBaseComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiBaseComponent.DynamicScriptComponent"
}

### PoiBaseComponent.IBattleSessionProvider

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

### PoiBaseComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.IBattleSessionProvider"
}

### PoiBaseComponent.PoiBaseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_POI_GO_NAME", 
    "_PoiBaseComponent__getPoiGameObject", 
    "_PoiBaseComponent__sessionProvider", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### PoiBaseComponent.PoiBaseComponent._PoiBaseComponent__getPoiGameObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.PoiBaseComponent"
}

### PoiBaseComponent.PoiBaseComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiBaseComponent.PoiBaseComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- PoiBaseComponent.DynamicScriptComponent — DECLARES_METHOD → PoiBaseComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- PoiBaseComponent.DynamicScriptComponent — DECLARES_METHOD → PoiBaseComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- PoiBaseComponent.DynamicScriptComponent — DECLARES_METHOD → PoiBaseComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- PoiBaseComponent.DynamicScriptComponent — DECLARES_METHOD → PoiBaseComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- PoiBaseComponent.DynamicScriptComponent — DECLARES_PROPERTY → PoiBaseComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- PoiBaseComponent.DynamicScriptComponent — DECLARES_PROPERTY → PoiBaseComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- PoiBaseComponent.DynamicScriptComponent — DECLARES_PROPERTY → PoiBaseComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- PoiBaseComponent.DynamicScriptComponent — DECLARES_PROPERTY → PoiBaseComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- PoiBaseComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.start (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_METHOD → PoiBaseComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_PROPERTY → PoiBaseComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_PROPERTY → PoiBaseComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_PROPERTY → PoiBaseComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_PROPERTY → PoiBaseComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_PROPERTY → PoiBaseComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- PoiBaseComponent.IBattleSessionProvider — DECLARES_PROPERTY → PoiBaseComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- PoiBaseComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- PoiBaseComponent.PoiBaseComponent — DECLARES_METHOD → PoiBaseComponent.PoiBaseComponent._PoiBaseComponent__getPoiGameObject (Runtime class dictionary)
- PoiBaseComponent.PoiBaseComponent — DECLARES_METHOD → PoiBaseComponent.PoiBaseComponent.onDestroy (Runtime class dictionary)
- PoiBaseComponent.PoiBaseComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- PoiBaseComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:20Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 49 relationships.
