# points_of_interest.poi_view_states runtime API

- Module: points_of_interest.poi_view_states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:21Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### points_of_interest.poi_view_states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CGF", 
    "IBattleSessionProvider", 
    "PointViewState", 
    "PointViewStateUpdater", 
    "VehicleViewState", 
    "VehicleViewStateUpdater", 
    "_ViewStateUpdater", 
    "absolute_import", 
    "dependency", 
    "namedtuple", 
    "typing"
  ]
}

### points_of_interest.poi_view_states.IBattleSessionProvider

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

### points_of_interest.poi_view_states.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

### points_of_interest.poi_view_states.PointViewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PointState(id, type, status, invader)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "invader", 
    "status", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### points_of_interest.poi_view_states.PointViewState._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.PointViewState"
}

### points_of_interest.poi_view_states.PointViewState._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PointState object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.PointViewState"
}

### points_of_interest.poi_view_states.PointViewState._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PointState object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.PointViewState"
}

### points_of_interest.poi_view_states.PointViewState.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.PointViewState"
}

### points_of_interest.poi_view_states.PointViewState.invader

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.PointViewState"
}

### points_of_interest.poi_view_states.PointViewState.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.PointViewState"
}

### points_of_interest.poi_view_states.PointViewState.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.PointViewState"
}

### points_of_interest.poi_view_states.PointViewStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getViewState", 
    "_getViewStateID"
  ], 
  "bases": [
    "points_of_interest.poi_view_states._ViewStateUpdater"
  ]
}

### points_of_interest.poi_view_states.PointViewStateUpdater._getViewState

- Kind: method
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.PointViewStateUpdater"
}

### points_of_interest.poi_view_states.PointViewStateUpdater._getViewStateID

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.PointViewStateUpdater"
}

### points_of_interest.poi_view_states.VehicleViewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleState(id, blockReasons)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "blockReasons", 
    "id"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### points_of_interest.poi_view_states.VehicleViewState._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.VehicleViewState"
}

### points_of_interest.poi_view_states.VehicleViewState._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleState object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.VehicleViewState"
}

### points_of_interest.poi_view_states.VehicleViewState._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleState object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.VehicleViewState"
}

### points_of_interest.poi_view_states.VehicleViewState.blockReasons

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.VehicleViewState"
}

### points_of_interest.poi_view_states.VehicleViewState.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.VehicleViewState"
}

### points_of_interest.poi_view_states.VehicleViewStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getViewState", 
    "_getViewStateID"
  ], 
  "bases": [
    "points_of_interest.poi_view_states._ViewStateUpdater"
  ]
}

### points_of_interest.poi_view_states.VehicleViewStateUpdater._getViewState

- Kind: method
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.VehicleViewStateUpdater"
}

### points_of_interest.poi_view_states.VehicleViewStateUpdater._getViewStateID

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states.VehicleViewStateUpdater"
}

### points_of_interest.poi_view_states._ViewStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ViewStateUpdater__guiSessionProvider", 
    "_ViewStateUpdater__invalidateViewState", 
    "_getViewState", 
    "_getViewStateID", 
    "clear", 
    "getState", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### points_of_interest.poi_view_states._ViewStateUpdater._ViewStateUpdater__invalidateViewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states._ViewStateUpdater"
}

### points_of_interest.poi_view_states._ViewStateUpdater._getViewState

- Kind: method
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states._ViewStateUpdater"
}

### points_of_interest.poi_view_states._ViewStateUpdater._getViewStateID

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states._ViewStateUpdater"
}

### points_of_interest.poi_view_states._ViewStateUpdater.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states._ViewStateUpdater"
}

### points_of_interest.poi_view_states._ViewStateUpdater.getState

- Kind: method
- Signature: (self, statesAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states._ViewStateUpdater"
}

### points_of_interest.poi_view_states._ViewStateUpdater.update

- Kind: method
- Signature: (self, statesAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.poi_view_states._ViewStateUpdater"
}

### points_of_interest.poi_view_states.namedtuple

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

- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.exit (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.getCtx (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.start (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.stop (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_METHOD → points_of_interest.poi_view_states.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_PROPERTY → points_of_interest.poi_view_states.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_PROPERTY → points_of_interest.poi_view_states.IBattleSessionProvider.battleCache (Runtime property descriptor)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_PROPERTY → points_of_interest.poi_view_states.IBattleSessionProvider.dynamic (Runtime property descriptor)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_PROPERTY → points_of_interest.poi_view_states.IBattleSessionProvider.invitations (Runtime property descriptor)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_PROPERTY → points_of_interest.poi_view_states.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- points_of_interest.poi_view_states.IBattleSessionProvider — DECLARES_PROPERTY → points_of_interest.poi_view_states.IBattleSessionProvider.shared (Runtime property descriptor)
- points_of_interest.poi_view_states.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- points_of_interest.poi_view_states.PointViewStateUpdater — DECLARES_METHOD → points_of_interest.poi_view_states.PointViewStateUpdater._getViewState (Runtime class dictionary)
- points_of_interest.poi_view_states.PointViewStateUpdater — DECLARES_METHOD → points_of_interest.poi_view_states.PointViewStateUpdater._getViewStateID (Runtime class dictionary)
- points_of_interest.poi_view_states.PointViewStateUpdater — INHERITS → points_of_interest.poi_view_states._ViewStateUpdater (Runtime class __bases__)
- points_of_interest.poi_view_states.PointViewState — DECLARES_METHOD → points_of_interest.poi_view_states.PointViewState._asdict (Runtime class dictionary)
- points_of_interest.poi_view_states.PointViewState — DECLARES_METHOD → points_of_interest.poi_view_states.PointViewState._make (Runtime class dictionary)
- points_of_interest.poi_view_states.PointViewState — DECLARES_METHOD → points_of_interest.poi_view_states.PointViewState._replace (Runtime class dictionary)
- points_of_interest.poi_view_states.PointViewState — DECLARES_PROPERTY → points_of_interest.poi_view_states.PointViewState.id (Runtime property descriptor)
- points_of_interest.poi_view_states.PointViewState — DECLARES_PROPERTY → points_of_interest.poi_view_states.PointViewState.invader (Runtime property descriptor)
- points_of_interest.poi_view_states.PointViewState — DECLARES_PROPERTY → points_of_interest.poi_view_states.PointViewState.status (Runtime property descriptor)
- points_of_interest.poi_view_states.PointViewState — DECLARES_PROPERTY → points_of_interest.poi_view_states.PointViewState.type (Runtime property descriptor)
- points_of_interest.poi_view_states.PointViewState — INHERITS → __builtin__.tuple (Runtime class __bases__)
- points_of_interest.poi_view_states.VehicleViewStateUpdater — DECLARES_METHOD → points_of_interest.poi_view_states.VehicleViewStateUpdater._getViewState (Runtime class dictionary)
- points_of_interest.poi_view_states.VehicleViewStateUpdater — DECLARES_METHOD → points_of_interest.poi_view_states.VehicleViewStateUpdater._getViewStateID (Runtime class dictionary)
- points_of_interest.poi_view_states.VehicleViewStateUpdater — INHERITS → points_of_interest.poi_view_states._ViewStateUpdater (Runtime class __bases__)
- points_of_interest.poi_view_states.VehicleViewState — DECLARES_METHOD → points_of_interest.poi_view_states.VehicleViewState._asdict (Runtime class dictionary)
- points_of_interest.poi_view_states.VehicleViewState — DECLARES_METHOD → points_of_interest.poi_view_states.VehicleViewState._make (Runtime class dictionary)
- points_of_interest.poi_view_states.VehicleViewState — DECLARES_METHOD → points_of_interest.poi_view_states.VehicleViewState._replace (Runtime class dictionary)
- points_of_interest.poi_view_states.VehicleViewState — DECLARES_PROPERTY → points_of_interest.poi_view_states.VehicleViewState.blockReasons (Runtime property descriptor)
- points_of_interest.poi_view_states.VehicleViewState — DECLARES_PROPERTY → points_of_interest.poi_view_states.VehicleViewState.id (Runtime property descriptor)
- points_of_interest.poi_view_states.VehicleViewState — INHERITS → __builtin__.tuple (Runtime class __bases__)
- points_of_interest.poi_view_states._ViewStateUpdater — DECLARES_METHOD → points_of_interest.poi_view_states._ViewStateUpdater._ViewStateUpdater__invalidateViewState (Runtime class dictionary)
- points_of_interest.poi_view_states._ViewStateUpdater — DECLARES_METHOD → points_of_interest.poi_view_states._ViewStateUpdater._getViewState (Runtime class dictionary)
- points_of_interest.poi_view_states._ViewStateUpdater — DECLARES_METHOD → points_of_interest.poi_view_states._ViewStateUpdater._getViewStateID (Runtime class dictionary)
- points_of_interest.poi_view_states._ViewStateUpdater — DECLARES_METHOD → points_of_interest.poi_view_states._ViewStateUpdater.clear (Runtime class dictionary)
- points_of_interest.poi_view_states._ViewStateUpdater — DECLARES_METHOD → points_of_interest.poi_view_states._ViewStateUpdater.getState (Runtime class dictionary)
- points_of_interest.poi_view_states._ViewStateUpdater — DECLARES_METHOD → points_of_interest.poi_view_states._ViewStateUpdater.update (Runtime class dictionary)
- points_of_interest.poi_view_states._ViewStateUpdater — INHERITS → __builtin__.object (Runtime class __bases__)
- points_of_interest.poi_view_states — IMPORTS → CGF (Runtime module namespace reference)
- points_of_interest.poi_view_states — IMPORTS → helpers.dependency (Runtime module namespace reference)
- points_of_interest.poi_view_states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:21Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 66 relationships.
