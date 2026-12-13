# GunReloadBoost runtime API

- Module: GunReloadBoost
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:12Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### GunReloadBoost

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "GunReloadBoost", 
    "IBattleSessionProvider", 
    "ViewStateComponent", 
    "absolute_import", 
    "cached_property", 
    "dependency"
  ]
}

### GunReloadBoost.GunReloadBoost

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_sessionProvider", 
    "onReloadBoost"
  ], 
  "bases": [
    "view_state_component.ViewStateComponent"
  ]
}

### GunReloadBoost.GunReloadBoost.onReloadBoost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.GunReloadBoost"
}

### GunReloadBoost.IBattleSessionProvider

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

### GunReloadBoost.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

### GunReloadBoost.ViewStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_invalidateViewState", 
    "_onAvatarReady", 
    "onDestroy", 
    "set_isActive", 
    "set_timeInterval"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### GunReloadBoost.ViewStateComponent._invalidateViewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.ViewStateComponent"
}

### GunReloadBoost.ViewStateComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.ViewStateComponent"
}

### GunReloadBoost.ViewStateComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.ViewStateComponent"
}

### GunReloadBoost.ViewStateComponent.set_isActive

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.ViewStateComponent"
}

### GunReloadBoost.ViewStateComponent.set_timeInterval

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GunReloadBoost.ViewStateComponent"
}

### GunReloadBoost.cached_property

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- GunReloadBoost.GunReloadBoost — DECLARES_METHOD → GunReloadBoost.GunReloadBoost.onReloadBoost (Runtime class dictionary)
- GunReloadBoost.GunReloadBoost — INHERITS → view_state_component.ViewStateComponent (Runtime class __bases__)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.exit (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.getCtx (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.start (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.stop (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_METHOD → GunReloadBoost.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider — DECLARES_PROPERTY → GunReloadBoost.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- GunReloadBoost.IBattleSessionProvider — DECLARES_PROPERTY → GunReloadBoost.IBattleSessionProvider.battleCache (Runtime property descriptor)
- GunReloadBoost.IBattleSessionProvider — DECLARES_PROPERTY → GunReloadBoost.IBattleSessionProvider.dynamic (Runtime property descriptor)
- GunReloadBoost.IBattleSessionProvider — DECLARES_PROPERTY → GunReloadBoost.IBattleSessionProvider.invitations (Runtime property descriptor)
- GunReloadBoost.IBattleSessionProvider — DECLARES_PROPERTY → GunReloadBoost.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- GunReloadBoost.IBattleSessionProvider — DECLARES_PROPERTY → GunReloadBoost.IBattleSessionProvider.shared (Runtime property descriptor)
- GunReloadBoost.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- GunReloadBoost.ViewStateComponent — DECLARES_METHOD → GunReloadBoost.ViewStateComponent._invalidateViewState (Runtime class dictionary)
- GunReloadBoost.ViewStateComponent — DECLARES_METHOD → GunReloadBoost.ViewStateComponent._onAvatarReady (Runtime class dictionary)
- GunReloadBoost.ViewStateComponent — DECLARES_METHOD → GunReloadBoost.ViewStateComponent.onDestroy (Runtime class dictionary)
- GunReloadBoost.ViewStateComponent — DECLARES_METHOD → GunReloadBoost.ViewStateComponent.set_isActive (Runtime class dictionary)
- GunReloadBoost.ViewStateComponent — DECLARES_METHOD → GunReloadBoost.ViewStateComponent.set_timeInterval (Runtime class dictionary)
- GunReloadBoost.ViewStateComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GunReloadBoost.cached_property — INHERITS → __builtin__.object (Runtime class __bases__)
- GunReloadBoost — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:12Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 46 relationships.
