# LSVehicleSoulsContainerComponent runtime API

- Module: LSVehicleSoulsContainerComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:00Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### LSVehicleSoulsContainerComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "Event", 
    "IBattleSessionProvider", 
    "LSSoulsChangeReason", 
    "LSVehicleSoulsContainerComponent", 
    "absolute_import", 
    "dependency"
  ]
}

### LSVehicleSoulsContainerComponent.DynamicScriptComponent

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

### LSVehicleSoulsContainerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.DynamicScriptComponent"
}

### LSVehicleSoulsContainerComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.DynamicScriptComponent"
}

### LSVehicleSoulsContainerComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.DynamicScriptComponent"
}

### LSVehicleSoulsContainerComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.DynamicScriptComponent"
}

### LSVehicleSoulsContainerComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.DynamicScriptComponent"
}

### LSVehicleSoulsContainerComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.DynamicScriptComponent"
}

### LSVehicleSoulsContainerComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.DynamicScriptComponent"
}

### LSVehicleSoulsContainerComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.DynamicScriptComponent"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider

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

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

### LSVehicleSoulsContainerComponent.LSSoulsChangeReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CAPACITY", 
    "CHEAT", 
    "COLLECTOR", 
    "COLLECTOR_RESET", 
    "EQUIPMENT_USED", 
    "INITIAL_GRANT", 
    "PHASE_PROGRESS", 
    "PHASE_START", 
    "PICK_UP", 
    "RESPAWN", 
    "VEHICLE_DEATH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onAvatarReady", 
    "guiSessionProvider", 
    "onDestroy", 
    "set_capacity", 
    "set_lastCollected"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent"
}

### LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent"
}

### LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent.set_capacity

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent"
}

### LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent.set_lastCollected

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- LSVehicleSoulsContainerComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleSoulsContainerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleSoulsContainerComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleSoulsContainerComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleSoulsContainerComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleSoulsContainerComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleSoulsContainerComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleSoulsContainerComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleSoulsContainerComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoulsContainerComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleSoulsContainerComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleSoulsContainerComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleSoulsContainerComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleSoulsContainerComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleSoulsContainerComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleSoulsContainerComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- LSVehicleSoulsContainerComponent.LSSoulsChangeReason — INHERITS → __builtin__.object (Runtime class __bases__)
- LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent — DECLARES_METHOD → LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent — DECLARES_METHOD → LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent.onDestroy (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent — DECLARES_METHOD → LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent.set_capacity (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent — DECLARES_METHOD → LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent.set_lastCollected (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleSoulsContainerComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- LSVehicleSoulsContainerComponent — IMPORTS → Event (Runtime module namespace reference)
- LSVehicleSoulsContainerComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:00Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 54 relationships.
