# BattleHintsComponent runtime API

- Module: BattleHintsComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:03Z
- Symbols: 43
- Resources: 0

## Runtime symbols

### BattleHintsComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleHintsComponent", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "typing"
  ]
}

### BattleHintsComponent.BattleHintsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "hideHint", 
    "removeHint", 
    "sessionProvider", 
    "showHint"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### BattleHintsComponent.BattleHintsComponent.hideHint

- Kind: method
- Signature: (self, hintName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.BattleHintsComponent"
}

### BattleHintsComponent.BattleHintsComponent.removeHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.BattleHintsComponent"
}

### BattleHintsComponent.BattleHintsComponent.showHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.BattleHintsComponent"
}

### BattleHintsComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "cell", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.PyDynamicComponent"
  ]
}

### BattleHintsComponent.IBattleSessionProvider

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

### BattleHintsComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

### BattleHintsComponent._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- BattleHintsComponent.BattleHintsComponent — DECLARES_METHOD → BattleHintsComponent.BattleHintsComponent.hideHint (Runtime class dictionary)
- BattleHintsComponent.BattleHintsComponent — DECLARES_METHOD → BattleHintsComponent.BattleHintsComponent.removeHint (Runtime class dictionary)
- BattleHintsComponent.BattleHintsComponent — DECLARES_METHOD → BattleHintsComponent.BattleHintsComponent.showHint (Runtime class dictionary)
- BattleHintsComponent.BattleHintsComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- BattleHintsComponent.DynamicScriptComponent — INHERITS → __builtin__.PyDynamicComponent (Runtime class __bases__)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.start (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_METHOD → BattleHintsComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_PROPERTY → BattleHintsComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_PROPERTY → BattleHintsComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_PROPERTY → BattleHintsComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_PROPERTY → BattleHintsComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_PROPERTY → BattleHintsComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- BattleHintsComponent.IBattleSessionProvider — DECLARES_PROPERTY → BattleHintsComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- BattleHintsComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleHintsComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- BattleHintsComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)
- BattleHintsComponent — IMPORTS → logging (Runtime module namespace reference)
- BattleHintsComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:16Z | runtime_introspection | Read-only REPL inventory: 43 symbols and 45 relationships.
