# EntityMarkerComponent runtime API

- Module: EntityMarkerComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:22Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### EntityMarkerComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "EntityMarkerComponent", 
    "IBattleSessionProvider", 
    "INVALID_TARGET_ID", 
    "MarkerType", 
    "absolute_import", 
    "dependency", 
    "typing", 
    "viewvalues"
  ]
}

### EntityMarkerComponent.DynamicScriptComponent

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

### EntityMarkerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.DynamicScriptComponent"
}

### EntityMarkerComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityMarkerComponent.DynamicScriptComponent"
}

### EntityMarkerComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityMarkerComponent.DynamicScriptComponent"
}

### EntityMarkerComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.DynamicScriptComponent"
}

### EntityMarkerComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityMarkerComponent.DynamicScriptComponent"
}

### EntityMarkerComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.DynamicScriptComponent"
}

### EntityMarkerComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.DynamicScriptComponent"
}

### EntityMarkerComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityMarkerComponent.DynamicScriptComponent"
}

### EntityMarkerComponent.EntityMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_EntityMarkerComponent__clearBattleCommunication", 
    "_EntityMarkerComponent__createMarker", 
    "_EntityMarkerComponent__removeMarker", 
    "_onAvatarReady", 
    "onDestroy", 
    "sessionProvider", 
    "set_visible"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### EntityMarkerComponent.EntityMarkerComponent._EntityMarkerComponent__clearBattleCommunication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.EntityMarkerComponent"
}

### EntityMarkerComponent.EntityMarkerComponent._EntityMarkerComponent__createMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.EntityMarkerComponent"
}

### EntityMarkerComponent.EntityMarkerComponent._EntityMarkerComponent__removeMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.EntityMarkerComponent"
}

### EntityMarkerComponent.EntityMarkerComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.EntityMarkerComponent"
}

### EntityMarkerComponent.EntityMarkerComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.EntityMarkerComponent"
}

### EntityMarkerComponent.EntityMarkerComponent.set_visible

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.EntityMarkerComponent"
}

### EntityMarkerComponent.IBattleSessionProvider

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

### EntityMarkerComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.IBattleSessionProvider"
}

### EntityMarkerComponent.INVALID_TARGET_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### EntityMarkerComponent.MarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### EntityMarkerComponent.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityMarkerComponent.MarkerType"
}

### EntityMarkerComponent.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- EntityMarkerComponent.DynamicScriptComponent — DECLARES_METHOD → EntityMarkerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- EntityMarkerComponent.DynamicScriptComponent — DECLARES_METHOD → EntityMarkerComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- EntityMarkerComponent.DynamicScriptComponent — DECLARES_METHOD → EntityMarkerComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- EntityMarkerComponent.DynamicScriptComponent — DECLARES_METHOD → EntityMarkerComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- EntityMarkerComponent.DynamicScriptComponent — DECLARES_PROPERTY → EntityMarkerComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- EntityMarkerComponent.DynamicScriptComponent — DECLARES_PROPERTY → EntityMarkerComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- EntityMarkerComponent.DynamicScriptComponent — DECLARES_PROPERTY → EntityMarkerComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- EntityMarkerComponent.DynamicScriptComponent — DECLARES_PROPERTY → EntityMarkerComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- EntityMarkerComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- EntityMarkerComponent.EntityMarkerComponent — DECLARES_METHOD → EntityMarkerComponent.EntityMarkerComponent._EntityMarkerComponent__clearBattleCommunication (Runtime class dictionary)
- EntityMarkerComponent.EntityMarkerComponent — DECLARES_METHOD → EntityMarkerComponent.EntityMarkerComponent._EntityMarkerComponent__createMarker (Runtime class dictionary)
- EntityMarkerComponent.EntityMarkerComponent — DECLARES_METHOD → EntityMarkerComponent.EntityMarkerComponent._EntityMarkerComponent__removeMarker (Runtime class dictionary)
- EntityMarkerComponent.EntityMarkerComponent — DECLARES_METHOD → EntityMarkerComponent.EntityMarkerComponent._onAvatarReady (Runtime class dictionary)
- EntityMarkerComponent.EntityMarkerComponent — DECLARES_METHOD → EntityMarkerComponent.EntityMarkerComponent.onDestroy (Runtime class dictionary)
- EntityMarkerComponent.EntityMarkerComponent — DECLARES_METHOD → EntityMarkerComponent.EntityMarkerComponent.set_visible (Runtime class dictionary)
- EntityMarkerComponent.EntityMarkerComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.start (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_METHOD → EntityMarkerComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_PROPERTY → EntityMarkerComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_PROPERTY → EntityMarkerComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_PROPERTY → EntityMarkerComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_PROPERTY → EntityMarkerComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_PROPERTY → EntityMarkerComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- EntityMarkerComponent.IBattleSessionProvider — DECLARES_PROPERTY → EntityMarkerComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- EntityMarkerComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- EntityMarkerComponent.MarkerType — DECLARES_METHOD → EntityMarkerComponent.MarkerType.getEnumValueByName (Runtime class dictionary)
- EntityMarkerComponent.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- EntityMarkerComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)
- EntityMarkerComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:22Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 56 relationships.
