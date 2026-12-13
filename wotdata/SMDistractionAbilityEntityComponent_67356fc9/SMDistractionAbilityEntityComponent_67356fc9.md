# SMDistractionAbilityEntityComponent runtime API

- Module: SMDistractionAbilityEntityComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:09Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### SMDistractionAbilityEntityComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "DISTRACTION_ABILITY", 
    "DynamicScriptComponent", 
    "Event", 
    "IBattleSessionProvider", 
    "Math", 
    "SMDistractionAbilityEntityComponent", 
    "absolute_import", 
    "dependency", 
    "division"
  ]
}

### SMDistractionAbilityEntityComponent.DISTRACTION_ABILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### SMDistractionAbilityEntityComponent.DynamicScriptComponent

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

### SMDistractionAbilityEntityComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.DynamicScriptComponent"
}

### SMDistractionAbilityEntityComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDistractionAbilityEntityComponent.DynamicScriptComponent"
}

### SMDistractionAbilityEntityComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDistractionAbilityEntityComponent.DynamicScriptComponent"
}

### SMDistractionAbilityEntityComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.DynamicScriptComponent"
}

### SMDistractionAbilityEntityComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDistractionAbilityEntityComponent.DynamicScriptComponent"
}

### SMDistractionAbilityEntityComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.DynamicScriptComponent"
}

### SMDistractionAbilityEntityComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.DynamicScriptComponent"
}

### SMDistractionAbilityEntityComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDistractionAbilityEntityComponent.DynamicScriptComponent"
}

### SMDistractionAbilityEntityComponent.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### SMDistractionAbilityEntityComponent.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.Event"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider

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

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.IBattleSessionProvider"
}

### SMDistractionAbilityEntityComponent.SMDistractionAbilityEntityComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SEQUENCE_RADIUS", 
    "_addEffect", 
    "_onAvatarReady", 
    "guiSessionProvider", 
    "onDestroy", 
    "onSMDistractionAbilityActivated", 
    "set_spottedVehiclesIDs"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### SMDistractionAbilityEntityComponent.SMDistractionAbilityEntityComponent._addEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.SMDistractionAbilityEntityComponent"
}

### SMDistractionAbilityEntityComponent.SMDistractionAbilityEntityComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.SMDistractionAbilityEntityComponent"
}

### SMDistractionAbilityEntityComponent.SMDistractionAbilityEntityComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.SMDistractionAbilityEntityComponent"
}

### SMDistractionAbilityEntityComponent.SMDistractionAbilityEntityComponent.set_spottedVehiclesIDs

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDistractionAbilityEntityComponent.SMDistractionAbilityEntityComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- SMDistractionAbilityEntityComponent.DynamicScriptComponent — DECLARES_METHOD → SMDistractionAbilityEntityComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.DynamicScriptComponent — DECLARES_METHOD → SMDistractionAbilityEntityComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.DynamicScriptComponent — DECLARES_METHOD → SMDistractionAbilityEntityComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.DynamicScriptComponent — DECLARES_METHOD → SMDistractionAbilityEntityComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMDistractionAbilityEntityComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMDistractionAbilityEntityComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMDistractionAbilityEntityComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- SMDistractionAbilityEntityComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMDistractionAbilityEntityComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMDistractionAbilityEntityComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMDistractionAbilityEntityComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMDistractionAbilityEntityComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMDistractionAbilityEntityComponent.Event — DECLARES_METHOD → SMDistractionAbilityEntityComponent.Event.clear (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.start (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_METHOD → SMDistractionAbilityEntityComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_PROPERTY → SMDistractionAbilityEntityComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_PROPERTY → SMDistractionAbilityEntityComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_PROPERTY → SMDistractionAbilityEntityComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_PROPERTY → SMDistractionAbilityEntityComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_PROPERTY → SMDistractionAbilityEntityComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — DECLARES_PROPERTY → SMDistractionAbilityEntityComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- SMDistractionAbilityEntityComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- SMDistractionAbilityEntityComponent.SMDistractionAbilityEntityComponent — DECLARES_METHOD → SMDistractionAbilityEntityComponent.SMDistractionAbilityEntityComponent._addEffect (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.SMDistractionAbilityEntityComponent — DECLARES_METHOD → SMDistractionAbilityEntityComponent.SMDistractionAbilityEntityComponent._onAvatarReady (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.SMDistractionAbilityEntityComponent — DECLARES_METHOD → SMDistractionAbilityEntityComponent.SMDistractionAbilityEntityComponent.onDestroy (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.SMDistractionAbilityEntityComponent — DECLARES_METHOD → SMDistractionAbilityEntityComponent.SMDistractionAbilityEntityComponent.set_spottedVehiclesIDs (Runtime class dictionary)
- SMDistractionAbilityEntityComponent.SMDistractionAbilityEntityComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SMDistractionAbilityEntityComponent — IMPORTS → AnimationSequence (Runtime module namespace reference)
- SMDistractionAbilityEntityComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- SMDistractionAbilityEntityComponent — IMPORTS → Math (Runtime module namespace reference)
- SMDistractionAbilityEntityComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:09Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 56 relationships.
